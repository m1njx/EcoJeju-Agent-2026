# 제품 브라우저 검증

실제 Google Chrome, 격리 localhost8691. 원본 런처의 pre-import 검증/새 HOME/새 venv/의존성36종/pip check 후 실행했다. 기존 서버는 종료하지 않았다.

- OFFLINE·Mock 사전2문항 PASS, 미승인 LIVE UI 차단/API0/원장없음 확인 후 새 UI 승인을 활성화했다.
- 실제 LIVE 선택 핵심7문항:5 PASS/2 FAIL, 실제 GPT 사용2문항. 선택LIVE와 이번 결과 실제Provider를 구분하는 표시 확인.
- Desktop1440×900 실제 LIVE 화면/Trace/5종 다운로드를 보존했다. Mobile375×812는 유료 중단 뒤 OFFLINE으로 검사했다. 실제 모바일 GPT Live는 미검증이므로 BROWSER_LIVE_UX=PARTIAL이다.
- OFFLINE 확장20문항 20 PASS/0 FAIL. 다만 수량→타Source 연속 흐름은 오류로 별도 기록하며 새 대화 복구 PASS다.
-375px 질문 편집→변경→취소→닫힘→원문 유지 PASS. editor_cancel.json 참조.
- LIVE 서버 종료/포트 해제 후 정식 원본을 --no-live-api로 재실행하고 OFFLINE 화면/질문/다운로드를 확인했다. 유료 서버 재시작으로 승인을 연장하지 않았다.
- 이번 실행에서5개 해상도 전체/실물 Windows/Safari를 검증하지 않았다. 기존 QA로 대체하지 않는다.

스크린샷 Q01의1294카드/실제LIVE/사용량 및 Q03의모델0/과다 거절을 직접 열어 검토했다. 추가 모바일 스크린샷도 보존했다. 콘솔 경고는 숨기지 않고 원문을 남겼다. 자동화 제어 STOP/selector timeout을 API 또는 제품 예외와 구분한다.

실제 Live 출처·Trace는 다운로드 파일로 대조했으며 해당 탭의 독립 클릭 시각 검사는 별도 수행하지 않았다. 실제 Live 결과에서 동일 브라우저의 OFFLINE 전환은 완료하지 않았고, 원본 런처의 무과금 재시작 후 OFFLINE 복구를 확인했다. 이를 완전한 Live UX PASS로 표시하지 않는다.
