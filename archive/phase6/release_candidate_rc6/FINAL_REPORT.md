# EcoJeju RC6 최종 제품·제출 후보

자체 판정: **PASS_WITH_MINOR**. 기존 MAIN 표시·데이터·Provider 계약을 재사용하는 `phase3p/product_app.py` 제품 진입점과 RC6 ZIP/PDF를 실제 생성했다. 기존 `phase3p/app.py`와 RC1~RC5는 덮어쓰지 않았다. 새 제품은 기본 OFFLINE·4종 자료이며 사이드바에서 Mock/GPT Live를 선택한다. 유료 활성화는 사용자가 화면에서 새 한도와 전송에 동의할 때만 가능하다.

이번 단계 실제 OpenAI/공공데이터 API 요청 **0회**, 실제 유료 비용 **0**. 기존 실제 Live 대표7문항 독립 PASS를 과거 범위로만 인용한다. 신규 제품 일반 Live 질문은 미실행이다.

| 판정 항목 | 상태 |
|---|---|
| PRODUCT_FUNCTIONALITY | PASS_WITH_MINOR |
| OFFLINE_READINESS | PASS |
| MOCK_LIVE_READINESS | PASS |
| GPT_LIVE_INTEGRATION | MOCK_TESTED_REAL_PRODUCT_LIVE_NOT_RUN |
| MULTI_SOURCE_ACCURACY | PASS |
| CITY_COMPARISON_READINESS | PASS_WITH_LIMITATIONS |
| UI_DESIGN_ACCEPTANCE | PASS_WITH_MINOR |
| WINDOWS_COMPATIBILITY | STATIC_REVIEW_ONLY_WINDOWS_RUNTIME_NOT_VERIFIED |
| PACKAGE_REPRODUCIBILITY | PASS |
| LICENSE_AND_CONTEST_ELIGIBILITY | PUBLIC_TERMS_VERIFIED_ORGANIZER_REPLY_USER_PROVIDED |
| SECURITY_INDEPENDENT_QA | PENDING |
| USER_ACCEPTANCE_READINESS | PASS_WITH_LIMITATIONS |
| SUBMISSION_READINESS | NOT_READY |

실제 실행: 신규단위 42, 최적화반복 42, 선정활성회귀 248, 배포본 검사 54, 무결성 단위 12. 실제 Chrome 주검사 82기록·보충 19기록, 다운로드 415파일. 세부 FAIL/ERROR/SKIP은 REGRESSION_REPORT와 원시 XML에 있다. 역사적 전체 회귀 PASS라고 합산하지 않았다.

제출 ZIP `submission/EcoJeju_Agent_RC6.zip`: 1,084,506바이트, SHA-256 `abc75807ddfd0e575b55888bdf9231f8dc448c6df9b52e8f1263dc4f28b6f062`. 내부 실행파일 108개, Manifest `cac74fb8c16be058168b39faa9945ab4e5b9e0a8c1bcb580e1def882e1622529`. PDF14페이지는 전부 렌더링했다. 사용자는 START_HERE를 먼저 읽는다.

주요 제한: 실제 Windows·독립 보안 QA·Gemini RC6 인수는 미완료. 참고 이미지의 회화 질감은 권리 확인된 SVG 대안이며 픽셀 일치가 아니다. 한국어 자유질의 전 범위를 검증하지 않았다. 실제 대회 제출·Git push·원격 배포는 수행하지 않았다. 독립 QA는 PENDING_REVIEW다.

자체 검증 범위에서 신규 Critical/Major 발견0건. MAIN 추가7파일과 원본 대비 diff는 evidence/main_changes.json/.diff, 원본92,144파일 보존 결과는 evidence/originals_after.json에 있다. 공식 데이터 판단은 고정 제주시 GO와 최신 사용자 전달 회신에 따른 보조3종의7지표 범위를 구분한다.


## 현재 로컬 실행

제품 URL: http://127.0.0.1:8610 . 최종 payload Manifest `cac74fb8c16be058168b39faa9945ab4e5b9e0a8c1bcb580e1def882e1622529`의 독립 venv/검증 단계로 실행했다. 기본 OFFLINE,4종 자료, 유료 세션 미활성화 상태를 실제 Chrome에서 확인했다. 이번 Codex 유료/API 호출0회. 기존8599/8600은 유지한다. 시작 명령은 `python3 -I -S run_product.py`(개발 루트) 또는 배포본 Start_EcoJeju 스크립트다. 기존 프로젝트 키는 서버 로더가 지정 디렉터리에서만 나중에 읽으며 AI는 열람하지 않았다. 실제Live는 화면에서 새 한도·전송 동의 후 질문을 실행할 때만 가능하다.
