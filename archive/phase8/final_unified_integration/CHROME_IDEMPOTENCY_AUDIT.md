# CHROME_IDEMPOTENCY_AUDIT.md

## 개요
- **문서 버전:** 1.0.0
- **테스트 일시:** 2026-11-19
- **검증 환경:** macOS (Darwin 24.6.0), Python 3.14, Chrome 브라우저 (Playwright 제어, Chrome 157.0.8103.79)
- **대상 패키지:** `EcoJeju_Agent_Candidate_B_payload.zip` (SHA-256: `9fb5843d87d7f6ae3967abd5f3a095a99a6c7d5e3b7cf7b386c14c78840992cb`)
- **실행 포트:** 59329
- **테스트 스크립트:** `run_chrome_q10_question_regression.py`
- **증적 파일:**
  - [chrome_q10_question_regression.json](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_unified_integration/evidence/chrome_q10_question_regression.json)
  - [chrome_q10_mock_events.jsonl](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_unified_integration/evidence/chrome_q10_mock_events.jsonl)
  - [chrome_q10_regression_server.log](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_unified_integration/evidence/chrome_q10_regression_server.log)

---

## 1. 멱등성 및 중복 제출 방지 아키텍처

통합 비진단 패키지(`EcoJeju_Agent_Candidate_B`)의 서비스 계층([phase3p/service.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_unified_integration/workcopy/payload/EcoJeju_Agent_Candidate_B/phase3p/service.py))은 Phase 8.10에서 독립 QA를 통과한 4단계 멱등성 보호 계층을 완벽히 유지하고 있습니다:

1. **클라이언트 UI 비활성화 / 잠금 계층:**
   - 질의 제출 버튼 클릭 시 즉시 비활성화(`disabled`) 및 로딩 인디케이터 표시
   - 세션 상태(`st.session_state`) 내 `running_submission_id` 등록
2. **서비스 세션 인플라이트 락(In-flight Lock):**
   - 동일 사용자/세션에서 실행 중인 작업이 존재할 때 수신된 추가 제출을 즉시 차단
   - 에러 코드: `PREVIEW_DUPLICATE_SUBMISSION` 반환
3. **서버 측 멱등성 레지스트리 (SQLite 원장 & 메모리 캐시):**
   - 질의 정규화 해시 및 세션 ID 기반 중복 검증
   - 인플라이트 질의에 대한 중복 LIVE 비용 예약 방지 (`paid_reservations: 0`)
4. **완료 후 재실행 분리:**
   - 이전 작업이 완전히 `COMPLETED`된 이후 사용자가 의도적으로 동일 질의를 재제출하는 것은 정상 허용 (신규 execution_id 부여)

---

## 2. Chrome 브라우저 실제 UI 테스트 결과

### A. 더블클릭 및 3회 연속 클릭(Triple-Click) 스트레스 테스트
Q10 자연어 질의(`한림읍 재활용 수거함 수량 합계는 몇 개인가?`)에 대해 실제 Chrome 브라우저에서 버튼 연속 클릭을 인가하여 검증하였습니다.

| 테스트 항목 | 모드 | 전송 클릭 수 | 신뢰 클릭 감지 | 논리 실행 수 | 중복 차단 코드 | 유료 비용 예약 | 결과 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Q10_A 더블클릭** | MOCK_LIVE | 2회 | 1회 수락 / 1회 차단 | **1회** | `PREVIEW_DUPLICATE_SUBMISSION` | **0건** | **PASS** |
| **Q10_A 3회 클릭** | MOCK_LIVE | 3회 | 1회 수락 / 2회 차단 | **1회** | `PREVIEW_DUPLICATE_SUBMISSION` | **0건** | **PASS** |
| **Q10_A 단일클릭** | OFFLINE | 1회 | 1회 | **1회** | 해당 없음 | **0건** | **PASS** |
| **Q10_A 합성 LIVE** | LOCAL_SYNTHETIC | 1회 | 1회 | **1회** | 해당 없음 | **0건** | **PASS** |

### B. MOCK_LIVE Provider Mock 호출 추적
- `mock_provider_requests`: 3회 (정상적인 Tool Calling 절차에 따른 multi-turn 모의 요청)
  1. `interpret_question` / initial prompt
  2. `call_tool(cleanhouse_quantity, region="한림읍")`
  3. `finalize_response`
- **검증 결과:**
  - 중복 질의에 의한 Provider 중복 호출: **0회**
  - 중복 비용 예약(`paid_reservations`): **0건**
  - 실제 유료 OpenAI API 호출(`actual_paid_openai_api_requests`): **0건**

---

## 3. UI 상태 안정성 및 지연 응답 격리

1. **Streamlit 재실행(Rerun) 안정성:**
   - 백엔드 작업 진행 중 Streamlit 세션 재실행 이벤트 발생 시에도 백그라운드 스레드의 원장 상태 손상 없음
   - 작업 완료 시 올바른 5종 다운로드 파일 렌더링
2. **세션 간 격리(Session Isolation):**
   - 브라우저 컨텍스트 간(Session A vs Session B) 독립된 `session_id` 발급 및 실행 격리 확인
   - Session A의 질의 실행이 Session B의 상태나 예산에 영향을 주지 않음
3. **완료 후 동일 질문 재제출 허용:**
   - 질의 완료 후 동일한 `"한림읍 재활용 수거함 수량 합계는 몇 개인가?"`를 다시 제출했을 때 정상적으로 새 `execution_id`를 발급하고 188개 계산 완료
4. **비진단 환경 무결성:**
   - 비진단 릴리스에 진단용 저널(`_phase86_diag`, `ECOJEJU_DIAGNOSTIC_JOURNAL`) 미포함
   - 불필요한 디버그 로그 및 비밀 키 노출 없음

---

## 4. 최종 결론

Chrome 브라우저를 통한 중복 제출 및 멱등성 테스트 결과, **중복 실행 0건, 중복 비용 예약 0건, 실제 API 호출 0건**을 완벽히 달성하였으며, Phase 8.10 및 Phase 8.11의 모든 멱등성 계약이 온전히 유지됨을 확인하였습니다.

- **CHROME_IDEMPOTENCY 판정:** **PASS**
