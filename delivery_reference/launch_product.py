"""표준 라이브러리 런처. 외부 신뢰 anchor/검사기를 확인하고 import 전 배포본 검사."""
from pathlib import Path
import argparse,hashlib,json,os,subprocess,sys,time,venv,webbrowser,zipfile,threading,urllib.request,signal,tempfile,shutil
HERE=Path(__file__).resolve().parent
def verify_delivery(directory):
    manifest=directory/'DELIVERY_MANIFEST.json'
    # 배포용 런처에서는 Manifest 부재/링크를 허용하지 않는다. 표준 라이브러리 단계에서 중단.
    try: manifest_info=manifest.lstat()
    except FileNotFoundError: raise ValueError('DELIVERY_MANIFEST_REQUIRED') from None
    if manifest.is_symlink() or not manifest.is_file() or manifest_info.st_nlink!=1 or getattr(manifest_info,'st_file_attributes',0)&0x400:
        raise ValueError('DELIVERY_MANIFEST_REQUIRED')
    entries = json.loads(manifest.read_text(encoding='utf-8'))['files']
    expected_files = {
        'EcoJeju_Agent_Candidate_B_payload.zip', 'verify_release.py', 'launch_product.py',
        'RELEASE_ANCHOR.json', 'Start_EcoJeju.command', 'Start_EcoJeju.cmd', 'START_HERE.md', 'windows_launch.cmd',
    }
    if len(entries) != len(expected_files) or {row['path'] for row in entries} != expected_files:
        raise ValueError('DELIVERY_FILE_SET_MISMATCH')
    if {x.name for x in directory.iterdir()}!={r['path'] for r in entries}|{'DELIVERY_MANIFEST.json'}:raise ValueError('DELIVERY_FILE_SET_MISMATCH')
    for row in entries:
        path=directory/row['path']
        if Path(row['path']).name!=row['path'] or path.is_symlink() or not path.is_file():raise ValueError('DELIVERY_FILE_TYPE')
        info=path.stat()
        if info.st_nlink!=1 or getattr(info,'st_file_attributes',0)&0x400 or info.st_size!=row['bytes'] or hashlib.sha256(path.read_bytes()).hexdigest()!=row['sha256']:raise ValueError('DELIVERY_HASH_MISMATCH')


class StopRequested(KeyboardInterrupt):
    pass

