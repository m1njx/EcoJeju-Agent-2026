"""제품용 설정 가능한 총량 원장. 기존 질문별 EvaluationLedger 앞에 추가한다."""
from contextlib import contextmanager
from datetime import datetime,timedelta,timezone
from decimal import Decimal as D
from pathlib import Path
import hashlib,json,os,sqlite3,threading,uuid
import time

ROOT=Path(__file__).resolve().parents[1]
MODEL='gpt-5.6-luna'
DEFAULT_LIMITS={'model':MODEL,'max_questions':0,'max_calls':120,'max_question_calls':8,
        'max_output_tokens':600,'max_input_bytes':20000,'max_reserved_tokens':1000000,
        'budget_usd':'1.00','max_minutes':0}
LIMITS=DEFAULT_LIMITS

def validate_limits(scope):
    require(type(scope) is dict and set(scope)==set(DEFAULT_LIMITS),'PREVIEW_SCOPE_MISMATCH')
    require(scope['model']==MODEL,'PREVIEW_SCOPE_MISMATCH')
    for field,low,high in [('max_questions',0,10000),('max_calls',1,10000),('max_question_calls',1,16),
                           ('max_output_tokens',1,600),('max_input_bytes',1000,20000),
                           ('max_reserved_tokens',1000,100000000),('max_minutes',0,10080)]:
        require(type(scope[field]) is int and low<=scope[field]<=high,'PREVIEW_SCOPE_MISMATCH')
    try:cost=D(scope['budget_usd'])
    except Exception:raise PreviewError('PREVIEW_SCOPE_MISMATCH') from None
    require(cost.is_finite() and D('0')<cost<=D('100'),'PREVIEW_SCOPE_MISMATCH')
    return scope

LOCK=threading.Lock()
LIVE_SOCKET_TIMEOUT = 10.0
LIVE_RESPONSE_DEADLINE = 12.0
LIVE_LEGACY_QUESTION_DEADLINE = 45.0

class PreviewError(ValueError):
    def __init__(self,code):self.code=code;super().__init__(code)

def require(value,code):
    if not value:raise PreviewError(code)

def now():return datetime.now(timezone.utc)
def digest(text):return hashlib.sha256(text.encode('utf-8')).hexdigest()
def scope_hash(scope):return digest(json.dumps(scope,sort_keys=True))

