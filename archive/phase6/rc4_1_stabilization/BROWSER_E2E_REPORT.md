# 실제 MAIN 브라우저 결과

- 관측기가 없는 MAIN: OFF/ON, 1440×900·1280×800·768×1024·390×844·375×812에서 화면 62개, 실제 HTTP 파일 170개, 편집/취소 10개 검증 통과.
- 같은 실제 MAIN의 추가 UX 관측 8개: Source 불일치 안내, 768px 한글 어절, 1440px 첫 화면, LIMITED 표 높이. 통과.
- 현행 계약 이관: 실제 MAIN+격리 서비스 관측기에서 편집 37개, AppTest 물리 닫힘 대응 2개, 총 39개 통과. 제출 수·질문·Scope·결과·5종 파일 bytes를 실제 발급 결과와 대조했다.
- transient LOADING 및 LIVE_GATE를 관측기 없는 실제 MAIN의 OFF/ON에서 추가 확인했다. 인위적 서비스 지연 없이 진행 상태와 결과 복귀를 캡처했다.
- 검사 화면에서 수평 넘침·page/console 오류·폰트/이미지 로딩 실패는 0이었다. 인구 43개 지역의 스크롤/검색·직접 수치 및 기존 7개 후보 지표를 확인했다.

실제 Chrome 프로그램 입력/viewport 검증이며 실기기·한글 IME·장시간 부하 검증은 아니다. 원래 편집 취소는 수동 Esc/바깥 클릭 정책을 유지한다. 분석 제출 후 창 닫힘 검사에는 Esc를 사용하지 않았다. Source 안내는 비차단이며, 숫자는 실제 엔진에서 가져온다. 브라우저 요청은 loopback만 허용했다. 유료 LLM 및 공공데이터 API 호출 0회.

주요 증거: evidence/browser_main.json, ux_browser.json, migration_browser_all.xml, loading_browser.json, screenshots/. 일부 새 드라이버의 선택자/비동기 대기/ON 품질 카드 가정 오류는 분석 후 수정하고 기존 실패 로그를 보존했다. 제품 회귀를 기대값 완화로 숨긴 것이 아니다. 모든 결과는 자체 검사이며 새 독립 QA는 PENDING_REVIEW다.
