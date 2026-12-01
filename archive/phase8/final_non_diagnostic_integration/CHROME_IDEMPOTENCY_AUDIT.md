# Phase 8.11 실제 Chrome 중복 제출 및 비용 예약 멱등성 감사 보고서 (`CHROME_IDEMPOTENCY_AUDIT.md`)

- **검증 대상**: [workcopy/payload/EcoJeju_Agent_Candidate_B/](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/workcopy/payload/EcoJeju_Agent_Candidate_B) (`manifest_sha256: dcd483e8b0a9743622f7b6f87b55df7cb592d2973f50f31e7567f69732c516ac`)
- **검증 스크립트**: [run_chrome_regression_and_idempotency.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/tools/run_chrome_regression_and_idempotency.py), [run_clean_install_and_security.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/tools/run_clean_install_and_security.py)
- **원시 증거 파일**:
  - [chrome_regression_and_idempotency.json](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/evidence/chrome_regression_and_idempotency.json)
  - [chrome_mock_events.jsonl](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/evidence/chrome_mock_events.jsonl)
  - [security_and_clean_install.json](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/evidence/security_and_clean_install.json)

> [!NOTE]
> 본 검증의 `LIVE` 경로 시험은 외부 네트워크와 `.env.local` 접근을 감사 훅(`sys.addaudithook`)으로 차단한 **무과금 루프백 합성 모의 전송(Synthetic Loopback Fixture)** 에서 실제 제품의 `Submissions` 코디네이터, `Session.begin/reserve/response/finish` SQLite 원장, `EvaluationLedger` 가드를 그대로 구동하여 측정한 결과입니다. 실제 유료 OpenAI API 요청은 **0회**입니다.

---

## 1. 실제 Chrome 단일·빠른 더블클릭·3회 연속 클릭 매트릭스 (`16`회)

실제 Google Chrome(`157.0.8103.79`)에서 DOM `isTrusted` 클릭 리스너(`window.__p811_clicks`)를 부착하고 기본 질문 폼과 `질문 수정` 모달 다이얼로그를 교차하며 단일 클릭(5회), 빠른 더블클릭(`delay=20ms`, 6회), 빠른 3회 연속 클릭(`delay=8ms`, 5회)을 수행했습니다.

| 클릭 그룹 | 시험 횟수 | 실제 브라우저 전달 클릭 수 (`isTrusted`) | 논리적 질문 실행 (`questions_delta`) | 정상 모의 Tool 요청 (`calls_delta`) | 정상 비용 예약 (`reserve_events`) | 중복 논리 실행 | 중복 비용 예약 | 결과 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| **단일 클릭 (`Single`)** | 5 | 5 (`1×5`) | **5** (`1×5`) | **15** (`3×5`) | **15** (`3×5`) | **0** | **0** | **PASS** |
| **빠른 더블클릭 (`Double`)** | 6 | 12 (`2×6`) | **6** (`1×6`) | **18** (`3×6`) | **18** (`3×6`) | **0** | **0** | **PASS** |
| **빠른 3회 클릭 (`Triple`)** | 5 | 15 (`3×5`) | **5** (`1×5`) | **15** (`3×5`) | **15** (`3×5`) | **0** | **0** | **PASS** |
| **합계** | **16** | **32** | **16** | **48** | **48** | **0** | **0** | **PASS** |

- 16회 모든 제출에서 `begin_events = 1`, `questions_delta = 1`, 정상 3단계 Tool Calling(`catalogue -> aggregate/evaluate/production -> finish`)에 해당하는 `calls_delta = 3`, `reserve_events = 3`, `provider_events = 3`이 정확히 기록되었으며, 추가 중복 Provider 실행 및 중복 비용 예약은 **0건**이었습니다.
- 또한 `OFFLINE` 12문항 및 `MOCK_LIVE` 12문항 실행 시에도 더블클릭·3회 클릭을 혼합 적용하여 전 문항에서 `logical_executions = 1`, `paid_reservations = 0`을 확인했습니다.

---

## 2. 필수 멱등성·격리·복구 계약 검증 결과

