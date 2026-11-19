"""CANDIDATE_B 독립 검사기. 신뢰한 사본을 python -I -S로 실행한다. 프로젝트 import 전 검사."""
import sys
if __name__ == '__main__' and (not sys.flags.isolated or not sys.flags.no_site):
    sys.stderr.write('CANDIDATE_B_ISOLATED_STDLIB_START_REQUIRED: python -I -S\n')
    raise SystemExit(2)

import argparse
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import signal
import stat
import subprocess
import tempfile
from types import MappingProxyType
import unicodedata
import zipfile

MANIFEST = 'PACKAGE_MANIFEST.json'
SCHEMA = 'ecojeju.package/v1'
MAX_MANIFEST_BYTES = 1024 * 1024
MAX_FILE_BYTES = 16 * 1024 * 1024
MAX_TOTAL_BYTES = 64 * 1024 * 1024
MAX_FILES = 512
HEX = re.compile(r'[0-9a-f]{64}\Z')
FORBIDDEN = {'.git', '.venv', 'venv', '__pycache__', '.pytest_cache', 'outputs', 'node_modules'}
RUNTIME_FILES = {'phase3p/product_experience.py','phase3p/design/product_results.py','phase3p/design/product_results.css','phase3p/product_editor.py','phase5_data_expansion/main_integration_candidate/query_contract.py','phase5_data_expansion/main_integration_candidate/candidate.py','run_offline.py', 'offline_policy.py', 'verify_rc2.py', 'phase3p/app.py', 'phase3p/service_router.py','phase3p/provider_runtime.py','phase4p/evaluation.py','phase3p/product_app.py','phase3p/product_session.py','phase3p/product_policy.py'}

class IntegrityError(ValueError):
    def __init__(self, code):
        self.code = code
        super().__init__(code)

def require(condition, code):
    if not condition:
        raise IntegrityError(code)

def isolated_start():
    require(sys.flags.isolated and sys.flags.no_site, 'CANDIDATE_B_ISOLATED_STDLIB_START_REQUIRED')

def digest(data):
    return hashlib.sha256(data).hexdigest()

def safe_name(name):
    require(type(name) is str and 0 < len(name) <= 512, 'CANDIDATE_B_PATH_SCHEMA')
    require(not any(x in name for x in ('\\', ':', '\x00')) and not name.startswith('/'), 'CANDIDATE_B_PATH_SCHEMA')
    parts = name.split('/')
    require(all(x not in ('', '.', '..') for x in parts), 'CANDIDATE_B_PATH_SCHEMA')
    require(not any(x in FORBIDDEN for x in parts), 'CANDIDATE_B_FORBIDDEN_ENTRY')
    leaf = parts[-1]
    require(not (leaf.startswith('.env') and leaf != '.env.example'), 'CANDIDATE_B_FORBIDDEN_ENTRY')
    require(Path(leaf).suffix.lower() not in ('.key', '.pem', '.p12', '.pfx', '.db', '.sqlite', '.sqlite3', '.pyc', '.pth'), 'CANDIDATE_B_FORBIDDEN_ENTRY')
    return name

def unique_names(names):
    seen = {}
    for name in sorted(names):
        key = unicodedata.normalize('NFC', name).casefold()
        require(key not in seen or seen[key] == name, 'CANDIDATE_B_PATH_COLLISION')
        seen[key] = name

def expected_directories(names):
    directories = set()
    for name in names:
        p = Path(name).parent
        while p != Path('.'):
            directories.add(p.as_posix())
            p = p.parent
    require(not (set(names) & directories), 'CANDIDATE_B_FILE_DIRECTORY_COLLISION')
    unique_names(set(names) | directories)
    return directories

def object_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'CANDIDATE_B_DUPLICATE_JSON_KEY')
        result[key] = value
    return result

