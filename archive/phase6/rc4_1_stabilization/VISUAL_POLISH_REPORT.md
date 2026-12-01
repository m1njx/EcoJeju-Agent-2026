# Jeju Citrus & Forest 표시층 정리

디자인 원본·PNG·폰트·팔레트는 그대로다. approved_reference.jpeg를 실제 열고, frozen RC4와 현재 MAIN의 실제 스크린샷을 나란히 비교했다. screenshots/reference_comparison.png·before_after.png. 픽셀 동일성이나 사용자 최종 재승인을 주장하지 않는다.

- quality_summary: OFF/ON 모두 기존 st.bar_chart를 검증된 labelled_bars로 통일. 진단 값·단위별 분리는 동일하고 직접 값 text layer를 표시한다.
-768px 예시: 앱 소유 key 아래에서 한글 keep-all과 태블릿 세로 배치를 적용. 실제15개 한글 어절 각각의Range가1개 line fragment임을 측정해 ‘기/록’ 분할이 사라짐을 확인했다. 비공개 전역 DOM/데이터 이벤트는 수정하지 않았다.
-1440×900: Hero/질문 카드의 여백만 줄이고 그림과 질문의 위치를 조정했다. 카탈로그 미리보기 제목 y=783.97px로 첫 화면 안에 들어온다. 목업 수치가 아니라 실제 엔진 미리보기다.
-LIMITED2행 표: 실제 행 수로 height를 제한해1440/768/375 모두108px(기존360px)로 확인했다. 전체 행/출처별 독립 현황·다른 시점 제한은 유지한다.

실제 MAIN OFF/ON의5해상도1440×900·1280×800·768×1024·390×844·375×812에서62화면·170HTTP 다운로드 통과. 이관 브라우저39개(37목적+AppTest물리닫힘2) 통과. 별도 UX8관측 통과. page/console오류0·검사 화면 수평 넘침0·폰트/이미지 실패0.

전체 WCAG·실기기·한글 IME·장기 부하는 미검증이다. native Toolbar/일부 아이콘/포커스 복귀의 기존 경미 제한은 별도 남는다. UI 변경으로 Agent/Source/지표/수치·다운로드를 바꾸지 않았다.
