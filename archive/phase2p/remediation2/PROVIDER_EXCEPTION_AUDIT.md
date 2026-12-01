# Provider 상세 예외 보존

작성: 2026-11-12T13:57:11.887140+09:00

공식 데이터 NO_GO / 대회 필수 인정 UNKNOWN / 실제 LLM LIVE_SMOKE_TEST_PENDING / 새 코드 독립 검증 PENDING_REVIEW.


AgentError는 ValueError 하위다. parser와 HTTP 경로에서 AgentError를 먼저 재전파하고 예상된 JSON·타입·키 오류만 PROVIDER_RESPONSE_INVALID로 변환한다. 예외 원문은 외부에 내보내지 않는다.

call_id=None은 실제 transport 모드에서 PROVIDER_CALL_ID_MISSING, 빈값/잘못된 타입/중복 ID는 PROVIDER_CALL_ID_INVALID다. 정상 ID와 native 왕복을 유지한다. JSON 구문 오류는 RESPONSE_INVALID, 인자 배열 등 비객체는 PROVIDER_ARGUMENTS_INVALID, function_call이 없는 응답은 PROVIDER_CALL_SHAPE다. TimeoutError transport 주입은 민감 문자열 없이 기존 PROVIDER_TRANSPORT_ERROR로 종료한다. Agent의 대기 제한 TIMEOUT도 기존 회귀로 확인한다.

Mock에서만 지원하는 ID 생성 호환은 유지했다. 실제 응답 모드를 모의한 검사는 메모리 transport로만 수행해 실제 서버·키·외부 통신을 사용하지 않았다. 상세 예외 수정은 성공 기준을 완화하는 변경이 아니다.