def decode_manifest(data, expected_hash):
    require(type(expected_hash) is str and HEX.fullmatch(expected_hash), 'CANDIDATE_B_TRUSTED_MANIFEST_HASH_REQUIRED')
    require(len(data) <= MAX_MANIFEST_BYTES and digest(data) == expected_hash, 'CANDIDATE_B_MANIFEST_HASH_MISMATCH')
    try:
        document = json.loads(data.decode('utf-8'), object_pairs_hook=object_pairs,
                              parse_constant=lambda unused: (_ for _ in ()).throw(IntegrityError('CANDIDATE_B_JSON_NONFINITE')))
    except (UnicodeError, json.JSONDecodeError):
        raise IntegrityError('CANDIDATE_B_MANIFEST_SCHEMA') from None
    require(type(document) is dict and set(document) == {'schema', 'candidate', 'hash_algorithm', 'files'}, 'CANDIDATE_B_MANIFEST_SCHEMA')
    require(document['schema'] == SCHEMA and document['candidate'] == 'CANDIDATE_B' and document['hash_algorithm'] == 'sha256', 'CANDIDATE_B_MANIFEST_SCHEMA')
    rows = document['files']
    require(type(rows) is list and 0 < len(rows) <= MAX_FILES, 'CANDIDATE_B_MANIFEST_SCHEMA')
    entries = {}
    for row in rows:
        require(type(row) is dict and set(row) == {'path', 'bytes', 'sha256'}, 'CANDIDATE_B_MANIFEST_SCHEMA')
        name = safe_name(row['path'])
        require(unicodedata.normalize('NFC',name)==name,'CANDIDATE_B_MANIFEST_PATH_NOT_NFC')
        require(name != MANIFEST and name not in entries, 'CANDIDATE_B_DUPLICATE_OR_SELF_ENTRY')
        require(type(row['bytes']) is int and 0 <= row['bytes'] <= MAX_FILE_BYTES, 'CANDIDATE_B_SIZE_SCHEMA')
        require(type(row['sha256']) is str and HEX.fullmatch(row['sha256']), 'CANDIDATE_B_HASH_SCHEMA')
        entries[name] = row
    require(sum(x['bytes'] for x in entries.values()) <= MAX_TOTAL_BYTES, 'CANDIDATE_B_PACKAGE_SIZE_LIMIT')
    expected_directories(set(entries) | {MANIFEST})
    return entries

def fingerprint(s):
    return (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_mode, s.st_nlink)

def reparse(info):
    return bool(getattr(info, 'st_file_attributes', 0) & 0x400)

def windows_read_handle(path, flags):
    # 읽는 동안 다른 프로세스의 쓰기/삭제 공유를 허용하지 않는다. 실제 Windows 검증은 별도다.
    import ctypes, msvcrt
    from ctypes import wintypes
    api=ctypes.WinDLL('kernel32', use_last_error=True)
    create=api.CreateFileW
    create.argtypes=[wintypes.LPCWSTR,wintypes.DWORD,wintypes.DWORD,wintypes.LPVOID,wintypes.DWORD,wintypes.DWORD,wintypes.HANDLE]
    create.restype=wintypes.HANDLE
    handle=create(str(path),0x80000000,1,None,3,0x00200000,None)
    if handle==ctypes.c_void_p(-1).value:
        raise IntegrityError('WINDOWS_FILE_READ_LOCK_UNAVAILABLE')
    try:
        return msvcrt.open_osfhandle(handle,flags)
    except BaseException:
        api.CloseHandle.argtypes=[wintypes.HANDLE];api.CloseHandle(handle)
        raise

# CPython 경로/핸들 ctime 차이는 동일 Win32 API의 시각과 File ID로 재검증한다.
def windows_native_snapshot(fd):
    import ctypes, msvcrt
    from ctypes import wintypes
    class Basic(ctypes.Structure):
        _fields_=[('creation',ctypes.c_longlong),('access',ctypes.c_longlong),
                  ('write',ctypes.c_longlong),('change',ctypes.c_longlong),('attributes',wintypes.DWORD)]
    class Standard(ctypes.Structure):
        _fields_=[('allocation',ctypes.c_longlong),('size',ctypes.c_longlong),
                  ('links',wintypes.DWORD),('delete_pending',ctypes.c_ubyte),('directory',ctypes.c_ubyte)]
    class FileId(ctypes.Structure):
        _fields_=[('volume',ctypes.c_ulonglong),('identity',ctypes.c_ubyte*16)]
    api=ctypes.WinDLL('kernel32',use_last_error=True)
    get=api.GetFileInformationByHandleEx
    get.argtypes=[wintypes.HANDLE,ctypes.c_int,wintypes.LPVOID,wintypes.DWORD];get.restype=wintypes.BOOL
    handle=msvcrt.get_osfhandle(fd);basic=Basic();standard=Standard();identity=FileId()
    for kind,record in [(0,basic),(1,standard),(18,identity)]:
        require(bool(get(handle,kind,ctypes.byref(record),ctypes.sizeof(record))),
                'WINDOWS_NATIVE_METADATA_UNAVAILABLE')
    require(not basic.attributes&0x400 and standard.links==1 and not standard.directory
            and not standard.delete_pending and any(identity.identity),'CANDIDATE_B_NONREGULAR_OR_LINKED_FILE')
    return (int(identity.volume),int.from_bytes(bytes(identity.identity),'little'),int(standard.size),
            int(standard.links),int(basic.creation),int(basic.write),int(basic.change),int(basic.attributes))