class Session:
    def __init__(self,path):
        self.path=Path(path).absolute()
        require(not self.path.is_relative_to(ROOT) and self.path.name=='evaluation.sqlite3','PREVIEW_LEDGER_LOCATION')
        require(not any(p.is_symlink() for p in (self.path,*self.path.parents)),'PREVIEW_LEDGER_LOCATION')

    @contextmanager
    def connect(self):
        require(self.path.is_file(),'PREVIEW_LEDGER_UNAVAILABLE')
        c=None
        try:
            c=sqlite3.connect(self.path.as_uri()+'?mode=rw',uri=True,timeout=5)
            c.row_factory=sqlite3.Row
            require(c.execute('PRAGMA quick_check').fetchone()[0]=='ok','PREVIEW_LEDGER_CORRUPT')
            yield c
            c.commit()
        except PreviewError:
            if c:c.rollback()
            raise
        except (sqlite3.Error,OSError,ValueError,KeyError,TypeError):
            if c:c.rollback()
            raise PreviewError('PREVIEW_LEDGER_UNAVAILABLE') from None
        finally:
            if c:c.close()

    @classmethod
    def prepare(cls,path,limits=None):
        limits=validate_limits(dict(DEFAULT_LIMITS if limits is None else limits))
        from phase4p.evaluation import EvaluationLedger
        path=Path(path).absolute()
        require(not path.parent.exists(),'PREVIEW_DIRECTORY_EXISTS')
        path.parent.mkdir(parents=True,mode=0o700)
        if os.name=='nt':
            import subprocess
            try:
                account=subprocess.check_output(['whoami'],text=True).strip()
                subprocess.run(['icacls',str(path.parent),'/inheritance:r','/grant:r',account+':(OI)(CI)F'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            except Exception:raise PreviewError('PREVIEW_WINDOWS_ACL_REQUIRED') from None
        EvaluationLedger.create(path)
        session=cls(path)
        with session.connect() as c:
            c.executescript('''
              CREATE TABLE preview_session(id TEXT PRIMARY KEY, state TEXT NOT NULL,
                scope TEXT NOT NULL, scope_hash TEXT NOT NULL, approval_ref TEXT,
                expires TEXT, questions INTEGER NOT NULL DEFAULT 0,
                calls INTEGER NOT NULL DEFAULT 0, reserved_tokens INTEGER NOT NULL DEFAULT 0,
                reserved TEXT NOT NULL DEFAULT '0', input_tokens INTEGER NOT NULL DEFAULT 0,
                output_tokens INTEGER NOT NULL DEFAULT 0, estimated TEXT NOT NULL DEFAULT '0',
                stop_code TEXT);
              CREATE TABLE preview_attempts(id TEXT PRIMARY KEY, grant_id TEXT UNIQUE NOT NULL,
                question_hash TEXT NOT NULL, pid INTEGER NOT NULL, state TEXT NOT NULL);
              CREATE TABLE preview_requests(seq INTEGER PRIMARY KEY, attempt TEXT NOT NULL,
                payload_hash TEXT NOT NULL, state TEXT NOT NULL, http_status INTEGER,
                input_tokens INTEGER, output_tokens INTEGER, error_code TEXT,
                UNIQUE(attempt,payload_hash));
            ''')
            aid='ECOJEJU-EVAL-PRODUCT-'+uuid.uuid4().hex
            c.execute('INSERT INTO preview_session(id,state,scope,scope_hash) VALUES(?,?,?,?)',
                      (aid,'PENDING_APPROVAL',json.dumps(limits,sort_keys=True),scope_hash(limits)))
        return session

    def row(self,c):
        rows=c.execute('SELECT * FROM preview_session').fetchall()
        require(len(rows)==1,'PREVIEW_LEDGER_CORRUPT')
        row=dict(rows[0]);scope=json.loads(row['scope'])
        validate_limits(scope)
        require(row['scope_hash']==scope_hash(scope),'PREVIEW_SCOPE_MISMATCH')
        return row,scope

    def approve(self,*,approved_scope_hash,source_reference):
        """제품 UI의 명시적 유료 동의 또는 관리자의 확인 후 일회 승인한다.

        승인 원문 진위를 자동 판별하지 않는다. 호출자는 실제 동의와 정확한 scope를
        대조해야 한다. 준비/서버 시작은 이 메서드를 호출하지 않는다.
        """
        require(type(source_reference) is str and 8<=len(source_reference)<=120,'PREVIEW_APPROVAL_REQUIRED')
        with self.connect() as c:
            c.execute('BEGIN IMMEDIATE');row,scope=self.row(c)
            require(row['state']=='PENDING_APPROVAL','PREVIEW_APPROVAL_REPLAY')
            require(approved_scope_hash==row['scope_hash'],'PREVIEW_SCOPE_MISMATCH')
            c.execute('UPDATE preview_session SET state=?,approval_ref=?,expires=?',
                      ('ACTIVE',source_reference,(now()+timedelta(minutes=scope['max_minutes'])).isoformat() if scope['max_minutes'] else None))

    def active(self,row):
        require(row['approval_ref'] is not None,'PREVIEW_APPROVAL_REQUIRED')
        if row['expires'] is not None:require(datetime.fromisoformat(row['expires'])>now(),'PREVIEW_APPROVAL_EXPIRED')

    def begin(self,question,multi=True,*,submission_id=None):
        require(type(question) is str and 0<len(question.strip())<=1000,'PREVIEW_QUESTION_INVALID')
        from phase3p.service import redact
        with self.connect() as c:
            c.execute('BEGIN IMMEDIATE');row,scope=self.row(c)
            require(row['state']!='PENDING_APPROVAL','PREVIEW_APPROVAL_REQUIRED')
            if submission_id is not None:
                require(type(submission_id) is str and len(submission_id)==32
                        and all(c in '0123456789abcdef' for c in submission_id),'PREVIEW_SUBMISSION_ID')
                require(c.execute('SELECT 1 FROM preview_attempts WHERE id=?',(submission_id,)).fetchone() is None,
                        'PREVIEW_DUPLICATE_SUBMISSION')
            require(row['state']=='ACTIVE','PREVIEW_SESSION_STOPPED')
            self.active(row)
            require(not scope['max_questions'] or row['questions']<scope['max_questions'],'PREVIEW_QUESTION_LIMIT')
            require(row['calls']<scope['max_calls'],'PROVIDER_CALL_LIMIT')
            require(D(row['reserved'])<D(scope['budget_usd']),'COST_LIMIT')
            require(row['reserved_tokens']<scope['max_reserved_tokens'],'PROVIDER_TOTAL_TOKEN_LIMIT')
            aid=submission_id or uuid.uuid4().hex
            grant='ECOJEJU-EVAL-PRODUCTQ-'+uuid.uuid4().hex
            c.execute('INSERT INTO preview_attempts VALUES(?,?,?,?,?)',
                      (aid,grant,digest(redact(question)),os.getpid(),'RUNNING'))
            c.execute('UPDATE preview_session SET state=?,questions=questions+1',('RUNNING',))
            question_scope={'model':MODEL,'question_sha256':digest(redact(question)),'multi_source':multi,
                'max_calls':min(16,scope['max_question_calls'],scope['max_calls']-row['calls']),
                'max_output_tokens':scope['max_output_tokens'],'max_input_bytes':scope['max_input_bytes'],
                'max_total_tokens':min(200000,scope['max_reserved_tokens']-row['reserved_tokens']),
                'budget_usd':str(min(D('.20'),D(scope['budget_usd'])-D(row['reserved']))),'expires_at':row['expires'] or (now()+timedelta(minutes=30)).isoformat()}
            return aid,grant,question_scope

    def reserve(self,attempt,payload):
        require(type(payload) is dict and payload.get('model')==MODEL,'PREVIEW_REQUEST_SCOPE')
        output=payload.get('max_output_tokens')
        require(type(output) is int and 0<output<=LIMITS['max_output_tokens'],'PREVIEW_REQUEST_SCOPE')
        raw=json.dumps(payload,ensure_ascii=False).encode('utf-8');size=len(raw)
        require(size<=LIMITS['max_input_bytes'],'PROVIDER_INPUT_LIMIT')
        tokens=size+1024+output
        cost=(D(size+1024)*D('.40')+D(output)*D('2.40'))/D(1000000)
        with self.connect() as c:
            c.execute('BEGIN IMMEDIATE');row,scope=self.row(c)
            require(row['state']=='RUNNING','PREVIEW_SESSION_STOPPED');self.active(row)
            a=c.execute('SELECT * FROM preview_attempts WHERE id=?',(attempt,)).fetchone()
            require(a is not None and a['state']=='RUNNING' and a['pid']==os.getpid(),'PREVIEW_ATTEMPT_MISMATCH')
            used=c.execute('SELECT COUNT(*) FROM preview_requests WHERE attempt=?',(attempt,)).fetchone()[0]
            require(used<scope['max_question_calls'] and row['calls']<scope['max_calls'],'PROVIDER_CALL_LIMIT')
            require(row['reserved_tokens']+tokens<=scope['max_reserved_tokens'],'PROVIDER_TOTAL_TOKEN_LIMIT')
            require(D(row['reserved'])+cost<=D(scope['budget_usd']),'COST_LIMIT')
            hashed=hashlib.sha256(raw).hexdigest()
            require(c.execute('SELECT 1 FROM preview_requests WHERE attempt=? AND payload_hash=?',(attempt,hashed)).fetchone() is None,'PREVIEW_DUPLICATE_REQUEST')
            seq=row['calls']+1
            c.execute('INSERT INTO preview_requests(seq,attempt,payload_hash,state) VALUES(?,?,?,?)',(seq,attempt,hashed,'RESERVED'))
            c.execute('UPDATE preview_session SET calls=calls+1,reserved_tokens=reserved_tokens+?,reserved=?',
                      (tokens,str(D(row['reserved'])+cost)))
            return seq

    def response(self,attempt,seq,response,http_status,deadline):
        require(http_status==200,'PREVIEW_HTTP_STATUS')
        require(type(response) is dict,'PROVIDER_RESPONSE_INVALID')
        model=response.get('model')
        require(type(model) is str and (model==MODEL or model.startswith(MODEL+'-')),'PREVIEW_MODEL_MISMATCH')
        usage=response.get('usage')
        require(type(usage) is dict and all(type(usage.get(k)) is int and usage[k]>=0 for k in ('input_tokens','output_tokens','total_tokens')),'PROVIDER_USAGE_REQUIRED')
        require(usage['input_tokens']+usage['output_tokens']==usage['total_tokens'] and usage['output_tokens']<=600 and usage['input_tokens']<=22000,'PROVIDER_USAGE_LIMIT')
        with self.connect() as c:
            c.execute('BEGIN IMMEDIATE');row,scope=self.row(c)
            require(time.monotonic()<deadline,'PROVIDER_DEADLINE_EXCEEDED')
            require(row['state']=='RUNNING','PREVIEW_SESSION_STOPPED')
            self.active(row)
            request=c.execute(
                """SELECT r.state FROM preview_requests r JOIN preview_attempts a ON r.attempt=a.id
                   WHERE r.seq=? AND a.id=? AND a.state='RUNNING' AND a.pid=?""",
                (seq,attempt,os.getpid())).fetchone()
            require(request is not None and request['state']=='RESERVED','PREVIEW_DUPLICATE_RESPONSE')
            total=row['input_tokens']+row['output_tokens']+usage['total_tokens']
            require(total<=scope['max_reserved_tokens'],'PROVIDER_TOTAL_TOKEN_LIMIT')
            estimate=(D(usage['input_tokens'])*D('.20')+D(usage['output_tokens'])*D('1.20'))/D(1000000)
            c.execute('UPDATE preview_requests SET state=?,http_status=?,input_tokens=?,output_tokens=? WHERE seq=?',
                      ('RECEIVED',http_status,usage['input_tokens'],usage['output_tokens'],seq))
            c.execute('UPDATE preview_session SET input_tokens=input_tokens+?,output_tokens=output_tokens+?,estimated=?',
                      (usage['input_tokens'],usage['output_tokens'],str(D(row['estimated'])+estimate)))

    def request_failed(self,seq,code,status=None):
        with self.connect() as c:
            c.execute("UPDATE preview_requests SET state='FAILED',http_status=?,error_code=? WHERE seq=? AND state='RESERVED'",
                      (status,code,seq))

    def finish(self,attempt,success,code=None):
        with self.connect() as c:
            c.execute('BEGIN IMMEDIATE');row,scope=self.row(c)
            a=c.execute('SELECT * FROM preview_attempts WHERE id=?',(attempt,)).fetchone()
            require(a is not None and a['state']=='RUNNING' and a['pid']==os.getpid(),'PREVIEW_ATTEMPT_MISMATCH')
            state='ACTIVE' if success else 'HALTED'
            if success and ((scope['max_questions'] and row['questions']>=scope['max_questions']) or row['calls']>=scope['max_calls']):state='COMPLETED'
            if not success:
                c.execute("UPDATE preview_requests SET state='FAILED',error_code=? WHERE attempt=? AND state='RESERVED'",
                          (code or 'PREVIEW_EXECUTION_CANCELLED',attempt))
            c.execute('UPDATE preview_attempts SET state=? WHERE id=?',('COMPLETED' if success else 'FAILED',attempt))
            c.execute('UPDATE preview_session SET state=?,stop_code=?',(state,code))

    def snapshot(self):
        with self.connect() as c:
            row,scope=self.row(c)
            unknown=c.execute("SELECT COUNT(*) FROM preview_requests WHERE input_tokens IS NULL").fetchone()[0]
            grants=c.execute('SELECT COUNT(*) FROM grants').fetchone()[0]
        return {'approval_id':row['id'],'state':row['state'],'scope':scope,'scope_sha256':row['scope_hash'],
                'expires':row['expires'],'questions':row['questions'],'api_requests':row['calls'],
                'reported_input_tokens':row['input_tokens'],'reported_output_tokens':row['output_tokens'],
                'reported_tokens':row['input_tokens']+row['output_tokens'],'reserved_tokens':row['reserved_tokens'],
                'reserved_cost_usd':row['reserved'],'estimated_cost_usd':row['estimated'],
                'usage_unknown_requests':unknown,'question_grants':grants,'stop_code':row['stop_code']}

@contextmanager
def evaluation_environment(path,grant):
    names={'ECOJEJU_EVALUATION_LEDGER':str(path),'ECOJEJU_EVALUATION_APPROVAL_ID':grant}
    previous={k:os.environ.get(k) for k in names}
    try:
        os.environ.update(names);yield
    finally:
        for key,value in previous.items():
            if value is None:os.environ.pop(key,None)
            else:os.environ[key]=value

def safe_code(error):
    import re
    code=getattr(error,'code',str(error))
    return code if type(code) is str and re.fullmatch('[A-Z_]+',code) else 'PREVIEW_EXECUTION_FAILED'

def run_live(session,question,multi=True,*,context_result=None,submission_id=None,cancelled=None):
    """실제 경로. 키 로더는 승인 확인 뒤에만 실행한다. 테스트 transport 옵션 없음."""
    from ecojeju_agent.contracts import AgentError,Limits,bounded
    from phase3p import provider_runtime as native,service_router
    from phase3p.multi_service import run_analysis
    from phase4p.evaluation import EvaluationLedger
    from phase3p.product_credentials import local_environment
    from phase3p.product_policy import live_requests
    # 프로세스 내 환경 주입을 직렬화한다. 프로세스 간에는 SQLite RUNNING이 차단한다.
    def require_running():
        require(cancelled is None or not cancelled.is_set(),'PREVIEW_EXECUTION_CANCELLED')

    with LOCK:
        require_running()
        attempt,grant,scope=session.begin(question,multi,submission_id=submission_id)
        lease=None;success=False;code=None
        try:
            ledger=EvaluationLedger(session.path);ledger.authorize(grant,scope)
            expires = datetime.fromisoformat(scope['expires_at'])
            with evaluation_environment(session.path,grant),local_environment(),live_requests(expires,cancelled) as live_request:
                provider,lease=native.make_provider(question,multi,mode='LIVE')
                http=lease.http
                def observed(payload,timeout,key):
                    require_running()
                    started=time.monotonic()
                    deadline=started+min(LIVE_RESPONSE_DEADLINE,timeout,(expires-now()).total_seconds())
                    require(deadline>started,'PREVIEW_APPROVAL_EXPIRED')
                    seq=session.reserve(attempt,payload)
                    provider.last_http_status = None

                    def request_once():
                        remaining=deadline-time.monotonic()
                        require(remaining>0,'PROVIDER_DEADLINE_EXCEEDED')
                        # The worker can perform this HTTP operation only. Ledger and provider
                        # orchestration stay on the caller even if the socket returns late.
                        with live_request(deadline):
                            return http(payload,min(LIVE_SOCKET_TIMEOUT,remaining),key)

                    try:
                        remaining=deadline-time.monotonic()
                        require(remaining>0,'PROVIDER_DEADLINE_EXCEEDED')
                        response=bounded(request_once,remaining,timeout_code='PROVIDER_DEADLINE_EXCEEDED')
                        require_running()
                        require(now()<expires,'PREVIEW_APPROVAL_EXPIRED')
                        session.response(attempt,seq,response,provider.last_http_status,deadline)
                        return response
                    except Exception as exc:
                        failure=('PREVIEW_EXECUTION_CANCELLED' if cancelled is not None and cancelled.is_set()
                                 else safe_code(exc))
                        if now()>=expires and failure in {'PROVIDER_DEADLINE_EXCEEDED','PREVIEW_APPROVAL_EXPIRED_OR_CLOSED'}:
                            failure='PREVIEW_APPROVAL_EXPIRED'
                        status=None if failure in {'PROVIDER_DEADLINE_EXCEEDED','PREVIEW_APPROVAL_EXPIRED'} else provider.last_http_status
                        session.request_failed(seq,failure,status)
                        raise AgentError(failure) from None

                lease.http=observed
                provider.legacy_limits=Limits(total_timeout=LIVE_LEGACY_QUESTION_DEADLINE)
                provider.propose_with_transport_deadline=provider.propose
                result=run_analysis(question,provider=native.CandidateBridge(provider),context_result=context_result) if multi else native.legacy.run_analysis(question,provider=provider)
                require_running()
                if result['status'] in {'PROVIDER_TIMEOUT','PROVIDER_DEADLINE_EXCEEDED','PREVIEW_APPROVAL_EXPIRED','TOTAL_TIMEOUT'}:
                    raise PreviewError(result['status'])
                require(result['status'] in {'COMPLETED','LIMITED','UNSUPPORTED','NEEDS_CLARIFICATION'},'PREVIEW_COMPLETION_INVALID')
                service_router.exports(result)  # 기존 완료/다운로드 검증도 성공해야 세션을 계속한다.
                require_running()
                require(now()<expires,'PREVIEW_APPROVAL_EXPIRED')
                success=True
                return result
        except Exception as exc:
            code=('PREVIEW_EXECUTION_CANCELLED' if cancelled is not None and cancelled.is_set() else safe_code(exc))
            raise PreviewError(code) from None
        except BaseException:
            code='PREVIEW_EXECUTION_CANCELLED'
            raise
        finally:
            try:
                if lease is not None:lease.finish(success)
            finally:session.finish(attempt,success,code)
