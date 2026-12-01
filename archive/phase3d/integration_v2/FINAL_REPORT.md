# Phase 3-D.3 MAIN 통합 최종 보고

**MAIN 자체 판정 PASS_WITH_MINOR. 독립 검증 PENDING_REVIEW.** 실제 MAIN phase3p/app.py의 표시층에 Concept B Deep Forest Data Studio를 통합했다. 별도 정적 데모로 대체하지 않았다. 새 Critical/Major 결함은 자체 검증 범위에서 발견되지 않았다. 배포/대회 제출 승인을 의미하지 않는다.

- 구현: forest 사이드바·브랜드·로컬SUITE/SUIT·제주SVG4종·자연어/추천/작업탐색·결과우선 화면·Top8/전체표·품질·근거/Receipt/행참조/Trace·5exports·9상태·Live안내gate.
- 실제 Agent/Engine/service·Source Registry·Metric·완료/승인/비용/TLS 계약 보존. 오프라인 RuleProvider로 실제 CSV를 매 실행 검산한다.
- 고유 pytest 1100건: **1096 PASS / 4 FAIL / 0 SKIP**. 기존489는488/1Legacy, 신규UI28/28, 기존UI9/9. 기존QA57·Completion55·QA75·Source43·QA71·최신Live08독립95·로컬35·래퍼8 통과. QA94는93/94,MAIN35는34/35,기존디자인15는14/15로 알려진 시점/실행ID 기대 차이를 보존했다. 상세실패ID/명령은 회귀보고서.
- 실제 브라우저: 5해상도×8상태40조합 + 실제 계산 타이밍fixture LOADING5조합 PASS. 실제 다운로드25파일 PASS·현재 실행 bytes 일치. page/console 오류0·외부 요청0·수평 overflow0·폰트/SVG정상. screenshots는 실제 MAIN 렌더이며 직접 열람했다.
- 수치:1294등록행/26지역,한림읍70/빈칸1(순번43),전체이름빈칸4. 표준csv 직접 검산. 등록행을 운영 고유시설로 바꾸지 않았다. CRS미확정으로 지도핀 없음. 서귀포 비교는LIMITED,면적은UNSUPPORTED.
- 보존: 보호 11285개 내용변경0/누락0. 운영 승인01~08 소비 상태와08 단일 COMPLETED 보존. 실제 키 내용 읽기0, 새API/유료0, push/배포/제출0. 공식 데이터 GO1종 유지, Playbook 기존PARTIAL 유지.
- 기존 Live08 실제5문항 독립QA PASS_WITH_MINOR 기록 보존. 이번 UI는 오프라인이며 새 Live 검증을 수행하지 않았다. Antigravity 교차 검증과 새디자인 독립QA는PENDING_REVIEW.

잔여Minor/한계: native sidebar/toolbar의 작은 터치 영역·일부 accessible name,실기기/스크린리더/교차브라우저 미검증. 역사Legacy·QA 원장시점2건·독립실행JSONbytes1건 FAIL은 숨기지 않았다. 기존 export의 live_status 역사 필드는 호환성 보존한다. 신규 core BLOCKED는 없다.

실행: python3 -B phase3d/integration_v2/serve_offline.py → http://127.0.0.1:8543 (실제 MAIN,키 없이 loopback,오프라인). 원래 기본 실행은 cwd=phase3p에서 python3 -B -m streamlit run app.py (기존8513)다. 실제 검증 실행기·결과·스크린샷·전체변경 목록은 FILE_INDEX.json/MAIN_APP_CHANGELOG 및 각보고서에 있다.

다음 단계는 CODEX_QA_HANDOFF.md와 ANTIGRAVITY_REVIEW_REQUEST.md에 따른 수동 독립 UI/E2E 감사다. 그 전 최종 배포/제출 승인이나 새 유료 Live 세션을 시작하지 않는다.