def windows_stat_binding(path_info,fd_info,native):
    # st_ctime alias를 서로 다른 API 사이에서 비교하지 않되 각 원점의 전/후 검사는 유지.
    # 별도로 Win32 ChangeTime을 양쪽 잠금 핸들 및 읽기 전/후에 정확히 비교한다.
    fields=('st_dev','st_ino','st_size','st_mtime_ns','st_birthtime_ns','st_mode','st_nlink')
    for record in (path_info,fd_info):
        require(all(hasattr(record,f) for f in fields),'WINDOWS_NATIVE_METADATA_UNAVAILABLE')
    require(tuple(getattr(path_info,f) for f in fields)==tuple(getattr(fd_info,f) for f in fields),
            'CANDIDATE_B_FILE_CHANGED_DURING_CHECK')
    epoch=11644473600000000000
    actual=(fd_info.st_dev,fd_info.st_ino,fd_info.st_size,fd_info.st_nlink,
            fd_info.st_birthtime_ns,fd_info.st_mtime_ns)
    expected=(*native[:4],native[4]*100-epoch,native[5]*100-epoch)
    require(actual==expected,'CANDIDATE_B_FILE_CHANGED_DURING_CHECK')

def windows_path_snapshot(path,flags):
    path_fd=windows_read_handle(path,flags)
    try:return windows_native_snapshot(path_fd)
    finally:os.close(path_fd)


def read_regular(path, limit):
    before = path.lstat()
    require(not reparse(before) and stat.S_ISREG(before.st_mode) and before.st_nlink == 1, 'CANDIDATE_B_NONREGULAR_OR_LINKED_FILE')
    require(before.st_size <= limit, 'CANDIDATE_B_FILE_SIZE_LIMIT')
    flags = os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_BINARY', 0)
    fd = windows_read_handle(path, flags) if os.name == 'nt' else os.open(path, flags)
    try:
        opened = os.fstat(fd)
        native = None
        if os.name == 'nt':
            native = windows_native_snapshot(fd)
            windows_stat_binding(before, opened, native)
            require(native == windows_path_snapshot(path, flags), 'CANDIDATE_B_FILE_CHANGED_DURING_CHECK')
            require(fingerprint(before) == fingerprint(path.lstat()), 'CANDIDATE_B_FILE_CHANGED_DURING_CHECK')
        else:
            require(fingerprint(before) == fingerprint(opened), 'CANDIDATE_B_FILE_CHANGED_DURING_CHECK')
        chunks = []
        count = 0
        while True:
            block = os.read(fd, min(1024 * 1024, limit + 1 - count))
            if not block:
                break
            chunks.append(block)
            count += len(block)
            require(count <= limit, 'CANDIDATE_B_FILE_SIZE_LIMIT')
        data = b''.join(chunks)
        after_fd = os.fstat(fd)
        after_path = path.lstat()
        if os.name == 'nt':
            require(fingerprint(before) == fingerprint(after_path) and fingerprint(opened) == fingerprint(after_fd),
                    'CANDIDATE_B_FILE_CHANGED_DURING_CHECK')
            require(native == windows_native_snapshot(fd) == windows_path_snapshot(path, flags),
                    'CANDIDATE_B_FILE_CHANGED_DURING_CHECK')
            windows_stat_binding(after_path, after_fd, native)
        else:
            require(fingerprint(opened) == fingerprint(after_fd) == fingerprint(after_path),
                    'CANDIDATE_B_FILE_CHANGED_DURING_CHECK')
        require(len(data) == opened.st_size, 'CANDIDATE_B_FILE_CHANGED_DURING_CHECK')
        return data
    finally:
        os.close(fd)

