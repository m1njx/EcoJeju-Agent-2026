# LIVE 수량 분석 실패 원인

B.1 실제 제품의 핵심 7문항은 기대 계약을 충족했습니다. 이어진 한림읍 재활용 수거함 수량 합계는 최초 요청에서 제품 원장이 실패를 기록했고, 제품이 `LEGACY_QUANTITY_COMPLETION_INVALID`로 중단했습니다. 이 슬롯의 HTTP 상태와 응답은 남아 있지 않습니다. 당시 API 서버의 응답이나 도달 여부는 미확인입니다.

B.1 검증 사본의 같은 `product_session.run_live()` 경로에서 실제 승인 원장 코드, Provider, EvaluationTransport 및 정책을 구동했습니다. 입력은 실제 실패 질문을 그대로 썼고, 키 로더의 파일 접근과 외부 HTTP만 가짜 값과 로컬 호출로 대체했습니다. B.1은 원장 예약 후 처음 호출하는 레거시 작업 스레드에서 `RC2_OFFLINE_NETWORK_BLOCKED`를 직접 발생시켰고, 외부 DNS 대용 스텁에도 도달하지 못했습니다. 제품 오류 코드와 HALTED 상태가 실제 기록과 같았습니다.

재현 스택의 작업 프레임은 `contracts.worker → runtime.<lambda> → providers.propose → evaluation._call → product_session.observed → stub_http`이며, 정책 프레임은 `stub_http → resolve → product_policy.dns → deny`입니다. 파일명·줄번호와 당시 요청 크기는 `evidence/thread_b1/trace_evidence.json`에 있습니다.

| 순서 | 코드 | 관측 |
| --- | --- | --- |
| 1 | `product_app.Service.run_analysis → product_session.run_live` | Streamlit 스크립트 스레드에서 세션 선택, 운영 원장과 별개인 평가 세션과 문항 grant 확인 |
| 2 | `product_credentials.local_environment → product_policy.live_context` | B.1은 승인된 질문 스레드에서 ContextVar를 켜고 종료 시 초기화 |
| 3 | `multi_service.run_analysis → CandidateBridge.for_legacy → Agent.run → contracts.bounded` | 수량 경로의 Provider와 분석 도구는 별도 일반 Python 데몬 스레드에서 실행. 이 코드 경로에 executor나 asyncio 위임은 없음 |
| 4 | `ResponsesProvider → EvaluationTransport.reserve → product_session.observed → _http` | 두 원장이 예약 후 DNS와 연결의 정책 검사에 도달. B.1의 작업 스레드에서 동일 ContextVar가 기본값이어서 전송 전 차단 |
| 5 | `product_session` 종료 | 예약을 되돌려 다시 실행하지 않고 실패를 기록. 사후 처리에서 해당 세션을 HALTED로 고정 |

B.2는 승인과 TLS·호스트·포트 규칙을 보존하면서, 이미 예약된 HTTP 호출 구간에만 현재 스레드와 기한을 확인하는 이전 가능한 범위를 전달합니다. 계산 스레드와 승인 없이 시작된 호출에는 권한이 없습니다. 장기 생존 스레드의 새 DNS·연결은 호출 범위 철회 또는 만료 즉시 거부됩니다. 이미 열린 연결의 데이터나 서버 청구는 네트워크 가드에서 취소할 수 없습니다. 취소, 만료, 예외 후 추가 요청이 차단되는지는 별도 무해 테스트로 검증합니다.

Phase 8.1에서 확인한 이전 결과 혼입은 B.1의 검증된 비교 맥락 필터 수정 대상입니다. 이번 오류는 다음 Source를 고르기 전에 발생합니다. 별도의 제주시 **지역별** 수량 모의 요청 입력 한도와도 실패 시점이 다릅니다. 이번 ZIP의 데이터 계산·Metric·Query/Completion 계약에는 변경이 없습니다.
