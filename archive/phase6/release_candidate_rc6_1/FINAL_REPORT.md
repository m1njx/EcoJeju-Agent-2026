# RC6.1 최종 결함 수정·릴리스 폴리싱

자체 판정: **PASS_WITH_MINOR**. MAIN 수정과 새 ZIP·14쪽 PDF를 생성했다. RC6를 포함한 기존 RC1~RC6는 변경하지 않았다. 새 사용자 서버는 `http://127.0.0.1:8616`이며 RC6.1 표기를 확인한다. 기존8599/8600/8610과 구분한다.

| 판정 | 상태 |
|---|---|
| RC6_1_BUILD_STATUS | PASS_WITH_MINOR |
| LONG_QUERY_COMPARISON | PASS |
| EDITOR_UX | PASS |
| RESPONSIVE_DESIGN | PASS_WITH_MINOR |
| LAUNCHER_REPRODUCIBILITY | MAC_VERIFIED |
| OFFLINE_AND_MOCK | PASS |
| GPT_LIVE_UI_READINESS | MOCK_AND_UNAPPROVED_GATE_VERIFIED |
| DATA_ACCURACY | PASS |
| WINDOWS_RUNTIME | WINDOWS_RUNTIME_NOT_VERIFIED |
| SECURITY_INDEPENDENT_QA | PENDING |
| USER_ACCEPTANCE_READINESS | READY_FOR_USER_TESTING_WITH_LIMITATIONS |
| SUBMISSION_READINESS | NOT_READY |

긴 비교를 Source/Metric 범위에서 해석해 실제1294/388행·기준시점·정의·컬럼 차이를 LIMITED로 제공한다. 우열·효율·미검증비율은 계속 거절한다. 편집창은 매번 마지막 실제 질문으로 열리고 취소/재열기로 초안을 폐기한다. 오류/hero 겹침, payload의 구버전 시작문서, 경로 canonicalization과 종료 전파를 수정했다. 원본·정제 데이터 bytes는 그대로다.

검증: 단위99, 최적화99, 활성248, 배포54, 무결성15. 실제 Chrome 주검사92기록+보충23기록과 별도 콘솔계측 반복12기록, 5종 다운로드 93세트/465파일. FAIL/ERROR/SKIP 및 초기 실패는 REGRESSION_REPORT와 원시 증거에 분리했다. 역사적 전체 테스트 PASS를 선언하지 않는다.

실제 OpenAI/공공데이터 API **0회**, 실제 과금0. 키/.env.local 내용을 읽거나 출력하지 않았다. 기존7문항 Live PASS는 과거 대표 시나리오 근거이며 새 제품 Live 실행 증거가 아니다. Git push·배포·제출·Antigravity 자동CLI 실행0회.

ZIP SHA-256 `a28bf8b79bcafdd794900faa37a1b6ad59b4af5d5342a9a513262b280f76e619`. payload Manifest `a660a1716c96b4f0f28522bc6e5dd8d5738faf279d8f3982c6b03c2e96f48d77`. 외부 기준과 검사기 진위를 별도로 확인해야 하며 같은 ZIP만으로 인증되지 않는다. Windows 실실행·보안 Major 독립검증·Gemini RC6.1 인수는 대기다. 최종 대회 제출은 NOT_READY다. 데이터 게이트는 고정 제주시 원본 GO와 사용자 전달11/16 회신의 제한적 보조3종 범위로 구분하며 원래 거버넌스 기록은 변경하지 않았다. 이는 독립 릴리스 승인과 별개다.
