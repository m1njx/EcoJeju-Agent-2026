# 실제 Chrome 검증

실제 MAIN 127.0.0.1:8636, OFFLINE 가드 환경에서 1440×900·1280×800·768×1024·390×844·375×812를 검사했다. 원래8616은 변경·종료하지 않았다. 주검사 상태 PASS, 기록 92개. Q1·Q2·단일데이터4종·품질·제한/미지원·두 Provider·기록 복원·미승인Live·편집/취소·연속질문·출처·5다운로드를 포함한다.

실제 다운로드 전체 103세트/515파일. 각 파일의 원문·수치·Source/Metric·상태·참고 역할·Provider·UTF-8/BOM·수식 방어·Trace/Finish를 대조했다. DOM에서 overflow0·stException0·깨진이미지0·pageerror와 사용자용 텍스트의 내부 용어 누출을 검사했다. 콘솔은 원문을 보존하고 경고를 숨기지 않았다. 신규 불투명 색상6쌍의 명도 대비는5.63~11.72:1로 일반 텍스트AA를 충족한다(contrast.json). 전체 접근성 인증이나 실제 실기기/한글IME/Windows/Safari 전수 인증은 아니다.

스크롤의 최초 2회 실패를 before_scroll_nonce / before_component_scroll 로그로 보존했다. script-only HTML의 실제 DOM이 빈 노드인 것을 scroll_probe.json에 기록했고 공개 HTML component로 변경해 연속 결과의 제목 이동을 검사했다. 데이터 계산 실패를 UI 드라이버 수정으로 숨기지 않았다. 추가 최종 표시 보완/원본지문 검사 범위는 final_focus.json과 해당 코드 지문에 연결한다.

전후 및 상태별 실제 화면은 screenshots에 있다. 승인 reference를 기준으로 SVG/폰트/팔레트를 유지했으며 회화PNG는 사용하지 않았다. 픽셀 수준 디자인 일치나 모든 접근성 항목 PASS를 주장하지 않는다.