def _stop_owned_tree(process):
    """自分の子ツリーに有限時間の終了要求と強制終了を行う。"""
    failure=None
    if os.name=='nt':
        if process.poll() is None:
            try:
                subprocess.run(['taskkill','/PID',str(process.pid),'/T','/F'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=3)
            except (OSError,subprocess.SubprocessError) as exc:
                failure=exc
        try:
            process.wait(timeout=2)
        except subprocess.TimeoutExpired:
            try:process.kill()
            except ProcessLookupError:pass
            process.wait(timeout=2)
        # JobのCloseHandleは呼び出し元のfinallyで必ず行う。
    else:
        try:
            try:os.killpg(process.pid,signal.SIGTERM)
            except ProcessLookupError:pass
            try:process.wait(timeout=2)
            except subprocess.TimeoutExpired:pass
        finally:
            # 親が先に終了しても同じプロセスグループに残る子孫を終了する。
            try:os.killpg(process.pid,signal.SIGKILL)
            except ProcessLookupError:pass
        process.wait(timeout=2)

def _windows_job():
    """부모 종료 시 자신이 시작한 하위 트리만 종료하는 Windows Job."""
    import ctypes
    from ctypes import wintypes
    class Basic(ctypes.Structure):
        _fields_=[('process_time',ctypes.c_int64),('job_time',ctypes.c_int64),('flags',wintypes.DWORD),('min_ws',ctypes.c_size_t),('max_ws',ctypes.c_size_t),('active',wintypes.DWORD),('affinity',ctypes.c_size_t),('priority',wintypes.DWORD),('scheduling',wintypes.DWORD)]
    class IO(ctypes.Structure):
        _fields_=[(x,ctypes.c_uint64) for x in ('read_ops','write_ops','other_ops','read_bytes','write_bytes','other_bytes')]
    class Limits(ctypes.Structure):
        _fields_=[('basic',Basic),('io',IO),('process_memory',ctypes.c_size_t),('job_memory',ctypes.c_size_t),('peak_process',ctypes.c_size_t),('peak_job',ctypes.c_size_t)]
    k=ctypes.WinDLL('kernel32',use_last_error=True)
    k.CreateJobObjectW.argtypes=[ctypes.c_void_p,wintypes.LPCWSTR];k.CreateJobObjectW.restype=wintypes.HANDLE
    k.SetInformationJobObject.argtypes=[wintypes.HANDLE,ctypes.c_int,ctypes.c_void_p,wintypes.DWORD];k.SetInformationJobObject.restype=wintypes.BOOL
    k.AssignProcessToJobObject.argtypes=[wintypes.HANDLE,wintypes.HANDLE];k.AssignProcessToJobObject.restype=wintypes.BOOL
    k.CloseHandle.argtypes=[wintypes.HANDLE];k.CloseHandle.restype=wintypes.BOOL
    handle=k.CreateJobObjectW(None,None)
    if not handle:raise OSError('WINDOWS_JOB_CREATE_FAILED')
    limits=Limits();limits.basic.flags=0x2000
    if not k.SetInformationJobObject(handle,9,ctypes.byref(limits),ctypes.sizeof(limits)):
        k.CloseHandle(handle);raise OSError('WINDOWS_JOB_LIMIT_FAILED')
    return k,handle

def run_wait(command,env=None):
    job=_windows_job() if os.name=='nt' else None
    process=None
    try:
        process=subprocess.Popen(command,env=env,start_new_session=os.name!='nt',
            creationflags=getattr(subprocess,'CREATE_NEW_PROCESS_GROUP',0) if os.name=='nt' else 0)
        if job and not job[0].AssignProcessToJobObject(job[1],int(process._handle)):
            raise OSError('WINDOWS_JOB_ASSIGN_FAILED')
        while True:
            try:
                code=process.wait(timeout=0.25)
                break
            except subprocess.TimeoutExpired:
                continue
        if code:raise subprocess.CalledProcessError(code,command)
        return code
    except BaseException:
        # 終了処理中だけ追加信号を無視し、完了後は元のハンドラを復元する。
        old_int=signal.signal(signal.SIGINT,signal.SIG_IGN)
        old_term=signal.signal(signal.SIGTERM,signal.SIG_IGN)
        try:
            if process is not None:_stop_owned_tree(process)
        finally:
            try:
                if job:
                    job[0].CloseHandle(job[1]);job=None
            finally:
                signal.signal(signal.SIGTERM,old_term)
                signal.signal(signal.SIGINT,old_int)
        raise
    finally:
        if job:job[0].CloseHandle(job[1])

def termination(signum,frame):raise StopRequested()

def verify_wheelhouse(root):
    manifest=root/'WHEELHOUSE_MANIFEST.json'
    if manifest.is_symlink() or hashlib.sha256(manifest.read_bytes()).hexdigest()!='719f3d7d5ca13250468bab6e50c93ea2fa37b85770af762f9c109b0d99ec8a24':
        raise ValueError('OFFLINE_WHEELHOUSE_INVALID')
    data=json.loads(manifest.read_text(encoding='utf-8'))
    wheels=root/'WINDOWS_WHEELHOUSE'
    if wheels.is_symlink() or not wheels.is_dir():raise ValueError('OFFLINE_WHEELHOUSE_INVALID')
    names=[item['filename'] for item in data['files']]
    if len(names)!=38 or len(set(names))!=len(names) or {p.name for p in wheels.iterdir()}!=set(names):
        raise ValueError('OFFLINE_WHEELHOUSE_INVALID')
    for item in data['files']:
        name=item['filename']
        if Path(name).name!=name or not name.endswith('.whl'):raise ValueError('OFFLINE_WHEELHOUSE_INVALID')
        path=wheels/name; info=path.lstat()
        if path.is_symlink() or not path.is_file() or info.st_nlink!=1 or getattr(info,'st_file_attributes',0)&0x400 or info.st_size!=item['bytes'] or hashlib.sha256(path.read_bytes()).hexdigest()!=item['sha256']:
            raise ValueError('OFFLINE_WHEELHOUSE_INVALID')
    lock=root/'requirements-windows-cp312.lock.txt'
    if lock.is_symlink() or hashlib.sha256(lock.read_bytes()).hexdigest()!=data['lock_sha256']:
        raise ValueError('OFFLINE_WHEELHOUSE_INVALID')
    return wheels,lock

def ensure_install(unpacked, archive, verifier, anchor):
    """기존 결과를 검사하고 실패한 설치는 원본 보존 후 검증된 staging으로 복구한다."""
    package=unpacked/'EcoJeju_Agent_Candidate_B'
    unpacked.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    if unpacked.parent.is_symlink() or getattr(unpacked.parent.lstat(),'st_file_attributes',0)&0x400:
        raise ValueError('INSTALL_DIRECTORY_LINK_BLOCKED')
    check=[sys.executable,'-X','utf8','-I','-S',str(verifier),'check','--package',str(package),'--manifest-sha256',anchor['manifest_sha256']]
    if unpacked.is_symlink() or (unpacked.exists() and (not unpacked.is_dir() or getattr(unpacked.lstat(),'st_file_attributes',0)&0x400)):
        raise ValueError('INSTALL_DIRECTORY_LINK_BLOCKED')
    if unpacked.exists() and package.exists():
        result=subprocess.run(check,stdout=subprocess.PIPE,stderr=subprocess.PIPE,encoding='utf-8',errors='replace',timeout=120)
        if result.returncode==0:return
        try: detail=json.loads(result.stderr.strip()).get('code')
        except (ValueError,AttributeError):detail=None
        # I/O 오류나 링크·경쟁 상태는 복구 가능한 파일 누락으로 오인하지 않는다.
        if detail not in {'CANDIDATE_B_MANIFEST_MISSING','CANDIDATE_B_MANIFEST_HASH_MISMATCH',
                          'CANDIDATE_B_FILE_SET_MISMATCH','CANDIDATE_B_DIRECTORY_SET_MISMATCH',
                          'CANDIDATE_B_FILE_HASH_MISMATCH'}:
            raise ValueError('INSTALL_INSPECTION_BLOCKED')
    elif unpacked.exists() and package.is_symlink():
        raise ValueError('INSTALL_DIRECTORY_LINK_BLOCKED')
    stage=Path(tempfile.mkdtemp(prefix='.ej-stage-',dir=unpacked.parent))
    try:
        with zipfile.ZipFile(archive) as z:
            if z.testzip() is not None:raise ValueError('ZIP_CRC_ERROR')
            if os.name=='nt' and any(len(str(stage/entry.filename))>=248 or len(str(unpacked/entry.filename))>=248 for entry in z.infolist()):
                raise ValueError('INSTALL_PATH_TOO_LONG')
            z.extractall(stage)
        staged=stage/'EcoJeju_Agent_Candidate_B'
        run_wait([sys.executable,'-X','utf8','-I','-S',str(verifier),'check','--package',str(staged),'--manifest-sha256',anchor['manifest_sha256']])
        if unpacked.exists():
            if unpacked.is_symlink() or not unpacked.is_dir() or getattr(unpacked.lstat(),'st_file_attributes',0)&0x400:
                raise ValueError('INSTALL_DIRECTORY_LINK_BLOCKED')
            quarantine=unpacked.parent/('.ej-incomplete-'+os.urandom(8).hex())
            os.replace(unpacked,quarantine)
            print('기존 설치는 삭제하지 않고 별도 보관했습니다:',quarantine)
        os.replace(stage,unpacked)
    finally:
        if stage.exists():shutil.rmtree(stage)
    run_wait(check)

def windows_env_healthy(python, lock, marker, require_marker=True):
    if not python.is_file() or (require_marker and not marker.is_file()):return False
    probe="""import sys,struct,importlib.metadata as md,pip,streamlit,altair,pandas,pyarrow
if sys.version_info[:2]!=(3,12) or struct.calcsize('P')!=8:raise SystemExit(2)
for line in open(sys.argv[1],encoding='utf-8'):
 line=line.strip()
 if line and not line.startswith('#'):
  pin=line.split()[0]; name,version=pin.split('==',1)
  if md.version(name)!=version:raise SystemExit(3)
"""
    try:
        for args in ([str(python),'-X','utf8','-I','-c',probe,str(lock)], [str(python),'-X','utf8','-I','-m','pip','--isolated','check']):
            if subprocess.run(args,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=120).returncode:return False
        return True
    except (OSError,subprocess.SubprocessError):return False

def ensure_windows_env(home, package, clean):
    wheels,lock=verify_wheelhouse(HERE.parent/'Offline_Wheels')
    lock_hash=hashlib.sha256(lock.read_bytes()).hexdigest()
    req_hash=hashlib.sha256((package/'requirements.txt').read_bytes()).hexdigest()
    envs=home/'envs'; pointer=home/'active-env.json'; legacy=home/'venv_candidate_b'
    def py(env):return env/'Scripts/python.exe'
    def marker(env):return env/('.requirements-'+req_hash)
    candidates=[]
    if pointer.is_file() and not pointer.is_symlink() and not getattr(pointer.lstat(),'st_file_attributes',0)&0x400:
        try:
            info=json.loads(pointer.read_text(encoding='utf-8'));name=info.get('name','')
            if len(name)==35 and name.startswith('ej-') and all(c in '0123456789abcdef' for c in name[3:]) and info.get('lock_sha256')==lock_hash:
                candidates.append(envs/name)
        except (OSError,ValueError,AttributeError):pass
    candidates.append(legacy)
    for env in candidates:
        if not env.is_symlink() and not (env.exists() and getattr(env.lstat(),'st_file_attributes',0)&0x400) and windows_env_healthy(py(env),lock,marker(env)):return py(env)
    if envs.is_symlink() or (envs.exists() and getattr(envs.lstat(),'st_file_attributes',0)&0x400):raise ValueError('VENV_DIRECTORY_LINK_BLOCKED')
    envs.mkdir(mode=0o700,parents=True,exist_ok=True)
    # venv 경로를 나중에 이동하면 Windows 스크립트 절대 경로가 깨진다.
    name='ej-'+os.urandom(16).hex(); fresh=envs/name
    fresh.mkdir(mode=0o700)
    venv.EnvBuilder(with_pip=True).create(fresh)
    python=py(fresh)
    run_wait([str(python),'-X','utf8','-I','-m','pip','--isolated','install','--no-index','--find-links',str(wheels),'--only-binary=:all:','--require-hashes','-r',str(lock)],env=clean)
    # 완료 표시는 실제 import·핀 및 pip check 검증 뒤에만 기록한다.
    if not windows_env_healthy(python,lock,marker(fresh),require_marker=False):
        raise ValueError('VENV_VALIDATION_FAILED')
    marker(fresh).write_text('installed\n',encoding='utf-8')
    if pointer.is_symlink() or (pointer.exists() and getattr(pointer.lstat(),'st_file_attributes',0)&0x400):raise ValueError('VENV_POINTER_LINK_BLOCKED')
    tmp=home/('.active-env-'+os.urandom(8).hex()+'.tmp')
    try:
        with tmp.open('x',encoding='utf-8') as f:json.dump({'name':name,'lock_sha256':lock_hash},f)
        os.replace(tmp,pointer)
    finally:
        if tmp.exists():tmp.unlink()
    return python

def main():
    if not sys.flags.isolated or not sys.flags.no_site:raise ValueError('USE_ISOLATED_BOOTSTRAP')
    p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8660);p.add_argument('--no-browser',action='store_true');p.add_argument('--no-live-api',action='store_true');p.add_argument('--configure-key',action='store_true');p.add_argument('--key-directory');a=p.parse_args()
    if not (3,12)<=sys.version_info[:2]<(3,15):raise ValueError('PYTHON_312_TO_314_REQUIRED')
    verify_delivery(HERE)
    home=(Path(os.environ.get('LOCALAPPDATA',str(Path.home()/'AppData/Local')))/'EcoJeju') if os.name=='nt' else Path.home()/'Library/Application Support/EcoJeju/Product'
    home=(home/('EJ' if os.name=='nt' else 'Candidate_B_2_3')).expanduser().resolve()
    home.mkdir(parents=True,exist_ok=True,mode=0o700)
    if a.configure_key:
        target=(Path(a.key_directory).absolute() if a.key_directory else home)/'.env.local'
        if not target.exists():
            fd=os.open(target,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600)
            with os.fdopen(fd,'w') as f:f.write('# 본인 서버에서만 편집. 배포 ZIP에 넣지 마세요.\nOPENAI_API_KEY=\n')
            if os.name=='nt':
                account=subprocess.check_output(['whoami'],text=True).strip()
                subprocess.run(['icacls',str(target),'/inheritance:r','/grant:r',account+':F'],check=True,stdout=subprocess.DEVNULL)
        # 편집기는 실제 키를 AI/브라우저/CLI인자에 입력하지 않고 사용자가 직접 편집한다.
        if os.name=='nt':subprocess.Popen(['notepad.exe',str(target)])
        else:subprocess.run(['open','-e',str(target)],check=True)
        print('서버 전용 설정 파일을 편집한 뒤 저장하세요. 키 값을 이 터미널에 붙이지 마세요.');return 0
    anchor=json.loads((HERE/'RELEASE_ANCHOR.json').read_text(encoding='utf-8'))
    verifier=HERE/'verify_release.py';archive=HERE/'EcoJeju_Agent_Candidate_B_payload.zip'
    if type(anchor.get('zip_bytes')) is not int or anchor['zip_bytes'] != archive.stat().st_size:
        raise ValueError('RELEASE_ANCHOR_PAYLOAD_SIZE_MISMATCH')
    if hashlib.sha256(verifier.read_bytes()).hexdigest()!=anchor['verifier_sha256']:raise ValueError('VERIFIER_HASH_MISMATCH')
    # 이 anchor는 신뢰한 별도 배포 경로로 대조해야 한다. 같은 파일만으로 진위를 인증하지 않는다.
    command=[sys.executable,'-X','utf8','-I','-S',str(verifier),'check-zip','--zip',str(archive),'--zip-sha256',anchor['zip_sha256'],'--manifest-sha256',anchor['manifest_sha256']]
    run_wait(command)
    unpacked=(home/'r'/anchor['zip_sha256'][:16]) if os.name=='nt' else (home/'releases'/anchor['zip_sha256'])
    package=unpacked/'EcoJeju_Agent_Candidate_B'
    ensure_install(unpacked, archive, verifier, anchor)
    clean={k:os.environ[k] for k in ('PATH','HOME','USERPROFILE','LOCALAPPDATA','APPDATA','SYSTEMROOT','WINDIR','LANG','SSL_CERT_FILE','SSL_CERT_DIR') if k in os.environ}
    clean.update(PYTHONUTF8='1',PYTHONIOENCODING='utf-8')
    if os.name=='nt':
        python=ensure_windows_env(home,package,clean)
    else:
        environment=home/'venv_candidate_b';python=environment/'bin/python'
        if not python.exists():venv.EnvBuilder(with_pip=True).create(environment)
        marker=environment/('.requirements-'+hashlib.sha256((package/'requirements.txt').read_bytes()).hexdigest())
        if not marker.exists():
            run_wait([str(python),'-X','utf8','-I','-m','pip','install','--only-binary=:all:','-r',str(package/'requirements.txt')],env=clean)
            run_wait([str(python),'-X','utf8','-I','-m','pip','check'],env=clean);marker.write_text('installed\n',encoding='utf-8')
    if not a.no_browser:
        def open_ready():
            for _ in range(120):
                try:
                    with urllib.request.urlopen('http://127.0.0.1:'+str(a.port)+'/_stcore/health',timeout=1) as response:
                        if response.status==200:break
                except Exception:time.sleep(.5)
            else:return
            webbrowser.open('http://127.0.0.1:'+str(a.port))
        threading.Thread(target=open_ready,daemon=True).start()
    command=[str(python),'-X','utf8','-I','-S',str(verifier),'app','--package',str(package),'--manifest-sha256',anchor['manifest_sha256'],'--multi-source','--port',str(a.port),'--product-home',str(home)]
    if a.no_live_api:command.append('--no-live-api')
    if a.key_directory:command.extend(['--key-directory',str(Path(a.key_directory).absolute())])
    return run_wait(command,env=clean)

if __name__=='__main__':
    signal.signal(signal.SIGTERM,termination)
    try:raise SystemExit(main())
    except StopRequested:raise SystemExit(143)
    except KeyboardInterrupt:raise SystemExit(130)
    except ValueError as exc:
        code = str(exc)
        if code in {'DELIVERY_MANIFEST_REQUIRED', 'DELIVERY_FILE_SET_MISMATCH',
                    'DELIVERY_FILE_TYPE', 'DELIVERY_HASH_MISMATCH', 'RELEASE_ANCHOR_PAYLOAD_SIZE_MISMATCH'}:
            print(code, file=sys.stderr)
        else:
            print('실행을 중단했습니다. 파일 무결성과 START_HERE 안내를 확인하세요.')
        raise SystemExit(2)
    except OSError:
        print('설치 폴더에 접근할 수 없습니다. 열려 있는 파일을 닫고 권한과 여유 공간을 확인한 뒤 다시 실행하세요. 기존 파일은 보관됩니다.',file=sys.stderr)
        raise SystemExit(2)
    except Exception:
        print('실행을 중단했습니다. 파일 무결성·Python 버전·최초 인터넷 설치·START_HERE 안내를 확인하세요.')
        raise SystemExit(2)
