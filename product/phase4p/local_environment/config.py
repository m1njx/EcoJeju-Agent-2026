""".env.local만 읽는다. 셸 실행/변수 확장/환경 키 fallback 없음."""
from contextlib import contextmanager
from pathlib import Path
import os,re,ssl,stat,subprocess,sys

ROOT=Path(__file__).resolve().parents[2]

class LocalConfigError(ValueError):
    def __init__(self,code):
        self.code=code
        super().__init__(code)


def load_local_key(root=ROOT):
    path=Path(root)/'.env.local';fd=None
    try:
        fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK)
        info=os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink!=1:raise LocalConfigError('LOCAL_ENV_UNSAFE_FILE')
        if info.st_uid!=os.geteuid() or stat.S_IMODE(info.st_mode)!=0o600:raise LocalConfigError('LOCAL_ENV_PERMISSIONS')
        if info.st_size>16384:raise LocalConfigError('LOCAL_ENV_TOO_LARGE')
        raw=os.read(fd,16385)
        if len(raw)>16384:raise LocalConfigError('LOCAL_ENV_TOO_LARGE')
    except FileNotFoundError:raise LocalConfigError('LOCAL_ENV_MISSING') from None
    except LocalConfigError:raise
    except OSError:raise LocalConfigError('LOCAL_ENV_UNSAFE_FILE') from None
    finally:
        if fd is not None:os.close(fd)
    try:text=raw.decode('utf-8-sig')
    except UnicodeError:raise LocalConfigError('LOCAL_ENV_ENCODING') from None
    found=[]
    for line in text.splitlines():
        s=line.strip()
        if not s or s.startswith('#'):continue
        if s.startswith('export '):s=s[7:].lstrip()
        if '=' not in s:raise LocalConfigError('LOCAL_ENV_SYNTAX')
        name,value=s.split('=',1)
        if name.strip()!='OPENAI_API_KEY':continue
        value=value.strip()
        if value.startswith(('"',"'")):
            q=value[0];end=value.find(q,1)
            if end<0 or (value[end+1:].strip() and not value[end+1:].lstrip().startswith('#')):
                raise LocalConfigError('LOCAL_ENV_SYNTAX')
            value=value[1:end]
        else:value=re.split(r'\s+#',value,maxsplit=1)[0].strip()
        found.append(value)
    if len(found)>1:raise LocalConfigError('LOCAL_ENV_DUPLICATE_KEY')
    if not found or not found[0]:raise LocalConfigError('LOCAL_ENV_KEY_MISSING')
    key=found[0]
    if len(key)>1024 or any(ord(c)<33 or ord(c)>126 for c in key):raise LocalConfigError('LOCAL_ENV_KEY_FORMAT')
    if any(c in key for c in ('$','`','\\')):raise LocalConfigError('LOCAL_ENV_INTERPOLATION_DISABLED')
    return key


def maintain_backup_exclusion(path):
    if sys.platform!='darwin':return 'NOT_APPLICABLE'
    tool=Path('/usr/bin/tmutil')
    if not tool.is_file():raise LocalConfigError('LOCAL_ENV_BACKUP_EXCLUSION_UNVERIFIED')
    try:
        subprocess.run([str(tool),'addexclusion',str(path)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,check=True,timeout=5)
        check=subprocess.run([str(tool),'isexcluded',str(path)],capture_output=True,text=True,check=True,timeout=5)
        if not check.stdout.startswith('[Excluded]'):raise ValueError()
    except Exception:raise LocalConfigError('LOCAL_ENV_BACKUP_EXCLUSION_UNVERIFIED') from None
    return 'EXCLUDED'


def configure_tls():
    if not os.environ.get('SSL_CERT_FILE'):
        try:
            import certifi
            os.environ['SSL_CERT_FILE']=certifi.where()
        except ImportError:pass
    try:
        ctx=ssl.create_default_context()
        if ctx.verify_mode!=ssl.CERT_REQUIRED or not ctx.check_hostname:raise ValueError()
    except Exception:raise LocalConfigError('LOCAL_TLS_CONFIGURATION') from None
    return ctx


@contextmanager
def local_environment(root=ROOT,require_key=True):
    old={name:os.environ.get(name) for name in ('OPENAI_API_KEY','SSL_CERT_FILE')}
    try:
        # 파일 누락/빈 값이어도 오래된 프로세스 키로 되돌아가지 않는다.
        os.environ.pop('OPENAI_API_KEY',None)
        try:key=load_local_key(root)
        except LocalConfigError as exc:
            if require_key or exc.code not in {'LOCAL_ENV_MISSING','LOCAL_ENV_KEY_MISSING'}:raise
            key=None
        if (Path(root)/'.env.local').is_file():maintain_backup_exclusion(Path(root)/'.env.local')
        if key is not None:os.environ['OPENAI_API_KEY']=key
        configure_tls()
        yield {'key_source':'.env.local','key_loaded':key is not None,'tls_certificate_verification':True,'tls_hostname_verification':True}
    finally:
        for name,value in old.items():
            if value is None:os.environ.pop(name,None)
            else:os.environ[name]=value
