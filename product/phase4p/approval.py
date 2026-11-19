"""유료 CLI 공통 승인 원장. SQLite 원자 예약은 실패해도 재사용하지 않는다.

authorize는 사용자 명시 승인을 확인한 관리 작업에서만 호출한다.
CLI flags/모델/사용자 질문으로 승인을 자동 등록하지 않는다.
"""
from datetime import datetime,timezone
from decimal import Decimal
import json
import os
from pathlib import Path
import re
import sqlite3
import uuid

from ecojeju_agent.contracts import AgentError

ROOT=Path(__file__).resolve().parents[1]
LEDGER=ROOT/'phase4p/live/approval_state/approvals.sqlite3'
CASE_IDS=['normal','unsupported','comparison','quality','multistep']


def now():return datetime.now(timezone.utc).isoformat()
def valid_id(value):return type(value) is str and re.fullmatch(r'ECOJEJU-LIVE-\d{8}-\d{2}',value) is not None


def scope_for(config):
    return {'model':config.model,'max_calls':config.max_calls,'max_output_tokens':config.max_output_tokens,
        'max_input_bytes':config.max_input_bytes,'max_input_tokens':config.max_input_tokens,
        'max_total_tokens':config.max_total_tokens,'budget_usd':str(config.max_cost_usd),'case_ids':CASE_IDS.copy()}


def validate_scope(value):
    caps={'max_calls':16,'max_output_tokens':600,'max_input_bytes':20000,'max_input_tokens':22000,'max_total_tokens':200000}
    if (type(value) is not dict or set(value)!=set(caps)|{'model','budget_usd','case_ids'}
        or value['model']!='gpt-5.6-luna' or value['case_ids']!=CASE_IDS
        or any(type(value[k]) is not int or not 0<value[k]<=cap for k,cap in caps.items())):
        raise AgentError('APPROVAL_SCOPE_MISMATCH')
    try:budget=Decimal(value['budget_usd'])
    except Exception:raise AgentError('APPROVAL_SCOPE_MISMATCH') from None
    if not budget.is_finite() or not 0<budget<=Decimal('0.20'):raise AgentError('APPROVAL_SCOPE_MISMATCH')


def historical_usage():
    """정식 실제 결과만 읽는다. QA/scratch/Mock 원본은 승인 증거로 쓰지 않는다."""
    used={}
    try:
        for p in sorted((ROOT/'phase4p/readiness/live_results').glob('*.json')):
            record=json.loads(p.read_text(encoding="utf-8"))
            if record.get('mode')!='LIVE_PROVIDER':continue
            aid=record.get('approval_reference')
            if not valid_id(aid):raise ValueError('승인 없는 실제 이력')
            used.setdefault(aid,[]).append(p.relative_to(ROOT).as_posix())
        guards=[ROOT/'phase4p/live/evidence/one_shot_guard.json',
                ROOT/'phase4p/live/final_recovery/evidence/session_guard_05.json',
                ROOT/'phase4p/live/autonomous_recovery/evidence/session_guard_06.json',
                ROOT/'phase4p/live/direct_key_recovery/full_access_resume/evidence/session_guard_07.json']
        for p in guards:
            if not p.exists():continue
            record=json.loads(p.read_text(encoding="utf-8"));aid=record.get('approval_id')
            if valid_id(aid):used.setdefault(aid,[]).append(p.relative_to(ROOT).as_posix())
    except Exception:raise AgentError('APPROVAL_HISTORY_UNREADABLE') from None
    return used


