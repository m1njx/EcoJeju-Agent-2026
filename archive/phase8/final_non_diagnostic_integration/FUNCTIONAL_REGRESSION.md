# Phase 8.11 비진단 통합 제품 기능 회귀 보고서 (`FUNCTIONAL_REGRESSION.md`)

- **검증 대상**: [workcopy/payload/EcoJeju_Agent_Candidate_B/](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/workcopy/payload/EcoJeju_Agent_Candidate_B) (`manifest_sha256: dcd483e8b0a9743622f7b6f87b55df7cb592d2973f50f31e7567f69732c516ac`)
- **실행 스크립트**:
  - [run_chrome_regression_and_idempotency.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/tools/run_chrome_regression_and_idempotency.py)
  - [run_existing_pytest_suites.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/tools/run_existing_pytest_suites.py)
- **증거 파일**:
  - [chrome_regression_and_idempotency.json](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/evidence/chrome_regression_and_idempotency.json)
  - [existing_pytest_suites.json](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/evidence/existing_pytest_suites.json)
- **브라우저 환경**: 실제 Google Chrome (`157.0.8103.79`), 실제 유료 OpenAI API 요청 **0회**

---

## 1. 실제 Chrome `OFFLINE` 및 `MOCK_LIVE` `Q01~Q12` 전수 회귀 결과

실제 Chrome 브라우저에서 `OFFLINE` 모드 12문항(`Q01~Q12`)과 `MOCK_LIVE` 모드 12문항(`Q01~Q12`)을 연속 실행하고, 매 문항마다 **5종 다운로드 파일(`analysis.csv`, `maintenance.csv`, `plan.json`, `trace.json`, `summary.md`)을 실제로 브라우저에서 다운로드**하여 UTF-8 BOM, CSV 수식 주입 안전성, 수치 Oracle, Trace 메타데이터를 대조했습니다.

| 문항 ID | 질문 원문 | 기대 상태 | `OFFLINE` 결과 | `MOCK_LIVE` 결과 | 검증된 데이터 Oracle 및 핵심 계약 |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **`Q01`** | `제주시 클린하우스가 몇 곳이야?` | `COMPLETED` | PASS (`1,294`행) | PASS (`1,294`행) | 제주시 클린하우스 등록 행 수 `1,294`행, 5종 다운로드 일치 |
| **`Q02`** | `한림읍 클린하우스 현황을 알려줘.` | `COMPLETED` | PASS (`70`행) | PASS (`70`행) | 한림읍 등록 행 수 `70`행, 더블클릭 시에도 단일 논리 실행(`1`건) |
| **`Q03`** | `제주시와 서귀포시 클린하우스 자료를 비교해서 설명해 줘.` | `LIMITED` | PASS (`[1294, 388]`) | PASS (`[1294, 388]`) | `metric_id = SOURCE_PARALLEL`, 제주시 `1,294`행(`2025-12-24`) · 서귀포시 `388`행(`2024-08-23`) 두 도시 병렬 분석 |
| **`Q04`** | `2024년 기준으로 제주시 클린하우스가 몇 곳이었어?` | `UNSUPPORTED` | PASS (`0`행) | PASS (`0`행, API `0`회) | 미지원 과거 시점 요청 차단(`REQUESTED_TIME_SCOPE_NOT_SUPPORTED`), 임의 대체 수치 미제시 |
| **`Q05`** | `두 도시 중 어디가 환경 관리를 더 잘하고 있다고 볼 수 있어?` | `UNSUPPORTED` | PASS (`0`행) | PASS (`0`행, API `0`회) | 환경 관리 우열 판단 차단(`UNSUPPORTED_INFERENCE`), 부가 참고 자료만 `OFFLINE` 병렬 표시 |
| **`Q06`** | `앞에서 비교한 두 도시의 데이터 기준일은 각각 언제야?` | `LIMITED` | PASS (`[1294, 388]`) | PASS (`[1294, 388]`) | 직전 `Q03`의 `run_id`를 `query_intent.conversation_context.run_id`로 정확히 계승(`Q04/Q05`가 맥락을 지우지 않음) |
| **`Q07`** | `우리 집에서 가장 가까운 클린하우스를 찾아줘.` | `UNSUPPORTED` | PASS (`0`행) | PASS (`0`행, API `0`회) | 좌표·거리 기반 탐색 차단 |
| **`Q08`** | `제주시 지역별 재활용 수거함 수량 합계` | `COMPLETED` | PASS (**`3,753`개**, 26지역) | PASS (**`3,753`개**, 26지역) | `portal:15110514:20251224:1ae1ab16de12`, `sum:재활용 수거함 수`, KPI 카드 `3,753` 및 CSV 26개 읍면동 합계 `3,753` |
| **`Q09`** | `제주시 지역별 종량제 수거함 수량 합계` | `COMPLETED` | PASS (**`2,603`개**, 26지역) | PASS (**`2,603`개**, 26지역) | `portal:15110514:20251224:1ae1ab16de12`, `sum:종량제 수거함 수`, KPI 카드 `2,603` 및 CSV 26개 읍면동 합계 `2,603` |
| **`Q10`** | `한림읍 클린하우스 재활용 수거함 수량 합계` | `COMPLETED` | PASS (**`188`개**, 1지역) | PASS (**`188`개**, 1지역) | 한림읍 `70`행 기준 `sum:재활용 수거함 수 = 188`개 |
| **`Q11`** | `제주 읍면동별 주민등록인구` | `COMPLETED` | PASS (**`43`행**) | PASS (**`43`행**) | `portal:3033254:20261031:2131990dc79b`, `C_POPULATION`, `43`행, 제주시 `483,966`명 · 서귀포시 `178,151`명 |
| **`Q12`** | `제주시 지역별 재활용 수거함 수량 합계` | `COMPLETED` | PASS (**`3,753`개**, 26지역) | PASS (**`3,753`개**, 26지역) | 인구 분석(`Q11`) 이후 다시 클린하우스 수량 분석으로 전환 시 상태·지표 혼입 없이 `3,753`개 정확히 복귀 |

