# Provider 왕복 수정

작성 시각: 2026-11-12T13:02:48.416121+09:00

공식 데이터 NO_GO / 필수 인정 UNKNOWN / 새 코드 독립 감사 PENDING_REVIEW / LIVE_SMOKE_TEST_PENDING. Antigravity CLI·실제 LLM·유료 API·Git push·제출·UI 개발은 수행하지 않았다.

외부 연동 기능을 새로 개통한 것이 아니라 기존 Adapter의 결과 반환 결함을 수정했다. runtime.last에 실행 인자·검증된 facts·지문·분모·조건·단위를 넣고 원본 행/주소는 넣지 않는다. Provider는 function_call 항목을 보존하고 해당 call_id에 function_call_output을 연결한 뒤 다음 요청에 포함한다. reasoning 등 반환 이력도 보존한다. 한 실행의 이력은 시작 시 분리하고 누적 비용·호출 예산은 초기화하지 않는다.

신규 Mock은 고정된 응답3개를 무조건 반환하지 않는다. 이전 function_call_output을 읽어 다음 도구를 선택하고 실제 집계값을 관찰한 뒤 finish를 반환한다. 메시지 순서 function_call→function_call_output→function_call→function_call_output, ID연결 및 실제 인자를 검사했다. Fake Provider 제한 재시도와 기존 Mock·오류·시간·예산 검사는 그대로 통과했다.

과거 Mock 응답에는 call_id가 없으므로 주입된 Mock transport에서만 mock-call-* ID를 생성하는 호환 경로를 둔다. 실제 기본 HTTP transport 응답은 call_id 부재를 오류 처리한다. 실제 서버 수용·계정·모델 성능·비용은 미실행이며 LIVE_SMOKE_TEST_PENDING이다. 승인/전송 차단을 해제하거나 실제 키를 사용하지 않았다.
