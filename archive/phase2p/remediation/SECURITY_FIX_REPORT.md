# 보안 검증 수정

작성 시각: 2026-11-12T13:02:48.416121+09:00

공식 데이터 NO_GO / 필수 인정 UNKNOWN / 새 코드 독립 감사 PENDING_REVIEW / LIVE_SMOKE_TEST_PENDING. Antigravity CLI·실제 LLM·유료 API·Git push·제출·UI 개발은 수행하지 않았다.

반환 검증은 응답 자체의 해시나 중복 판정 필드만 신뢰하지 않고 같은 불변 데이터 스냅샷·요청으로 신뢰된 내부 결과를 재생성해 전체 계약을 대조한다. operation·source ID·해시·버전·상태·단위·분모·조건·payload·행 참조·추가 필드까지 일치해야 한다. LLM 값은 정답으로 사용하지 않는다. 재계산 비용이 늘지만 이번 소규모 데이터의 신뢰 경계를 우선했다.

실행 엔진·Agent·검산/보고 생성 코드의 assert를 AST로 전수 검사해0개를 확인했다. 테스트의 assert는 유지했다. 일반/ -O 별도 subprocess에서 변조 결과가 AgentError로 거부될 때만 종료0, 수용 시42로 처리한다. 최적화 모드에서 pytest assert가 제거되는 것을 성공 근거로 쓰지 않는다.

텍스트 마스킹 외에 중첩 구조의 민감 키 값·JSON 문자열·HTTP 인증·query parameter를 마스킹한다. Provider 본문도 직렬화 전에 sanitize한다. 실제 환경의 모든 secret 값을 탐색하거나 출력하지 않고 가상 토큰만 사용했다. 저장된 신규 Trace를 스캔해 검사 토큰 평문0건이다. 과거 감사의 가상 토큰 재현 증거는 소유권에 따라 보존하며 이번 새 Trace 스캔 대상과 구분했다.

새 회귀는 반환 operation/unit/분모/추가필드 변조, Bearer/Basic, 환경변수 키, JSON 내 API Key, URL token, 저장 Trace 등을 포함한다. evidence/integrity.json과 tests/test_remediation.py를 따른다. 일반 마스킹이 모든 임의 비밀을 탐지한다는 보장은 하지 않는다. 키가 포함된 예외 원문·헤더를 로그에 쓰지 않는 원칙을 유지했다.
