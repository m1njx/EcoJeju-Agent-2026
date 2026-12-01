# 질문 편집 수명·원문 보존

기존 서버1440/375에서 최초 입력 빈값을 실제 재현했다. 단순 session_state.question 복원만으로는 두번째 제출 뒤 다시 빈값이 나타났다. `editor_stale_after_submit.json`과 before_widget_epoch 로그에 실패를 보존했다.

새로 열 때 기준은 `analysis.question`이다. 비위젯 seed를 Dialog로 전달하고, 열기별 새 widget key로 이전 fragment 입력 상태와 분리한다. 사용자 입력은 열린 동안 유지하고 실행 시 실제 값 하나를 큐로 고정한 뒤 전체 앱에서 계산한다. 취소/Esc 후 재열면 마지막 실제 질문으로 시작한다. 과거 초안을 새 결과 질문으로 오인하지 않는다. 기존 기본 question_panel 호출은 같은 기본키와 동작을 유지한다.

실제 Chrome 자동복원 비교 72회와 Desktop/375/390 취소 반복·동일질문재실행, 새브라우저 빈질문, 모든분석연속실행을 검사했다. 캡처 `screenshots/editor_restored_*`. 취소는 계산·다운로드를 바꾸지 않고 새세션은 이전질문을 복원하지 않는다. Dialog 표시의 순간 애니메이션/Native Esc focus·실기기 IME까지 완전 해결로 주장하지 않는다.
