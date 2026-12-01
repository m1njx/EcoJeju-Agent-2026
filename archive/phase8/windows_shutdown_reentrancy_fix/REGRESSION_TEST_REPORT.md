# RED/GREEN 회귀

- 수정 전 실제 ZIP 런처: 2회 SIGINT 후 부모 130, 소유 자식 및 LISTEN 잔존 1/1 재현. 증거 `evidence/red_double_signal.json`.
- 수정 후 실제 `run_wait`: SIGTERM을 무시하는 자식에 SIGINT 2~3회 총 20/20, 실패 0, 자식 PID 및 LISTEN 잔존 0. 소요 최솟값 2.236초, 중앙값 2.272초, 최대 2.302초 (`green_repeat.json`). 무시 자식에 단일 SIGINT 1/1: 약 2.031초, PID·LISTEN 없음 (`single_slow_child.json`).
- 실제 Mac Streamlit 런처: 같은 포트에서 11회 시작·종료, 그중 10회 실제 같은 포트 재기동, 11/11 PASS, 실패 0. 종료 최솟값 0.228초, 중앙값 0.342초, 최대 0.459초, 확인한 후손 PID·LISTEN 잔존 0 (`actual_repeat.json`). 시험용 시스템 Python 링크를 사용했으므로 청정 설치 검증은 아니다.
- 실제 런처 SIGTERM 1회 143·포트 재사용 옵션 바인딩 PASS; 준비 중 SIGINT 3/3 130·LISTEN 없음. 독립된 리스너 보존 및 동일 포트 재사용 3/3 PASS. 정리 예외 시 강제 정리 시도 및 오류 전파, Job 할당 실패·정리 예외 시 핸들 정리는 모의 검사다.
- 공식 검증기 일반 66/66, `python -O` 66/66. OFFLINE·MOCK_LIVE 데이터·완료·다운로드, 중복 원장, 설치 복구 회귀 PASS. mock fixture 초기 구버전에는 SIGINT 속성이 없어 실패했으며 해당 오류를 `windows_mock.log`에 보존하고 mock에 새 신호 속성을 추가하여 같은 기대 조건을 재검증했다. Windows 실기기 시험은 모두 NOT_VERIFIED다.
- ZIP 생성 후 비키 항목을 다시 추출하고 실제 포함된 런처의 이중 SIGINT 반례를 재실행: 부모 130, 자식·LISTEN 잔존 없음 (`postzip_double_signal.json`).
