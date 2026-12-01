# Windows 재검증 지원 자료 준비 완료

Windows wheelhouse와 해시 설치 명세, 읽기 전용 진단 도구, 별도 검토용 호환 수정안을 준비했습니다. **Windows 실행 차단이 실제로 해결됐다는 판정은 아직 하지 않습니다.** Candidate B.1 제출 후보는 만들지 않았으며 기존 Candidate B·Baseline A·서버·개발환경을 변경하지 않았습니다.

## 1. 실제 산출물

- `Candidate_B_Windows_Wheelhouse.zip`: 78,216,693bytes / SHA-256 `c35df1f7316ffa1eb1f4e05c24779509d0bcd7798c4dc5351bac573019e6107c`. 지원 ZIP은 제출 ZIP과 별개입니다. wheel38개와 설치·해시·진단/검토 전용 자료를 포함하며 EcoJeju 앱 payload나 데이터·키·원장을 포함하지 않습니다.
- `WINDOWS_WHEELHOUSE/`: 원본 Candidate B ZIP에서 직접 추출한 requirements의36개 고정 버전 그대로 + Windows 조건부 전이2개(colorama0.4.6 / watchdog6.0.0). 기존 핀을 내리거나 바꾸지 않았습니다.
- `requirements-windows-cp312.lock.txt`, `WHEELHOUSE_MANIFEST.json`, `WHEELHOUSE_SHA256SUMS.txt`: 각 wheel 이름/버전/플랫폼/Requires-Python/크기/SHA와 설치 해시. 공식 PyPI 파일 SHA38/38 일치, 유효 CRC, Windows CPython3.12.16 x64 태그·Python조건·활성 전이46개 누락0.
- `WINDOWS_INSTALL_OFFLINE.md`, `WINDOWS_RETEST_HANDOFF.md`: 별도 신뢰 ZIP SHA 대조→38개 exact-set/SHA 검증→새 Windows venv 해시 설치→pip check→W-1 진단 순서. 원본 런처 우회나 마커 복제를 금지합니다.

Mac의 pip download 타깃 옵션만으로는 호스트 조건 때문에 Windows 전이2개가 누락될 수 있음을 실제 METADATA 평가로 확인하고 보완했습니다. 신규2개는 기존 핀 변경이 아닌 원래 요구되는 Windows 조건부 항목이며 resolver가 고른 허용 버전을 명세로 고정했습니다. 사용자 개발환경에 pip install/upgrade를 수행하지 않았습니다.

## 2. 두 차단 항목의 판단

**W-1: FILE_CHANGED_DURING_CHECK**. 원본 fingerprint가 lstat와 fstat의 ctime을 동일 의미로 비교합니다. 공식 CPython3.12.16 소스에서 경로 ctime을 birthtime으로 복사하는 부분과 핸들 ChangeTime 반환 경로를 확인했습니다. 이 의미 차이에 의한 거짓 양성이 유력하지만, Galaxy Book15개 파일의 원시 stat/SHA/ID가 없으므로 확정하지 않습니다. 실제 손상/교체/reparse 등도 배제하지 않았습니다. 진단 도구로114개 원시 자료를 확보해야 합니다.

검토 사본은 시각 비교를 삭제하지 않습니다. lstat끼리/fstat끼리 원래 ctime 포함 전후 비교를 유지하고, 잠긴 핸들의 Win32 Creation/Write/ChangeTime·128비트FileID·volume·크기·link·속성을 교차/전후 검증합니다. 원본 hash·파일 집합·링크 차단·검증 전 앱 import 금지는 유지합니다. native 정보 부족 시 안전하게 중단합니다. Windows에서 이 API 경로는 미실행이므로 수정 PASS가 아닙니다.

**W-2: Altair6.0.0 설치**. 공식 PyPI의 범용 wheel을 실제 다운로드·공식SHA 비교했고 CPython3.12 타깃 해시 설치 dry-run도 성공했습니다. Windows의 실제 index/미러/TLS/네트워크/pip 원문이 없어 설치 실패의 특정 원인은 UNKNOWN입니다. 버전을 바꾸지 않고 오프라인 설치 경로를 제공합니다. 실제 Windows 설치 성공은 재검증 대상입니다.

## 3. 보안·테스트

기존 독립 보안 원문에 따라 원본 Candidate B의 SECURITY_MAJOR_1/2는 **RESOLVED**, OVERALL_SECURITY_GATE는 **PASS_WITH_RISK**로 유지합니다. 과거 동결 문서의 PENDING을 고치거나 새 근거 없이 UNRESOLVED로 되돌리지 않았습니다. 신규 변경의 독립 QA는 별도 PENDING_REVIEW입니다.

SEC-RISK-01은 별도 신뢰 SHA 대조 절차로, SEC-RISK-02는38개 해시 lock과 --require-hashes 경로로 준비했습니다. SEC-RISK-03의 Manifest 누락 시 조기 반환은 실제 원본에서 확인했으며 별도 bootstrap 검토 사본은 누락/링크를 선차단합니다. 이 사본을 원본에 덮어쓰지 않았습니다.

실제 자체 결과: 단위28 PASS 및 -O28 PASS, 검토 verifier에서 기존 payload66 PASS 및 -O66 PASS, 기존 Gemini 무해 프로브 P1/P2와 P3 외부 고정hash 거절 통과. 정상 해시 설치 dry-run0 / 잘못된hash 거절1. 지원 검사기 정상0 / 변조 fixture 거절1. 최종 ZIP 재추출·49개 멤버 hash·38개 wheel 검사 통과. Windows 진단 도구의2개 무해 mock 검사는 실제 Win32 실행 증거가 아닙니다.

P3의 자체위조hash를 신뢰시키는 우회 시연은 이번 금지 범위에 따라 다시 실행하지 않았으며 원래 독립 결과만 참조합니다. 미수행을 PASS로 포함하지 않습니다. 최초 검토 코드 생성의 구문 오류/실패 원문도 보존하고 수정 후 실제 회귀 결과를 구분했습니다. 세부 명령/출력/범위는 evidence/와 SECURITY_REGRESSION_PLAN.md에 있습니다.

## 4. 보호와 남은 작업

보호한 Candidate B·Baseline A 전체 1,108파일의 SHA/크기 변경·삭제0. 실제 OpenAI 및 공공데이터 API0회. PyPI 다운로드/공식 메타데이터 조회는 이번 승인된 지원자료 작업으로 수행했습니다. 기존 운영/평가 원장·.env.local·데이터 원본·MAIN·QA·Playbook·서버를 변경하지 않았습니다. Git push/대회 제출0회입니다.

다음은 Galaxy Book에서 설치 원문과114파일 진단, 새 check/-O check·정상/변조/교체 검사를 받아 신규 Gemini 검토를 진행하는 것입니다. **WINDOWS_RUNTIME=NOT_VERIFIED / NEW_CHANGES_INDEPENDENT_QA=PENDING_REVIEW / CANDIDATE_B_1_RELEASE=NOT_BUILT / SUBMISSION_READINESS=NOT_READY**입니다. 최종 사용자 제출 승인을 선언하지 않습니다.
