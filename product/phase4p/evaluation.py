"""심사 전용 승인: 운영 원장과 분리. 자동 승인 등록 경로는 제공하지 않는다."""
from pathlib import Path
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
import hashlib,json,os,re,sqlite3,uuid

class EvaluationError(ValueError):
    pass

def require(value, code):
    if not value:raise EvaluationError(code)

def question_hash(question):
    return hashlib.sha256(question.encode('utf-8')).hexdigest()

def validate_scope(scope):
    require(type(scope) is dict and set(scope)=={'model','question_sha256','multi_source','max_calls','max_output_tokens','max_input_bytes','max_total_tokens','budget_usd','expires_at'},'EVALUATION_SCOPE_INVALID')
    require(scope['model']=='gpt-5.6-luna' and re.fullmatch('[0-9a-f]{64}',scope['question_sha256']) and type(scope['multi_source']) is bool,'EVALUATION_SCOPE_INVALID')
    for key,cap in {'max_calls':16,'max_output_tokens':600,'max_input_bytes':20000,'max_total_tokens':200000}.items():
        require(type(scope[key]) is int and 0<scope[key]<=cap,'EVALUATION_SCOPE_INVALID')
    try:budget=Decimal(scope['budget_usd'])
    except (TypeError,ValueError,InvalidOperation):raise EvaluationError('EVALUATION_SCOPE_INVALID') from None
    require(budget.is_finite() and Decimal('0')<budget<=Decimal('0.20'),'EVALUATION_SCOPE_INVALID')
    try:expiry=datetime.fromisoformat(scope['expires_at'])
    except (TypeError,ValueError):raise EvaluationError('EVALUATION_SCOPE_INVALID') from None
    require(expiry.tzinfo is not None and expiry>datetime.now(timezone.utc),'EVALUATION_EXPIRED')
    return scope

