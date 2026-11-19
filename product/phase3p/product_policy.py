"""제품 프로세스의 로컬/명시적 Live 통신 경계. 설치 전 프로젝트 검증은 외부 검사기 소유."""
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import datetime, timezone
from threading import Event, current_thread
from pathlib import Path
import os,socket,sys,time,urllib.request
_active = ContextVar('ecojeju_credential_thread', default=None)
_request = ContextVar('ecojeju_live_http_permission', default=None)
_installed=False

@contextmanager
def live_context():
    """Allow the product credential loader on the current thread only."""
    token=_active.set(current_thread())
    try:yield
    finally:_active.reset(token)

@contextmanager
def live_requests(expires,cancelled=None):
    """Bind only the HTTP callback for this approved attempt, including on worker threads."""
    if _active.get() is not current_thread():
        raise RuntimeError('PREVIEW_LIVE_SCOPE_MISSING')
    revoked = Event()

    @contextmanager
    def request(deadline=None):
        def is_live():
            return (not revoked.is_set() and (cancelled is None or not cancelled.is_set())
                    and datetime.now(timezone.utc) < expires
                    and (deadline is None or time.monotonic() < deadline))

        if not is_live():
            raise RuntimeError('PREVIEW_APPROVAL_EXPIRED_OR_CLOSED')
        token = _request.set((current_thread(), is_live))
        try:
            yield
        finally:
            _request.reset(token)

    try:
        yield request
    finally:
        # A timed-out/cancelled legacy worker may still be unwinding.
        revoked.set()


def install(allow_live=False,interactive=False):
    global _installed
    if _installed:return
    _installed=True
    if not allow_live:
        for name in ('OPENAI_API_KEY','ECOJEJU_LLM_API_KEY'):os.environ.pop(name,None)
    original_dns=socket.getaddrinfo;ips=set()
    def network_enabled():
        permission = _request.get()
        return allow_live or (interactive and permission is not None
                              and permission[0] is current_thread() and permission[1]())
    def deny():raise RuntimeError('RC2_OFFLINE_NETWORK_BLOCKED')
    def dns(host,port,*a,**kw):
        if host not in ('127.0.0.1','localhost','::1') and not (network_enabled() and host=='api.openai.com'):deny()
        result=original_dns(host,port,*a,**kw)
        if host=='api.openai.com':ips.update(item[4][0] for item in result)
        return result
    socket.getaddrinfo=dns
    def audit(event,args):
        if event=='open' and isinstance(args[0],(str,bytes)):
            path=Path(os.fsdecode(args[0]))
            if path.name=='.env.local':
                expected=Path(os.environ.get('ECOJEJU_KEY_DIRECTORY') or os.environ.get('ECOJEJU_PRODUCT_HOME','/nonexistent'))/'.env.local'
                credential_thread = interactive and _active.get() is current_thread()
                if not (allow_live or credential_thread) or path.absolute()!=expected.absolute():
                    raise PermissionError('RC2_SECRET_FILE_READ_BLOCKED')
            if path.name=='approvals.sqlite3' or path.suffix in ('.key','.pem') and 'private' in path.name.lower():raise PermissionError('RC2_SECRET_FILE_READ_BLOCKED')
        if event in ('socket.connect','socket.bind'):
            addr=args[1]
            if not isinstance(addr,tuple):deny()
            if addr[0] not in ('127.0.0.1','::1') and not (event=='socket.connect' and network_enabled() and addr[0] in ips and addr[1]==443):deny()
        if event=='socket.sendto':deny()
    sys.addaudithook(audit)
