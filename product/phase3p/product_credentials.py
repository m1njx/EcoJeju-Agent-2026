"""서버 전용 인증. 브라우저 입력/프로세스의 과거 키로 대체하지 않는다."""
from contextlib import contextmanager
from pathlib import Path
import json,os,re,ssl,stat,subprocess
from phase4p.local_environment.config import LocalConfigError,configure_tls,local_environment as posix_environment

def config_home():
    explicit=os.environ.get('ECOJEJU_PRODUCT_HOME')
    if explicit:return Path(explicit).expanduser().resolve()
    if os.name=='nt':return (Path(os.environ.get('LOCALAPPDATA',str(Path.home()/'AppData/Local')))/'EcoJeju').resolve()
    return (Path.home()/'Library/Application Support/EcoJeju/Product').resolve()

def windows_key(root):
    """Windows ACL은 chmod로 대체하지 않는다. ACL 확인 불가 시 실패한다."""
    path=root/'.env.local'
    if path.is_symlink() or not path.is_file():raise LocalConfigError('LOCAL_ENV_UNSAFE_FILE')
    if getattr(path.stat(),'st_file_attributes',0)&0x400:raise LocalConfigError('LOCAL_ENV_UNSAFE_FILE')
    literal="'"+str(path).replace("'","''")+"'"
    program="$p="+literal+";$me=[System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value;$a=Get-Acl -LiteralPath $p; $rules=@($a.GetAccessRules($true,$true,[System.Security.Principal.SecurityIdentifier]) | ForEach-Object { @{sid=$_.IdentityReference.Value;type=$_.AccessControlType.ToString()} }); @{me=$me;owner=$a.GetOwner([System.Security.Principal.SecurityIdentifier]).Value;rules=$rules;protected=$a.AreAccessRulesProtected}|ConvertTo-Json -Compress -Depth 4"
    try:
        reply=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',program],capture_output=True,text=True,check=True,timeout=10)
        acl=json.loads(reply.stdout);allowed={acl['me'],'S-1-5-18','S-1-5-32-544'}
        if acl.get('protected') is not True or not acl['rules'] or acl['owner'] not in allowed or any(r['type']=='Allow' and r['sid'] not in allowed for r in acl['rules']):raise ValueError()
        from phase4p.local_environment.config import load_local_key
        # 동일 parser를 사용하되 Windows에 없는 POSIX 소유자 검사를 흉내내지 않는다.
        if path.stat().st_nlink!=1 or path.stat().st_size>16384:raise ValueError()
        fd=os.open(path,os.O_RDONLY|getattr(os,'O_BINARY',0))
        try:raw=os.read(fd,16385).decode('utf-8-sig')
        finally:os.close(fd)
        if len(raw.encode())>16384:raise ValueError()
        found=[]
        for line in raw.splitlines():
            line=line.strip()
            if not line or line.startswith('#'):continue
            if line.startswith('export '):line=line[7:].lstrip()
            if '=' not in line:raise ValueError()
            name,value=line.split('=',1)
            if name.strip()!='OPENAI_API_KEY':continue
            value=value.strip()
            if value.startswith(('"',"'")):
                quote=value[0];end=value.find(quote,1)
                if end<0 or value[end+1:].strip() and not value[end+1:].lstrip().startswith('#'):raise ValueError()
                value=value[1:end]
            else:value=re.split(r'\s+#',value,maxsplit=1)[0].strip()
            found.append(value)
        if len(found)!=1 or not found[0] or len(found[0])>1024 or any(ord(c)<33 or ord(c)>126 for c in found[0]) or any(c in found[0] for c in '$`\\'):raise ValueError()
        return found[0]
    except Exception:raise LocalConfigError('LOCAL_ENV_WINDOWS_ACL_OR_FORMAT') from None

@contextmanager
def local_environment():
    # 개발 루트 런처는 기존 서버 키 디렉터리를 명시할 수 있다. 키를 복사하지 않는다.
    root=Path(os.environ['ECOJEJU_KEY_DIRECTORY']).absolute() if os.environ.get('ECOJEJU_KEY_DIRECTORY') else config_home()
    if os.environ.get('ECOJEJU_PRODUCT_TEST_ONLY')=='true':raise LocalConfigError('PRODUCT_LIVE_DISABLED_FOR_TESTING')
    from contextlib import nullcontext
    try:
        from offline_policy import live_context
    except ImportError:live_context=nullcontext
    if os.name!='nt':
        with live_context(),posix_environment(root) as info:yield info
        return
    previous={k:os.environ.get(k) for k in ('OPENAI_API_KEY','SSL_CERT_FILE')}
    try:
        with live_context():
            os.environ.pop('OPENAI_API_KEY',None)
            os.environ['OPENAI_API_KEY']=windows_key(root);configure_tls()
            yield {'key_source':'server .env.local','tls_certificate_verification':True}
    finally:
        for k,v in previous.items():
            if v is None:os.environ.pop(k,None)
            else:os.environ[k]=v
