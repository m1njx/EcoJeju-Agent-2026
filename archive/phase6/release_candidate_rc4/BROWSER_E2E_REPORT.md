# 실제 브라우저 실행

MAIN 62개 화면·170개 HTTP 다운로드, RC4 검증 후 실행 30개 화면·70개 HTTP 다운로드, 추가 모바일/상태 26개 화면·20개 다운로드. 모두 완료, 콘솔·페이지 오류0/폰트·이미지 로딩 실패0/검사한 화면의 document 수평 넘침0. 브라우저는 설치된 Chrome/Playwright, 1440×900·1280×800·768×1024·390×844·375×812, OFF/ON 모두 사용. 실기기·다른OS는 미검증.

명령:
- python3 -I -B phase6/release_candidate_rc4/tools/start_main.py false (port8751)
- python3 -I -B phase6/release_candidate_rc4/tools/start_main.py true (port8752)
- python3 -I -B phase6/release_candidate_rc4/tools/browser_rc4.py
- python3 -I -B phase6/release_candidate_rc4/tools/start_app.py false / true (검증한 RC4 추출본 port8761/8762)
- python3 -I -B phase6/release_candidate_rc4/tools/browser_rc4.py --package
- python3 -I -B phase6/release_candidate_rc4/tools/supplemental_browser.py

출처·원문·수치·Source/Metric·상태·Finish 참조·MIME·HTTP 실제 다운로드 bytes/BOM·수식 주입 방어를 파일 내용으로 확인했다. 네이티브 버튼 accessible name에 아이콘이 추가되어 최초 exact-name probe는 timeout했다. own driver를 라벨 suffix로 수정했고 초기 로그를 보존했다. UI 오류로 계산 성공을 위장하지 않는다.

MAIN은 실제 개발 경로를, package는 외부 검사 후 비공개 읽기 전용 실행 바이트를 썼다. 마지막 ZIP 동결 전 KNOWN_ISSUES/LIVE_VALIDATION_SCOPE/EXECUTION_GUIDE 문서만 갱신했고, 최종 executable/UI/데이터/자산 바이트가 브라우저 검증본과 동일함을 final_package_check로 확인했다. 출력·캐시·임시원장은 RC4 scratch/evidence에 격리했다. 외부 브라우저 요청은 loopback/data/blob 외 차단했다.

LOADING status 코드는 유지하나 순간 상태의 정적 캡처/장시간 타이밍은 별도 미검증이다. INITIAL/RESULT/QUALITY/GLOBAL_QUALITY/LIMITED/UNSUPPORTED/ERROR/LIVE_GATE를 실제로 검사했다.118개 이상 실제 MAIN/검증 사본 screenshot을 보존했으며 mockup 캡처로 대체하지 않았다.
