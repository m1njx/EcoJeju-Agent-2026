# 실제 MAIN 브라우저 E2E

실행: python3 -B phase3d/integration_v2/serve_offline.py (실제 phase3p/app.py,127.0.0.1:8543). 타이밍 전용: 같은 명령 뒤 --slow-fixture (8544). 검사: python3 -B phase3d/integration_v2/browser_checks.py.

Python3.14 / Streamlit1.54.0 / 기존 설치 Chromium headless / Playwright 사용. 신규 설치·외부 페이지 접근 없음. 실제 앱/서비스/CSV를 사용했고 9상태45개 viewport 조합 PASS, 실제 파일25개 다운로드 PASS, pageerror·console error·외부 HTTP 요청0. 원시 결과 evidence/browser_results.json과 browser_verified_console.log. 실제 렌더 PNG는 screenshots/에 있다.

처음 폰트 ready만 기다린 검사에서는 SUITE 로딩 완료 전 check가 실패해 font.load+ready로 실로딩을 기다렸다. 처음 UI가 변환 중인 프레임을 찍어 DOM stale 제거·quiet350ms·2 animation frame을 기다리게 했다. 실제 sidebar 버튼에는 Open sidebar라는 accessible name이 없어 관찰된 Streamlit test ID로 검사기를 연결했다. 기대 결과나 실제 숫자를 완화하지 않았다.

초기 다운로드에서 JSON 미디어 참조 소멸을 발견하여 제품의 다운로드 재실행 동작을 수정했다. 이후25파일을 같은 실행 Trace와 재검증했다. 초기 실패 로그도 보존했다. LOADING5건은 타이밍 fixture이며 production 응답 시간을 측정한 성능 벤치마크가 아니다.

화면을 직접 열어 desktop 초기/정상/품질/LIMITED/UNSUPPORTED, mobile 초기/정상/다운로드의 한글·레이아웃·SVG를 검수했다. 실기기·다른 브라우저·스크린리더·운영체제 IME·전체 WCAG 인증은 미수행이다.