class EvaluationLedger:
    """승인 하나=질문 한 번 실행. STARTED/실패/종료 ID는 다른 실행에서 재사용 불가."""
    def __init__(self,path):
        self.path=Path(path).absolute()
        root=Path(__file__).resolve().parents[1]
        require(not self.path.is_relative_to(root) and not self.path.is_symlink(),'EVALUATION_LEDGER_LOCATION')
        require(self.path.name!='approvals.sqlite3','EVALUATION_LEDGER_LOCATION')
    def connect(self,readonly=False):
        require(self.path.is_file(),'EVALUATION_APPROVAL_REQUIRED')
        c=None
        try:
            c=sqlite3.connect(self.path.as_uri()+('?mode=ro' if readonly else '?mode=rw'),uri=True,timeout=3)
            c.execute('PRAGMA busy_timeout=3000')
            require(c.execute('PRAGMA quick_check').fetchone()==('ok',),'EVALUATION_LEDGER_INVALID')
            return c
        except (EvaluationError,sqlite3.Error,OSError) as error:
            if c is not None:c.close()
            if isinstance(error,EvaluationError):raise
            raise EvaluationError('EVALUATION_LEDGER_UNAVAILABLE') from None
    @classmethod
    def create(cls,path):
        """승인 관리 담당의 명시적 등록 작업용. 앱/CLI는 호출하지 않는다."""
        ledger=cls(path)
        require(not ledger.path.exists(),'EVALUATION_LEDGER_ALREADY_EXISTS')
        fd=os.open(ledger.path,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600);os.close(fd)
        with sqlite3.connect(ledger.path) as c:
            c.execute('CREATE TABLE grants(id TEXT PRIMARY KEY,scope TEXT NOT NULL,state TEXT NOT NULL,execution TEXT,pid INTEGER,calls INTEGER NOT NULL,tokens INTEGER NOT NULL,reserved TEXT NOT NULL,reported_tokens INTEGER NOT NULL)')
        return ledger
    def authorize(self,approval_id,scope):
        """별도 명시적 사용자 승인을 확인한 관리 코드에서만 호출. CLI 옵션은 승인이 아님."""
        validate_scope(scope)
        require(type(approval_id) is str and re.fullmatch(r'ECOJEJU-EVAL-[A-Za-z0-9-]{8,80}',approval_id),'EVALUATION_ID_INVALID')
        try:
            with self.connect() as c:c.execute('INSERT INTO grants VALUES(?,?,?,NULL,NULL,0,0,?,0)',(approval_id,json.dumps(scope,sort_keys=True),'GRANTED','0'))
        except sqlite3.Error:raise EvaluationError('EVALUATION_APPROVAL_REPLAY') from None
    def peek(self,approval_id,question,multi):
        try:
            with self.connect(True) as c:row=c.execute('SELECT scope,state FROM grants WHERE id=?',(approval_id,)).fetchone()
            require(row is not None,'EVALUATION_APPROVAL_REQUIRED')
            scope=validate_scope(json.loads(row[0]));require(row[1]=='GRANTED','EVALUATION_APPROVAL_REPLAY')
            require(scope['question_sha256']==question_hash(question) and scope['multi_source'] is multi,'EVALUATION_SCOPE_MISMATCH')
            return scope
        except EvaluationError:raise
        except Exception:raise EvaluationError('EVALUATION_LEDGER_UNAVAILABLE') from None
    def reserve(self,approval_id,execution,scope,tokens,cost):
        c=self.connect()
        try:
            c.execute('BEGIN IMMEDIATE')
            row=c.execute('SELECT scope,state,execution,pid,calls,tokens,reserved FROM grants WHERE id=?',(approval_id,)).fetchone()
            require(row is not None and json.loads(row[0])==scope,'EVALUATION_SCOPE_MISMATCH')
            validate_scope(scope)
            require(row[1]=='GRANTED' or row[1]=='STARTED' and row[2]==execution and row[3]==os.getpid(),'EVALUATION_APPROVAL_REPLAY')
            require(row[4]+1<=scope['max_calls'],'PROVIDER_CALL_LIMIT')
            require(row[5]+tokens<=scope['max_total_tokens'],'PROVIDER_TOTAL_TOKEN_LIMIT')
            require(Decimal(row[6])+cost<=Decimal(scope['budget_usd']),'COST_LIMIT')
            c.execute('UPDATE grants SET state=?,execution=?,pid=?,calls=calls+1,tokens=tokens+?,reserved=? WHERE id=?',('STARTED',execution,os.getpid(),tokens,str(Decimal(row[6])+cost),approval_id))
            c.commit()
        except EvaluationError:c.rollback();raise
        except Exception:c.rollback();raise EvaluationError('EVALUATION_LEDGER_UNAVAILABLE') from None
        finally:c.close()
    def usage(self,approval_id,execution,usage):
        require(type(usage) is dict and all(type(usage.get(k)) is int and usage[k]>=0 for k in ('input_tokens','output_tokens','total_tokens')) and usage['total_tokens']==usage['input_tokens']+usage['output_tokens'],'PROVIDER_USAGE_REQUIRED')
        c=self.connect()
        try:
            c.execute('BEGIN IMMEDIATE')
            row=c.execute('SELECT scope,reported_tokens FROM grants WHERE id=? AND execution=? AND state=?',(approval_id,execution,'STARTED')).fetchone()
            require(row is not None,'EVALUATION_APPROVAL_REPLAY')
            require(row[1]+usage['total_tokens']<=json.loads(row[0])['max_total_tokens'],'PROVIDER_TOTAL_TOKEN_LIMIT')
            c.execute('UPDATE grants SET reported_tokens=reported_tokens+? WHERE id=?',(usage['total_tokens'],approval_id));c.commit()
        except EvaluationError:c.rollback();raise
        except Exception:c.rollback();raise EvaluationError('EVALUATION_LEDGER_UNAVAILABLE') from None
        finally:c.close()
    def finish(self,approval_id,execution,success):
        try:
            with self.connect() as c:c.execute('UPDATE grants SET state=? WHERE id=? AND execution=? AND state=?',('COMPLETED' if success else 'FAILED',approval_id,execution,'STARTED'))
        except sqlite3.Error:raise EvaluationError('EVALUATION_LEDGER_UNAVAILABLE') from None

class EvaluationTransport:
    def __init__(self,ledger,approval_id,scope,http):
        self.ledger,self.approval_id,self.scope,self.http=ledger,approval_id,scope,http
        self.execution=uuid.uuid4().hex;self.started=False
    def __call__(self,payload,timeout,key):
        from ecojeju_agent.contracts import AgentError
        try:return self._call(payload,timeout,key)
        except EvaluationError as error:raise AgentError(str(error)) from None
    def _call(self,payload,timeout,key):
        encoded=json.dumps(payload,ensure_ascii=False).encode('utf-8')
        require(payload['model']==self.scope['model'] and len(encoded)<=self.scope['max_input_bytes'] and payload['max_output_tokens']<=self.scope['max_output_tokens'],'EVALUATION_SCOPE_MISMATCH')
        tokens=len(encoded)+1024+payload['max_output_tokens']
        cost=(Decimal(len(encoded)+1024)*Decimal('0.40')+Decimal(payload['max_output_tokens'])*Decimal('2.40'))/Decimal(1000000)
        self.ledger.reserve(self.approval_id,self.execution,self.scope,tokens,cost);self.started=True
        response=self.http(payload,timeout,key)
        self.ledger.usage(self.approval_id,self.execution,response.get('usage'))
        return response
    def finish(self,success):
        if self.started:self.ledger.finish(self.approval_id,self.execution,success)
