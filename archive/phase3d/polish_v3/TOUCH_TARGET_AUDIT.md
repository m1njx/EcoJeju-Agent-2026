# 실제 터치 영역

수정 전390/375px의 열린 native sidebar 닫기28×28, chart/table toolbar 일부폭22.390625px를 직접 재현했다. 수정 후 닫기·펼치기·메뉴·Deploy 및 toolbar를 최소44px 정방형으로 확장했다. 본문 주요 컨트롤 기존46px/모바일48px 유지. keyboard_probe.json의 toolbar3해상도, edit_workflow.json의 native5해상도, minor_reproduction_after.json 및 browser_results.json controls가 실제 값이다.

범위: stSidebarCollapseButton/stSidebarCollapsedControl/stMainMenu/stAppDeployButton 내부 button, stExpandSidebarButton, stElementToolbar 내부 button. 버전1.54의 관찰한 test-id만 한 CSS 블록에 모았다. 클래스 해시·nth-child·DOM 재배열·전역 JS·가짜 클릭영역·가상 aria-label 삽입은 사용하지 않았다. 공식 크기 옵션이 없어 제한된 fallback을 선택했으며 다음 Streamlit 버전에서 재검사해야 한다. 훅이 없어지면 원래 native 동작으로 돌아간다.

실제 sidebar 열기/닫기와 다운로드·탭·버튼을5해상도에서 조작했고 페이지 overflow·시각적 겹침을 발견하지 않았다. 모든 DOM 쌍의 수학적 겹침 검사를 수행한 것은 아니다. 일부 프레임워크 아이콘은 목적 이름이 부족하다. 이름 있는 텍스트 버튼의 빈 aria 값이나 닫힌 offscreen sidebar를 결함으로 오집계하지 않았다.