@dataclass(frozen=True)
class VerifiedPackage:
    manifest_sha256: str
    files: object
    file_count: int


def verify_tree(root, expected_manifest_hash):
    isolated_start()
    supplied = Path(root)
    require(not supplied.is_symlink() and supplied.is_dir() and not reparse(supplied.lstat()), 'CANDIDATE_B_PACKAGE_ROOT_INVALID')
    root = supplied.resolve()
    try:
        raw_manifest = read_regular(root / MANIFEST, MAX_MANIFEST_BYTES)
    except FileNotFoundError:
        raise IntegrityError('CANDIDATE_B_MANIFEST_MISSING') from None
    entries = decode_manifest(raw_manifest, expected_manifest_hash)
    files = set()
    directories = set()
    physical = {}
    todo = [(root, '')]
    while todo:
        directory, prefix = todo.pop()
        with os.scandir(directory) as iterator:
            items = sorted(iterator, key=lambda x: x.name)
        for item in items:
            name = (prefix + '/' if prefix else '') + item.name
            safe_name(name)
            name = unicodedata.normalize('NFC',name)
            # OS의 정규화 표현 차이만 허용한다. 두 물리 엔트리가 같은 정체성이면 거절한다.
            require(name not in physical,'CANDIDATE_B_PATH_COLLISION')
            physical[name] = Path(item.path)
            info = item.stat(follow_symlinks=False)
            require(not reparse(info) and not stat.S_ISLNK(info.st_mode), 'CANDIDATE_B_SYMLINK_REJECTED')
            if stat.S_ISDIR(info.st_mode):
                directories.add(name)
                todo.append((Path(item.path), name))
            elif stat.S_ISREG(info.st_mode):
                files.add(name)
            else:
                raise IntegrityError('CANDIDATE_B_NONREGULAR_OR_LINKED_FILE')
            require(len(files) <= MAX_FILES + 1 and len(directories) <= MAX_FILES * 8, 'CANDIDATE_B_ENTRY_COUNT_LIMIT')
    expected = set(entries) | {MANIFEST}
    unique_names(files | directories)
    require(files == expected, 'CANDIDATE_B_FILE_SET_MISMATCH')
    require(directories == expected_directories(expected), 'CANDIDATE_B_DIRECTORY_SET_MISMATCH')
    # 추가 파일은 내용에 접근하지 않고 위 목록 대조에서 거절한다.
    verified = {MANIFEST: raw_manifest}
    for name in sorted(entries):
        data = read_regular(physical[name], MAX_FILE_BYTES)
        row = entries[name]
        require(len(data) == row['bytes'] and digest(data) == row['sha256'], 'CANDIDATE_B_FILE_HASH_MISMATCH')
        verified[name] = data
    require(read_regular(root / MANIFEST, MAX_MANIFEST_BYTES) == raw_manifest, 'CANDIDATE_B_MANIFEST_CHANGED_DURING_CHECK')
    return VerifiedPackage(expected_manifest_hash, MappingProxyType(verified), len(verified))


def verify_zip(path, expected_zip_hash, expected_manifest_hash):
    isolated_start()
    require(type(expected_zip_hash) is str and HEX.fullmatch(expected_zip_hash), 'CANDIDATE_B_TRUSTED_ZIP_HASH_REQUIRED')
    data = read_regular(Path(path), MAX_TOTAL_BYTES)
    require(digest(data) == expected_zip_hash, 'CANDIDATE_B_ZIP_HASH_MISMATCH')
    import io
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        require(not archive.comment, 'CANDIDATE_B_ZIP_METADATA_REJECTED')
        infos = archive.infolist()
        require(0 < len(infos) <= MAX_FILES + 1, 'CANDIDATE_B_ENTRY_COUNT_LIMIT')
        names = {}
        total = 0
        for item in infos:
            prefix = 'EcoJeju_Agent_Candidate_B/'
            require(item.filename.startswith(prefix), 'CANDIDATE_B_ZIP_ROOT_INVALID')
            name = safe_name(item.filename[len(prefix):])
            require(name not in names and not item.is_dir(), 'CANDIDATE_B_ZIP_DUPLICATE_OR_DIRECTORY')
            require(stat.S_ISREG(item.external_attr >> 16), 'CANDIDATE_B_ZIP_FILE_TYPE')
            require(not item.extra and not item.comment and not item.flag_bits & 1, 'CANDIDATE_B_ZIP_METADATA_REJECTED')
            require(item.file_size <= MAX_FILE_BYTES, 'CANDIDATE_B_FILE_SIZE_LIMIT')
            total += item.file_size
            require(total <= MAX_TOTAL_BYTES, 'CANDIDATE_B_PACKAGE_SIZE_LIMIT')
            names[name] = item
        require(MANIFEST in names, 'CANDIDATE_B_MANIFEST_MISSING')
        body = archive.read(names[MANIFEST])
        entries = decode_manifest(body, expected_manifest_hash)
        require(set(names) == set(entries) | {MANIFEST}, 'CANDIDATE_B_FILE_SET_MISMATCH')
        for name, row in entries.items():
            blob = archive.read(names[name])
            require(len(blob) == row['bytes'] and digest(blob) == row['sha256'], 'CANDIDATE_B_FILE_HASH_MISMATCH')
        require(archive.testzip() is None, 'CANDIDATE_B_ZIP_CRC_FAILED')
    return {'status': 'VALID', 'files': len(names), 'manifest_sha256': expected_manifest_hash, 'zip_sha256': expected_zip_hash}


