# Windows W-1 원인 분석

## 증거 구분

**사용자 전달 Windows 사실**: Windows11 x64 / Astral CPython3.12.16 x64. 원본 ZIP 무결성과 payload114개 확인. 추출본 검증기 코드2, CANDIDATE_B_FILE_CHANGED_DURING_CHECK. lstat/fstat 생성 시각 차이가15개 파일에서 관찰됐다는 요약. 원본 Windows JSON·개별15개 경로·각 stat 필드·추출 파일 SHA는 아직 미제공입니다. 제품 실행은 미수행입니다.

**직접 확인한 코드**: 실제 Candidate B 제출 ZIP에서 추출한 verify_release.py SHA는 dbc1c0c573b5ec8e121a318e553a544de570f33e07a92c51f855f33450604513. read_regular()는 다음을 시행합니다.

1. path.lstat: regular/non-reparse/nlink1/크기 제한.
2. Windows CreateFileW(GENERIC_READ, FILE_SHARE_READ, OPEN_EXISTING, OPEN_REPARSE_POINT)로 열고 O_BINARY fd로 변환. 쓰기/삭제 공유를 허용하지 않습니다.
3. fingerprint(lstat)==fingerprint(fstat). 항목은 dev/ino/size/mtime_ns/ctime_ns/mode/nlink입니다. st_birthtime_ns는 기존 fingerprint에 없습니다.
4. 실제 bytes를 제한 내에서 읽고 fstat 전후 및 마지막 lstat fingerprint를 정확히 비교합니다. 이 비교와 읽은 길이 불일치가 같은 오류코드를 냅니다.
5. 호출자에서 Manifest의 실제 SHA-256·크기를 비교합니다. metadata 단계가 먼저 실패하면 그 파일의 해시 비교까지 도달하지 않을 수 있습니다.

따라서 이 오류는 'SHA가 틀렸다'는 뜻과 같지 않지만, 요약만으로 실제 변조가 없었다고 확정할 수도 없습니다.

## 공식 CPython 3.12.16 소스에서 확인한 의미 차이

- [Python 3.12 os 문서](https://docs.python.org/3.12/library/os.html): Windows st_ctime 사용을 deprecated로 설명하며 생성 시각은 st_birthtime_ns로 구분합니다.
- [posixmodule.c win32_xstat](https://github.com/python/cpython/blob/v3.12.16/Modules/posixmodule.c#L2015-L2017): 경로 stat/lstat 결과의 ctime을 birthtime으로 복사합니다.
- [fileutils.c](https://github.com/python/cpython/blob/v3.12.16/Python/fileutils.c#L1026-L1068): FILE_BASIC_INFO의 CreationTime→birthtime, ChangeTime→ctime, LastWriteTime→mtime을 채웁니다.
- [_Py_fstat_noraise](https://github.com/python/cpython/blob/v3.12.16/Python/fileutils.c#L1147-L1195) 및 [os_fstat_impl](https://github.com/python/cpython/blob/v3.12.16/Modules/posixmodule.c#L10398-L10417): 핸들 결과는 위 구조를 반환하며 해당 경로 함수의 birthtime 복사와 다릅니다.
- [CPython #157671](https://github.com/python/cpython/issues/157671)는 같은 종류의 cross-API ctime 불일치를 Windows3.14.7에서 보고합니다. 이 이슈가 Galaxy Book3.12.16의 직접 재현 증거는 아닙니다.

공식 v3.12.16 C파일을 TLS 검증 후 저장했고 URL·조회시각·SHA는 evidence/official/SOURCE_MANIFEST.json에 있습니다. **유력 가설**은 경로 ctime(생성 시각)과 핸들 ctime(메타데이터 변경 시각)을 같은 의미로 비교한 거짓 양성입니다. Astral 실제 빌드와15개 파일의 원시 필드까지 확인하기 전 확정하지 않습니다. 다른 필드 불일치·실제 교체·손상·reparse·보안 프로그램 관여도 배제하지 않습니다.

## 다음 증거

COLLECT_WINDOWS_METADATA.py는 앱 없이114개 예상 파일의 lstat/fstat 전후, birthtime/ctime/mtime, dev/ino/mode/nlink/크기/reparse, SHA 및 가능한 Win32 Native Creation/Write/Change/FileID를 읽기 전용으로 수집합니다. 고정 Manifest 외부 SHA가 맞아야 수집합니다. 네이티브 메타데이터가 실패해도 가능한 stat/SHA와 오류를 보존합니다. 진단 종료0은 제품 검증 PASS가 아닙니다. Windows 재수행 전 원인 판정은 LIKELY_CROSS_API_CTIME_SEMANTICS / REQUIRES_WINDOWS_EVIDENCE입니다.

## Altair 차단

[공식 PyPI Altair6.0.0](https://pypi.org/project/altair/6.0.0/)과 실제 다운로드의 py3-none-any wheel 및 공식 SHA 일치를 확인했습니다. Windows3.12 대상 태그·Requires-Python 검사도 통과했습니다. 따라서 버전이 공식 PyPI에 없다는 설명은 맞지 않습니다. Windows의 실제 index/미러/프록시/TLS/네트워크/사용 interpreter/pip 로그가 없어 어느 원인인지 확정하지 않습니다. 버전 변경 대신 공식 wheel38개와 해시 lock을 준비했습니다. Mac urllib 기본 CA 조회 실패는 스크립트 한정 certifi 신뢰 CA로 TLS검증을 유지해 처리했으며 Windows 실패 원인으로 전용하지 않았습니다.