| 검증 계약 | 실제 Chrome 및 서버 경합 실측 결과 | 판정 |
| :--- | :--- | :---: |
| **1. 동일 제출의 서버 측 멱등성 & 중복 비용 예약 0건** | 64스레드 동시 `Submissions.accept(gen0)` 시 승인 **1건**(63건 차단), 32스레드 동시 `launch()` 시 워커 실행 **1건**, 12스레드 동시 SQLite `Session.begin(submission_id=token)` 시 등록 **1건**(11건 `PREVIEW_DUPLICATE_SUBMISSION` 차단), 완료 후 동일 `submission_id` 재호출 시 `PREVIEW_DUPLICATE_SUBMISSION` 영구 차단(추가 예약 `0`건) | **PASS** |
| **2. 정상적인 Tool Calling의 복수 API 요청 허용** | 단일 `submission_id` 내부의 3단계 Tool Calling(`catalogue -> aggregate/evaluate/production -> finish`)은 모두 정상 예약·수행(`calls_delta = 3`, `Q08 = 3,753`, `Q09 = 2,603`, `Q10 = 188`, `Q11 = 43`행). 단, 동일 시도 내 동일 payload 중복 요청만 `PREVIEW_DUPLICATE_REQUEST`로 차단 | **PASS** |
| **3. 완료 후 의도적인 동일 질문 재제출 허용** | `Q09`(`제주시 지역별 종량제 수거함 수량 합계`) 완료 직후 동일 질문 문장을 다시 제출했을 때 새 세대(`generation`)와 새 서버 ID(`first_attempt_id = a465a581...` vs `second_attempt_id = 3f3e4cfb...`)를 발급받아 정상 실행(`2,603`개)되었으며, 두 실행의 Tool Call ID 집합이 100% 분리(`disjoint_call_ids = true`)됨 | **PASS** |
| **4. 진행 중 재클릭 차단 및 Streamlit rerun 상태 안정성** | `1.25초` 응답 지연(`pause`) 중 더블클릭 제출 시 진행 중 제출 버튼이 비활성화/숨김(`in_flight_submit_disabled_or_hidden = true`)되고 `분석 취소` 버튼이 노출됨. 작업 진행 중 사이드바 `테스트 화면 갱신`을 클릭해 전체 앱 rerun을 강제 발생시켜도 백그라운드 워커가 중단·복제되지 않고 `questions_delta = 1`, `calls_delta = 3`, `3,753`개로 정확히 1회 완료됨 | **PASS** |
| **5. 서로 다른 사용자 세션 간 격리** | 독립된 두 Chrome 브라우저 컨텍스트(`Ctx1`, `Ctx2`)에서 각각 별도 원장(`6dc5d924...`, `dc57b5c4...`)을 활성화하고 동시에 `Ctx1`은 `Q08`(더블클릭), `Ctx2`는 `Q09`(더블클릭)를 제출한 결과, 각 원장에 정확히 `questions_delta = 1, calls_delta = 3`만 기록되고 `Ctx1 = 3,753개`, `Ctx2 = 2,603개`, Tool Call ID 완전 분리(`disjoint_call_ids = true`) 확인 | **PASS** |
| **6. 취소·오류·타임아웃 후 명시적 재시도 복구** | ① 실행 중 `분석 취소` 클릭 시 즉시 `HALTED`(`PREVIEW_EXECUTION_CANCELLED`) 및 이전 결과 미표시 확인 후 새 세션 활성화 → `Q09` 재시도 시 `2,603`개 정상 복구.<br>② 전송 오류 주입 시 `HALTED`(`LEGACY_QUANTITY_COMPLETION_INVALID`) 전환 후 새 세션 활성화 → `Q08` 재시도 시 `3,753`개 정상 복구.<br>③ `14.5초` 응답 지연(>12초 제한) 시 `HALTED`(`PROVIDER_DEADLINE_EXCEEDED`) 전환 후 새 세션 활성화 → `Q11` 재시도 시 `43`행(`483,966`/`178,151`명) 정상 복구 | **PASS** |
| **7. 늦은 응답(Late HTTP 200)의 결과·Trace·원장 혼입 방지** | `Q08`이 `14.5초` 지연으로 12초 제한에서 타임아웃(`HALTED`)된 직후 새 원장을 활성화하여 `Q11`(주민등록인구 `43`행)을 실행하고 완료된 뒤 백그라운드의 구 `Q08` 응답이 도착하도록 대기(3.5초 추가 대기)한 결과, 구 원장의 상태·호출 수·토큰이 불변(`old_ledger_unchanged_after_late_arrival = true`)하고 새 `Q11`의 화면·CSV(`43`행)·Trace·새 원장에 구 응답이 전혀 혼입되지 않음을 확인 | **PASS** |