def stage_verified(verified, destination):
    target = Path(destination)
    require(not target.exists(), 'CANDIDATE_B_STAGE_ALREADY_EXISTS')
    target.mkdir(mode=0o700)
    for name, data in verified.files.items():
        p = target / name
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open('xb') as f:
            f.write(data)
        p.chmod(0o444)
    check = verify_tree(target, verified.manifest_sha256)
    require(check.files == verified.files, 'CANDIDATE_B_STAGE_VERIFICATION_FAILED')
    for directory in sorted((p for p in target.rglob('*') if p.is_dir()), key=lambda p: len(p.parts), reverse=True):
        directory.chmod(0o555)
    target.chmod(0o555)
    return target


def child_environment(home, multi_source, provider, args):
    # 전체 환경 복사/실제 비밀값 조회 없이 허용한 비밀 아닌 항목만 읽는다.
    result = {key: os.environ[key] for key in ('PATH', 'LANG', 'LC_ALL', 'LC_CTYPE', 'SYSTEMROOT', 'WINDIR', 'TZ','SSL_CERT_FILE','SSL_CERT_DIR') if key in os.environ}
    result.update(HOME=str(home), TMPDIR=str(home), XDG_CONFIG_HOME=str(home / '.config'),
                  XDG_CACHE_HOME=str(home / '.cache'), PYTHONDONTWRITEBYTECODE='1', PYTHONNOUSERSITE='1',
                  ECOJEJU_MULTI_SOURCE_ENABLED='true' if multi_source else 'false')
    if os.name=='nt':
        result.update(USERPROFILE=str(home),TEMP=str(home),TMP=str(home),APPDATA=str(home/'.config'),LOCALAPPDATA=str(home/'.cache'))
    result['ECOJEJU_AGENT_PROVIDER']=provider
    result['ECOJEJU_PRODUCT_HOME']=str(Path(args.product_home).absolute()) if args.product_home else str((Path(os.environ.get('LOCALAPPDATA',str(Path.home()/'AppData/Local')))/'EcoJeju') if os.name=='nt' else Path.home()/'Library/Application Support/EcoJeju/Product')
    result['ECOJEJU_PRODUCT_TEST_ONLY']='true' if args.no_live_api else 'false'
    if args.key_directory:result['ECOJEJU_KEY_DIRECTORY']=str(Path(args.key_directory).absolute())
    if provider=='LIVE' and args.approve_api_use:
        # 키 접근 전에 승인 metadata를 검사한다. 자동 등록이나 운영원장 접근은 없다.
        import sqlite3
        from datetime import datetime,timezone
        ledger=Path(args.evaluation_ledger or '').absolute()
        require(ledger.is_file() and not ledger.is_symlink() and ledger.name!='approvals.sqlite3','EVALUATION_APPROVAL_REQUIRED')
        with sqlite3.connect(ledger.as_uri()+'?mode=ro',uri=True) as c:
            row=c.execute('SELECT scope,state FROM grants WHERE id=?',(args.approval_id,)).fetchone()
        require(row is not None and row[1]=='GRANTED','EVALUATION_APPROVAL_REQUIRED')
        scope=json.loads(row[0])
        require(set(scope)=={'model','question_sha256','multi_source','max_calls','max_output_tokens','max_input_bytes','max_total_tokens','budget_usd','expires_at'},'EVALUATION_SCOPE_MISMATCH')
        from decimal import Decimal
        require(type(scope['question_sha256']) is str and re.fullmatch('[0-9a-f]{64}',scope['question_sha256']) and type(scope['multi_source']) is bool,'EVALUATION_SCOPE_MISMATCH')
        for field,cap in {'max_calls':16,'max_output_tokens':600,'max_input_bytes':20000,'max_total_tokens':200000}.items():
            require(type(scope[field]) is int and 0<scope[field]<=cap,'EVALUATION_SCOPE_MISMATCH')
        budget=Decimal(scope['budget_usd'])
        require(budget.is_finite() and Decimal('0')<budget<=Decimal('0.20'),'EVALUATION_SCOPE_MISMATCH')
        require(scope['model']=='gpt-5.6-luna' and scope['multi_source'] is multi_source and datetime.fromisoformat(scope['expires_at'])>datetime.now(timezone.utc),'EVALUATION_SCOPE_MISMATCH')
        key=os.environ.get('OPENAI_API_KEY')
        require(bool(key),'MISSING_API_KEY')
        result.update(OPENAI_API_KEY=key,ECOJEJU_EVALUATION_LEDGER=str(ledger),ECOJEJU_EVALUATION_APPROVAL_ID=args.approval_id)
    return result

