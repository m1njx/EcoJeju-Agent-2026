# Phase 8.15 Q10 실제 Chrome 재시험 보고

**결과는 FAIL이다.** 사용자가 지정한 질문 `한림읍 재활용 수거함 수량 합계는 몇 개인가?`를 독립 QA를 통과한 수정 사본의 실제 Chrome 제품 화면에서 한 번 제출했다. 로컬 질문 해석 단계가 `UNSUPPORTED`를 반환해 실제 GPT API 요청은 0회였다. 따라서 70행·188개, 실제 Tool Calling과 완료 클레임은 이번 실행에서 검증되지 않았다. 지시된 중단 조건에 따라 재시도하지 않았다.

## 확인된 경계

질문 원문과 실행 Trace의 지역 필터는 한림읍으로 일치했다. Trace의 `query_intent`는 수량 요구를 정량 합계로 결합하지 못하고 `requested_metric=registered_records`, `requested_operation=count`, `UNPARSED_REQUIREMENT:재활용수거함수량인`으로 기록했다. 계획은 `reject`, 상태는 `UNSUPPORTED`였다. 이 기록은 실제 실패 경계가 모델 응답이나 완료 클레임보다 앞선 질문 해석·지원 판정임을 보여 준다. 해당 형태소가 발생한 소스 코드 내부의 정확한 원인은 이번 실행에서 확정하지 않았다.

사용자의 기대값은 Phase 8.14 독립 QA가 별도의 질문 형태와 로컬 시나리오에서 확인한 Oracle이다. 이번 질문의 실제 결과로 188개를 생성하거나 화면에 표시하지 않았다. 실제 API를 호출하지 않았으므로 HTTP 상태와 모델 Tool call_id, 클레임 경로는 해당 없음이다.

## 승인과 실행 증거

- Phase 8.14 독립 `Q10_CONTRACT_INDEPENDENT_QA`, `PRODUCT_REGRESSION`, `SECURITY_REGRESSION` 및 `INVALID_CLAIM_REJECTION` PASS, `CONTROLLED_LIVE_READINESS=READY`를 확인했다.
- `98f500a05912c820bce4f1054247b71e45a5a690a40087156846d988a2f64b6a` 매니페스트의 115개 파일을 검증했다. 정식 검증기에서 프로젝트 코드 import 전 검증과 스테이징 후 재검증을 확인했다.
- 실제 제품 화면에서 새 평가 원장을 생성하고 사용자 승인 범위인 총 3회, 질문당 3회, 출력 600토큰, 로컬 비용 USD 0.20 이하로 설정했다. 유효기간은 30분보다 짧은 29분으로 적용했고 누적 예약 토큰은 200,000으로 설정했다.
- 이번 단일 실행은 원장 질문 1건, API 요청 0건, 입력·출력 토큰 0건, 예약 USD 0, 사용량 추정 USD 0이다. 원장은 질문 한도 도달로 `COMPLETED` 상태다. 실제 계정 청구액은 `NOT_VERIFIED`다.
- 화면에 반환된 `UNSUPPORTED` 결과의 표준 다운로드 5종은 실제 Chrome에서 생성됐다. 이 파일들은 Q10 정상 분석의 성공 증거가 아니다. 브라우저 오류는 0건이며 격리 서버와 포트는 종료됐다.
- 파일 해시로 수정 사본과 Phase 8.11 기준 매니페스트가 각각 감사 기준과 일치함을 재확인했다. 동결 릴리스, 원본 데이터와 기존 승인 원장은 수정하지 않았다.

[실행 상태 및 요청 기록](evidence/real_live/progress.json) · [Trace](evidence/real_live/downloads/Q10/trace.json) · [화면](evidence/real_live/Q10.png) · [종료 증거](evidence/real_live/outcome.json) · [신규 승인 범위](evidence/real_live/authorization.json)

## 후속 판단

Q10 실제 GPT LIVE는 `FAIL`, 추가 API 재시험은 `NOT_RUN`, 제출 준비는 `NOT_READY`다. 지정 질문에 대한 자연어 의도·지표·조건 해석 실패를 로컬에서 재현하고 수정 범위를 확인해야 한다. 사용자가 조건으로 지정한 성공이 발생하지 않았으므로 Phase 8.11 통합을 승인하거나 통합 완료로 표시하지 않는다. 기존 독립 QA에서 검토한 수정 6개 파일과 계약은 [기존 변경 내역](../q10_contract_fix/CONTRACT_CHANGESET.md)에 보존돼 있다. 추가 유료 호출은 별도 승인과 안전한 범위 확인이 필요하다.