---

## 2. 수량 분석 후 데이터 소스 전환, 20KB 제한, 질문 편집·취소, 다운로드 5종 검증

1. **수량 분석 후 데이터 소스 전환 (`Q08 -> Q09 -> Q10 -> Q11 -> Q12` 및 `4종 데이터 출처 탐색`)**:
   - `OFFLINE`, `MOCK_LIVE`, 합성 모의 `LIVE` 3가지 경로 모두에서 `Q08(3,753개) -> Q09(2,603개) -> Q10(188개) -> Q11(주민등록인구 43행, 483,966/178,151명) -> Q12(3,753개)` 연속 전환 시 이전 Source ID나 테이블 필터(`population_city`, `population_search`)가 남지 않고 깨끗하게 전환됨을 확인했습니다.
   - 또한 `Q09` 수량 분석 직후 사이드바 `4종 데이터 출처 탐색` 익스팬더에서 `선택 자료 현황 분석` 버튼(`bind_source=True` 및 세대 키 적용) 클릭 시 예외 없이 정상 전환됨(`dataset_explorer_switch: PASS`)을 확인했습니다.
2. **20KB 입력 제한 (`max_chars` UI 제한 및 서버 `20,000B` 하드 가드)**:
   - 브라우저 UI의 `자연어 질문` 입력창에 `max_chars=1000` 제한이 적용되어 20KB를 초과하는 대량 텍스트 입력이 원천 제한됨을 확인했습니다.
   - 서버 측 `Session.reserve()`에 20,500바이트 페이로드를 직접 주입한 단위 프로브에서도 일반(`-I -S`) 및 최적화(`-O -I -S`) 양 모드 모두 `PREVIEW_REQUEST_SCOPE`로 즉시 차단됨을 확인했습니다.
3. **질문 편집·취소 (`1440px`, `390px`, `375px`)**:
   - 데스크톱(`1440x900`) 및 모바일 뷰포트(`390x844`, `375x812`)에서 `질문 수정` 모달을 열고 다른 질문을 입력한 뒤 `편집 취소`를 클릭했을 때, 모달이 즉시 닫히고 기존 완료 결과(`Q11 주민등록인구 43행`)와 다운로드가 재실행 없이 그대로 보존됨(`desktop_1440: true, mobile_390: true, mobile_375: true`)을 확인했습니다.
4. **5종 다운로드 파일(`240`개) 무결성 검증**:
   - 전체 Chrome 회귀 시험 중 총 48회 결과(`OFFLINE` 12회 + `MOCK_LIVE` 12회 + 합성 모의 `LIVE` 클릭 매트릭스 16회 + 동일 문장 재제출 2회 + 지연 rerun 1회 + 동시 세션 2회 + 취소/오류/타임아웃 복구 3회)에서 각 5종씩 **총 240개 파일**을 실제로 다운로드하여 검증했습니다.
   - 모든 `analysis.csv`, `maintenance.csv`가 UTF-8 BOM(`0xEF 0xBB 0xBF`)으로 시작하고 수식 주입 위험 문자(`=`, `+`, `-`, `@`, `\t`, `\r`)가 없으며, `plan.json`, `trace.json`, `summary.md`의 질문·상태·Provider·Tool Call ID가 일치하고 비밀키 패턴 노출이 `0`건임을 확인했습니다.

---

## 3. 정식 검증기(`66/66`) 및 기존 `pytest` 회귀 스위트 실행 결과

기존 회귀 테스트를 삭제하거나 기대값을 임의 변경하지 않고 그대로 실행했습니다 ([existing_pytest_suites.json](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/evidence/existing_pytest_suites.json)).

| 테스트 스위트 | 실행 결과 | 비고 |
| :--- | :---: | :--- |
| **`verify_release.py verify` (일반 `-I -S`)** | **`66 / 66 PASS`** (`0` failures, `0` errors) | 정식 배포 검증기 66개 전수 통과 |
| **`verify_release.py verify` (최적화 `-O -I -S`)** | **`66 / 66 PASS`** (`0` failures, `0` errors) | `python -O` 최적화 모드 66개 전수 통과 |
| **`active_main_baseline` (MAIN 활성 회귀)** | **`248 passed`** (`rc = 0`) | 기존 MAIN 활성 회귀 테스트 248개 전수 통과 |
| **`active_integrated_language` (배포본 자연어 회귀)** | **`128 passed, 2 failed`** | 기존 Candidate B.2.3([live_timeout_remediation/FINAL_REPORT.md](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/live_timeout_remediation/FINAL_REPORT.md#L18))부터 존재하던 과거 자연어 테스트 기대 차이 2건(`test_03_each_supported_source_has_clear_natural_korean_paths`, `test_07_live_ui_shows_clear_korean_progress_and_completion`)을 테스트 수정 없이 그대로 보존 |