CHILD_PROGRAM = r'''
import sys,json,os
from pathlib import Path
config=json.loads(sys.stdin.readline())
root=Path(config['root']);sys.dont_write_bytecode=True
sys.path[:0]=[str(root),str(root/'phase1p'),str(root/'phase2p'),str(root/'phase5_data_expansion/main_integration_candidate')]
from offline_policy import install
install(allow_live=config['allow_live'],interactive=config.get('interactive',False))
if config['command']=='verify':
 from verify_rc2 import main
 raise SystemExit(main(Path(config['output'])))
if config['command']=='analyse':
 from phase3p import service_router
 result=service_router.run_analysis(config['question']);dest=Path(config['output'])
 for name,(_,body) in service_router.exports(result).items():(dest/name).write_bytes(body)
 print(json.dumps({'status':result['status'],'metric_id':result.get('metric_id'),'denominator':result['denominator_records'],'downloads':5,'external_transport_configured':os.environ.get('ECOJEJU_AGENT_PROVIDER')=='LIVE'},ensure_ascii=False))
 raise SystemExit(0)
os.chdir(root/'phase3p')
from streamlit.web.cli import main
sys.argv=['streamlit','run','product_app.py','--server.address','127.0.0.1','--server.port',str(config['port']),'--server.headless','true','--server.fileWatcherType','none','--browser.gatherUsageStats','false']
raise SystemExit(main())
'''


def prepare_output(root, supplied, command):
    if command == 'app':
        return None
    dest = Path(supplied).absolute() if supplied else root.parent / 'EcoJeju_CANDIDATE_B_outputs' / command / os.urandom(8).hex()
    require(not dest.is_symlink(), 'CANDIDATE_B_OUTPUT_SYMLINK')
    resolved = dest.resolve()
    require(not resolved.is_relative_to(root) and not root.is_relative_to(resolved), 'CANDIDATE_B_OUTPUT_OVERLAPS_PACKAGE')
    require(not dest.exists() or dest.is_dir() and not any(dest.iterdir()), 'CANDIDATE_B_OUTPUT_NOT_EMPTY')
    dest.mkdir(parents=True, exist_ok=True, mode=0o700)
    return dest.resolve()


