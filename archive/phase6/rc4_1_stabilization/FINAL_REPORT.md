# Phase6-RC4.1 최종 자체 보고

자체 판정 **PASS_WITH_MINOR**. 현행 회귀 계약을 명시적으로 이관했고, Source 불일치 안내·한글 진단표·품질 차트·반응형 여백을 실제 MAIN에 반영했다. 독립 재검증은 **PENDING_REVIEW**, 보안은 **SECURITY_QA_PENDING**, 최종 제출은 **NOT_READY**다. RC5는 생성하지 않았다.

원본 전체1818건 실제 재실행:1776 PASS/42 FAIL/0 ERROR/0 SKIP. 현행 계약 커버리지1818/1818 PASS(원래1776 통과+명시적42개 이관). 이관 UI37+차트1+과거4 전부 PASS. 새 AppTest8/8 PASS 및 실제 Chrome 대응 닫힘2/2 PASS. 소유 테스트 묶음56/56, 한글 진단표1/1 PASS. python -O 명시 검사13개 PASS. 반복 테스트·같은 목적을 신규로 이중 합산하지 않는다.

실제 MAIN OFF/ON의5해상도1440×900·1280×800·768×1024·390×844·375×812에서62화면·170HTTP 다운로드 통과. 이관 브라우저39개(37목적+AppTest물리닫힘2) 통과. 별도 UX8관측 통과. page/console오류0·검사 화면 수평 넘침0·폰트/이미지 실패0.

원본42 FAIL을 삭제하거나 PASS로 재기록하지 않았다. 수정 전 실제 재현과 최종 원본1818 실행 로그를 보존하고, 현행 이관별 목적/입력/원래 단언/새코드를 MIGRATION_MAP.json에 연결했다. 새로운 실제 기능/수치/보안 회귀는 자체 검사 범위에서 발견하지 않았다. 일반안정화 성공을 제출권리 Major RC4-LEG-001 또는 보안 Major 독립 해소로 표현하지 않는다.

실제 MAIN 변경: 4개.

- phase3p/design/forest.css
- phase3p/design/multi_view.py
- phase3p/design/presentation.py
- phase3p/design/view.py

핵심 수치·허용7지표·금지 분석·CSV 사용자표·Trace v2·5종 다운로드·FeatureFlag 기본false를 유지했다. 원본 RC1~RC4/QA/DATA/디자인/Playbook/운영 원장은 불변 검사를 수행했다. .env.local/실제키 내용 조회0, 유료LLM/공공데이터API0, push/원격배포/제출0. 공개 공식 문서·데이터 상세 페이지의 웹 조회는 별도 출처 확인이며 데이터 API 재호출이 아니다.

미확정: 회화 PNG 생성자/모델/프롬프트/재배포 권리, 신규3종 필수 인정·최종 제출 요건, Playbook동봉 권리, 실기기·한글IME·전체 접근성·완전오프라인 최초설치·장시간부하. 기존nativeToolbar/아이콘/포커스의 경미 제한을 유지한다.

다음 단계: GEMINI_QA_HANDOFF.md의 수동 재검증. RC4.1 독립QA 통과 후에만 별도 RC5 제작 여부를 판단하며, 이번 자체 보고로 최종 제출 승인을 선언하지 않는다.

추가 상태 검증: 실제 MAIN OFF/ON에서 LOADING과 LIVE_GATE를 확인했고, 기존 편집·오류 복구와 합쳐 9개 UI 상태를 검증했다. 자세한 범위는 UI_STATE_VERIFICATION.md 및 BROWSER_E2E_REPORT.md. 기존 QA 자기참조는 이번 보호 트리 밖 임시 경로에서 원본 엔진 64/64·수치 Oracle 46/46 PASS이며, 이전 실패 이력은 별도 보존한다.
