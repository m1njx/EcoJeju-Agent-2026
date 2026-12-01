# 최종 보고
기준 실행 ZIP SHA-256: `b60f3d997512a169e9641f119856d35bff4b39973d697f1249cab8a104288cf7`  
신규 비공개 ZIP SHA-256: `d8fe69b00818a0c221d0829214f05bdbea1f043299d60db8d74767ac1118faac`  
기획 PDF SHA-256: `c4642963bf5d6cafac098f3b199dc990f7c308eed08441e0814283f120092054`  
실제 유료 API 호출 0회. 기존 승인 원장 재사용 없음. 기존 원본 ZIP·PDF 해시 재확인 일치.
신규 실행 ZIP: `~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/windows_native_remediation/release/EcoJeju_Agent_Windows_Remediation_PRIVATE.zip` (80,172,763바이트).

정식 검증기 `--check-zip` 일반/`python -O` 각각 115파일 통과. 최종 작업본 회귀 일반 및 `-O` 각각 66/66 통과. 별도 모의 원장의 17개 승인·경쟁 조건을 양 모드에서 검증했으며 변경 파일과 미등록 파일을 차단했다. 증거 `evidence/ledger_and_security.json`, `retest_*.log`. 기존 Major 해결 판정은 과거 독립 QA의 범위이며 이번 새 패키지의 독립 보안 QA는 PENDING_REVIEW다. 링크·교체·Manifest 누락의 이번 릴리스 전체 공격 재현은 추가 독립 점검이 필요하다.

청정 설치 결과: `evidence/clean_install_result.json` 참고. {"clean_venv_install": "PASS", "browser": [{"mode": "OFFLINE", "downloads": ["analysis.csv", "maintenance.csv", "plan.json", "trace.json", "summary.md"], "value": 188}, {"mode": "MOCK_LIVE", "downloads": ["analysis.csv", "maintenance.csv", "plan.json", "trace.json", "summary.md"], "value": 188}], "restart": "PASS", "actual_api_calls": 0}

Windows 실기기·새 패키지 독립 QA·실제 LIVE는 미실행. 새 ZIP은 평가용 키 포함 비공개 파일이다. 대회 업로드 크기 제한은 확인되지 않았다. 제출 판정 NOT_READY.

무과금 회귀: Q08→Q09→Q10, Q10→인구, Q03→Q06, 중복 실행·예약, 한림읍 70행·188개, 허위 999 차단과 다운로드 5종을 포함하는 A~J 및 완료 계약 6개 통과 (`evidence/local_routing_and_completion_regression.json`). Mac 청정 설치 첫 시도는 다운로드로 200초 제한을 초과했고 (`evidence/clean_verify.log`), 늘린 시간 제한의 새 가상환경 재시도는 Chrome OFFLINE·MOCK_LIVE와 각 다운로드 5종 및 재시작까지 통과했다 (`evidence/clean_install_result.json`). Windows 검증은 아니다.