def execute_verified(root, verified, args):
    require(RUNTIME_FILES <= set(verified.files), 'CANDIDATE_B_RUNTIME_FILES_REQUIRED')
    require(1024 <= args.port <= 65535, 'CANDIDATE_B_PORT_INVALID')
    if args.product_home:
        home_path=Path(args.product_home).absolute()
        require(not home_path.is_relative_to(root) and not home_path.is_symlink(),'CANDIDATE_B_PRODUCT_HOME_OVERLAPS_PACKAGE')
    output = prepare_output(root, args.output, args.command)
    with tempfile.TemporaryDirectory(prefix='ecojeju-rc6-') as work:
        work = Path(work)
        stage = stage_verified(verified, work / 'package')
        home = work / 'runtime'
        home.mkdir(mode=0o700)
        config = {'root': str(stage), 'command': args.command, 'question': args.question,
                  'output': str(output) if output else None, 'port': args.port,'allow_live':args.provider=='LIVE' and args.approve_api_use,'interactive':args.command=='app'}
        print(json.dumps({'status': 'VERIFIED_BEFORE_PROJECT_IMPORT', 'files': verified.file_count,
                          'manifest_sha256': verified.manifest_sha256, 'staged_bytes_reverified': True}), flush=True)
        try:
            process = subprocess.Popen([sys.executable, '-X', 'utf8', '-I', '-B'] + (['-O'] if sys.flags.optimize else []) + ['-c', CHILD_PROGRAM],
                                       stdin=subprocess.PIPE, text=True, encoding='utf-8', cwd=stage,
                                       env=child_environment(home, args.multi_source, args.provider, args))
            previous_term = signal.getsignal(signal.SIGTERM)
            def terminate_request(signum, frame):
                raise KeyboardInterrupt
            signal.signal(signal.SIGTERM, terminate_request)
            try:
                process.communicate(json.dumps(config) + '\n')
                return process.returncode
            except KeyboardInterrupt:
                process.terminate()
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()
                return 130
            finally:
                signal.signal(signal.SIGTERM, previous_term)
        finally:
            # 오직 자신이 만든 임시 실행 사본의 권한을 복원해 정리한다.
            stage.chmod(0o700)
            for p in stage.rglob('*'):
                p.chmod(0o700 if p.is_dir() else 0o600)

class SafeParser(argparse.ArgumentParser):
    def error(self, message):
        raise IntegrityError('CANDIDATE_B_ARGUMENTS_INVALID')


def main(argv=None):
    try:
        isolated_start()
        parser = SafeParser(description='CANDIDATE_B trusted external verifier; no project import before validation')
        parser.add_argument('command', choices=['check', 'check-zip', 'verify', 'analyse', 'app'])
        parser.add_argument('--provider',choices=['OFFLINE','MOCK_LIVE','LIVE'],default='OFFLINE')
        parser.add_argument('--approve-api-use',action='store_true')
        parser.add_argument('--evaluation-ledger')
        parser.add_argument('--approval-id')
        parser.add_argument('--package')
        parser.add_argument('--manifest-sha256', required=True)
        parser.add_argument('--zip')
        parser.add_argument('--zip-sha256')
        parser.add_argument('--multi-source', action='store_true')
        parser.add_argument('--question', default='')
        parser.add_argument('--output')
        parser.add_argument('--port', type=int, default=8616)
        parser.add_argument('--product-home')
        parser.add_argument('--key-directory')
        parser.add_argument('--no-live-api',action='store_true')
        args = parser.parse_args(argv)
        args.multi_source = args.multi_source or os.environ.get('ECOJEJU_MULTI_SOURCE_ENABLED', 'false').lower() == 'true'
        if args.command == 'check-zip':
            require(args.zip is not None and args.zip_sha256 is not None, 'CANDIDATE_B_ZIP_ARGUMENTS_REQUIRED')
            print(json.dumps(verify_zip(args.zip, args.zip_sha256, args.manifest_sha256)))
            return 0
        require(args.package is not None, 'CANDIDATE_B_PACKAGE_ARGUMENT_REQUIRED')
        verified = verify_tree(args.package, args.manifest_sha256)
        if args.command == 'check':
            print(json.dumps({'status': 'VALID', 'files': verified.file_count, 'manifest_sha256': verified.manifest_sha256, 'project_modules_imported': False}))
            return 0
        return execute_verified(Path(args.package).resolve(), verified, args)
    except IntegrityError as error:
        print(json.dumps({'status': 'BLOCKED', 'code': error.code}), file=sys.stderr)
        return 2
    except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile, RuntimeError, sqlite3.Error):
        print(json.dumps({'status': 'BLOCKED', 'code': 'CANDIDATE_B_UNREADABLE_OR_INVALID_RELEASE'}), file=sys.stderr)
        return 2

if __name__ == '__main__':
    raise SystemExit(main())