class ApprovalLedger:
    def __init__(self,path,history=None):self.path=Path(path);self.history=history or (lambda:{})

    @classmethod
    def create(cls,path,history=None):
        """명시적인 최초 구축만 수행. 기존/손상 원장은 자동 복구하지 않는다."""
        path=Path(path);path.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
        fd=os.open(path,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600);os.close(fd)
        connection=sqlite3.connect(path)
        try:
            connection.executescript('''
                PRAGMA user_version=1;
                CREATE TABLE approvals(approval_id TEXT PRIMARY KEY,scope TEXT NOT NULL,authority TEXT NOT NULL,
                    state TEXT NOT NULL CHECK(state IN ('GRANTED','CONSUMED')),execution_id TEXT UNIQUE,
                    evidence_refs TEXT NOT NULL,created_at TEXT NOT NULL);
                CREATE TABLE executions(execution_id TEXT PRIMARY KEY,approval_id TEXT NOT NULL UNIQUE REFERENCES approvals(approval_id),
                    outcome TEXT NOT NULL CHECK(outcome IN ('STARTED','COMPLETED','FAILED','IMPORTED')),created_at TEXT NOT NULL,owner_pid INTEGER NOT NULL);
            ''');connection.commit()
        finally:connection.close()
        obj=cls(path,history);obj.synchronize();return obj

    def _open(self):
        c=None
        try:
            if self.path.is_symlink() or not self.path.is_file() or not self.path.stat().st_mode&0o222:
                raise OSError('원장 접근 불가')
            c=sqlite3.connect(self.path.resolve().as_uri()+'?mode=rw',uri=True,timeout=5)
            c.execute('PRAGMA foreign_keys=ON');c.execute('PRAGMA busy_timeout=5000')
            if c.execute('PRAGMA user_version').fetchone()!=(1,) or c.execute('PRAGMA quick_check').fetchall()!=[('ok',)]:
                c.close();raise ValueError('원장 구조 오류')
            if c.execute('PRAGMA foreign_key_check').fetchall():c.close();raise ValueError('원장 연결 오류')
            for aid,scope,authority,state,eid in c.execute('SELECT approval_id,scope,authority,state,execution_id FROM approvals'):
                if not valid_id(aid) or state not in ('GRANTED','CONSUMED'):raise ValueError('원장 값 오류')
                if state=='GRANTED':
                    validate_scope(json.loads(scope))
                    if authority!='USER_EXPLICIT' or eid is not None:raise ValueError('승인 권위 오류')
                elif not eid or c.execute('SELECT approval_id FROM executions WHERE execution_id=?',(eid,)).fetchone()!=(aid,):
                    raise ValueError('원장 실행 연결 오류')
            for eid,linked,state in c.execute('SELECT e.execution_id,a.execution_id,a.state FROM executions e JOIN approvals a USING(approval_id)'):
                if state!='CONSUMED' or eid!=linked:raise ValueError('역방향 원장 연결 오류')
            return c
        except Exception:
            if c is not None:c.close()
            raise AgentError('APPROVAL_LEDGER_UNAVAILABLE') from None

    def _import(self,c):
        for aid,refs in self.history().items():
            if not valid_id(aid):raise AgentError('APPROVAL_HISTORY_UNREADABLE')
            row=c.execute('SELECT state FROM approvals WHERE approval_id=?',(aid,)).fetchone()
            if row==('CONSUMED',):continue
            eid='historical:'+aid
            if row is None:
                c.execute('INSERT INTO approvals VALUES(?,?,?,?,?,?,?)',(aid,'{}','HISTORICAL_EVIDENCE','CONSUMED',eid,json.dumps(refs),now()))
            else:c.execute('UPDATE approvals SET state=?,execution_id=?,evidence_refs=? WHERE approval_id=?',('CONSUMED',eid,json.dumps(refs),aid))
            c.execute('INSERT INTO executions VALUES(?,?,?,?,?)',(eid,aid,'IMPORTED',now(),0))

    def _write(self,fn):
        c=self._open()
        try:
            c.execute('BEGIN IMMEDIATE');self._import(c);result=fn(c);c.commit();return result
        except AgentError:c.rollback();raise
        except Exception:c.rollback();raise AgentError('APPROVAL_LEDGER_UNAVAILABLE') from None
        finally:c.close()

    def synchronize(self):return self._write(lambda c:None)

    def authorize(self,aid,scope):
        """신규 사용자 승인을 확인한 관리 코드 전용. 어떤 CLI도 호출하지 않는다."""
        if not valid_id(aid):raise AgentError('APPROVAL_NOT_REGISTERED')
        validate_scope(scope)
        def insert(c):
            if c.execute('SELECT 1 FROM approvals WHERE approval_id=?',(aid,)).fetchone():raise AgentError('APPROVAL_PREVIOUSLY_USED')
            c.execute('INSERT INTO approvals VALUES(?,?,?,?,?,?,?)',(aid,json.dumps(scope,sort_keys=True),'USER_EXPLICIT','GRANTED',None,'[]',now()))
        return self._write(insert)

    def _eligible(self,c,aid,scope=None):
        if not valid_id(aid):raise AgentError('APPROVAL_NOT_REGISTERED')
        row=c.execute('SELECT state,scope FROM approvals WHERE approval_id=?',(aid,)).fetchone()
        if row is None:raise AgentError('APPROVAL_NOT_REGISTERED')
        if row[0]!='GRANTED':raise AgentError('APPROVAL_PREVIOUSLY_USED')
        if scope is not None:
            validate_scope(scope);granted=json.loads(row[1])
            if (scope['model']!=granted['model'] or scope['case_ids']!=granted['case_ids']
                or any(scope[k]>granted[k] for k in ('max_calls','max_output_tokens','max_input_bytes','max_input_tokens','max_total_tokens'))
                or Decimal(scope['budget_usd'])>Decimal(granted['budget_usd'])):raise AgentError('APPROVAL_SCOPE_MISMATCH')

    def check(self,aid,scope=None):return self._write(lambda c:self._eligible(c,aid,scope))

    def reserve(self,aid,scope):
        def reserve(c):
            self._eligible(c,aid,scope);eid=uuid.uuid4().hex
            c.execute('UPDATE approvals SET state=?,execution_id=? WHERE approval_id=? AND state=?',('CONSUMED',eid,aid,'GRANTED'))
            if c.execute('SELECT changes()').fetchone()[0]!=1:raise AgentError('APPROVAL_PREVIOUSLY_USED')
            c.execute('INSERT INTO executions VALUES(?,?,?,?,?)',(eid,aid,'STARTED',now(),os.getpid()));return eid
        return self._write(reserve)

    def assert_started(self,eid,scope):
        validate_scope(scope)
        c=self._open()
        try:
            row=c.execute("SELECT a.scope,e.outcome,e.owner_pid FROM executions e JOIN approvals a USING(approval_id) WHERE e.execution_id=? AND a.state='CONSUMED' AND a.execution_id=e.execution_id",(eid,)).fetchone()
            if row is None or row[1:]!=('STARTED',os.getpid()):raise AgentError('APPROVAL_EXECUTION_INVALID')
            granted=json.loads(row[0])
            if scope['model']!=granted['model'] or scope['case_ids']!=granted['case_ids'] or any(scope[k]>granted[k] for k in ('max_calls','max_output_tokens','max_input_bytes','max_input_tokens','max_total_tokens')) or Decimal(scope['budget_usd'])>Decimal(granted['budget_usd']):
                raise AgentError('APPROVAL_SCOPE_MISMATCH')
        except AgentError:raise
        except Exception:raise AgentError('APPROVAL_LEDGER_UNAVAILABLE') from None
        finally:c.close()

    def finish(self,eid,success):
        def finish(c):
            c.execute('UPDATE executions SET outcome=? WHERE execution_id=? AND outcome=?',('COMPLETED' if success else 'FAILED',eid,'STARTED'))
            if c.execute('SELECT changes()').fetchone()[0]!=1:raise AgentError('APPROVAL_EXECUTION_INVALID')
        return self._write(finish)


def policy():return ApprovalLedger(LEDGER,historical_usage)


def check_approval(aid):return policy().check(aid)
