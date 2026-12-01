# Phase 8.7 UI·브라우저 스모크 보고서 (`BROWSER_SMOKE_REPORT.md`)

- **검사 대상**: [EcoJeju_Agent_Candidate_B_2_3_diag.zip](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q09_diagnostic_candidate/submission/EcoJeju_Agent_Candidate_B_2_3_diag.zip)
- **실행 도구**: [run_browser_and_apptest_qa.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q09_diagnostic_candidate/tools/run_browser_and_apptest_qa.py)
- **요구사항 준수**: Streamlit `AppTest` 결과([apptest_qa.json](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q09_diagnostic_candidate/evidence/apptest_qa.json))와 실제 Chrome 브라우저 결과([browser_smoke_qa.json](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q09_diagnostic_candidate/evidence/browser_smoke_qa.json))를 엄격히 분리 보고한다.

---

## 1. 실제 Chrome 브라우저 스모크 (`Playwright Chromium 1440x900`, 포트 `8699`)

정식 배포 런처 `launch_product.py`를 통해 격리된 새 `HOME`/`TMPDIR` 및 `venv_candidate_b` 환경에서 `Candidate_B_2_3_diag`를 기동·재기동하고, `ECOJEJU_DIAGNOSTIC_JOURNAL`을 전달해 실제 UI 진단 기록까지 확인했다.

| 항목 | 실측 결과 | 판정 |
| --- | --- | --- |
| **청정 설치 & 재기동** | 최초 부팅 `14.61초`, 재기동 `0.51초` (`health=200`), 프로필 `Candidate_B_2_3_diag`, 초기 사이드바 `Candidate B.2.3-diag · 기본 OFFLINE` | **PASS** |
| **`OFFLINE` 스모크 (`Q08`->`Q09`->`Q11` + `Q03`, `Q04`)** | `Q08`: `COMPLETED` (`3,753개`, `1,294행`, `26개`)<br>`Q09`: `COMPLETED` (`2,603개`, `1,294행`, `26개`)<br>`Q11`: `COMPLETED` (제주시 `483,966명`, `43행`)<br>`Q03`: `LIMITED`, `Q04`: `UNSUPPORTED` | **PASS** |
| **질문 수정 편집 취소** | `edit_cancel_preserved: true` (`Q04` 직전 결과 유지) | **PASS** |
| **`MOCK_LIVE` 스모크 (`Q08`->`Q09`->`Q11`)** | `M_Q08`: `COMPLETED` (`3,753`), `M_Q09`: `COMPLETED` (`2,603`), `M_Q11`: `COMPLETED` (`43행`, `483,966명`) | **PASS** |
| **5종 다운로드 검증** | `analysis.csv` (`utf8_bom=true`, `csv_formula_safe=true`), `maintenance.csv`, `plan.json`, `trace.json`, `summary.md` 전 케이스 저장 | **PASS** |
| **미승인 `GPT LIVE` UI 차단** | 활성 승인 없이 `GPT LIVE · 유료 API` 실행 시 `먼저 사이드바의 Live 사용량 설정에서 한도를 확인하고 유료 사용을 활성화해 주세요.` 경고 표시 및 차단 | **PASS** |
| **실 UI 진단 저널 생성 확인** | `chrome_journal.exists: true`, `mode: 0o600`, **`376`개 이벤트**, **`9`개 `run_id`**, **`15`개 단계**(`QUESTION_RECEIVED`..`RESULT_FIRST_BUILD`/`RESULT_FIRST_RENDER`/`TRACE_GENERATION`/`DOWNLOAD_GENERATION`/`UI_STATE_COMMIT`/`UI_FINAL` `PUBLISHED` 8건 + 미승인 차단 `NOT_PUBLISHED` 1건) | **PASS** |
| **브라우저 오류** | `console_errors: 0`, `page_errors: 0` | **PASS** |

---

## 2. Streamlit `AppTest` 분리 검증 (`streamlit.testing.v1.AppTest`)

실제 배포 ZIP에서 추출한 `EcoJeju_Agent_Candidate_B/phase3p/product_app.py`를 대상으로 `ECOJEJU_PRODUCT_TEST_ONLY=true` + `ECOJEJU_DIAGNOSTIC_JOURNAL` 환경에서 별도 실행했다 (`returncode: 0`).

- `apptest_exception: false`
- `OFFLINE Q09` (`2,603` 확인), `MOCK_LIVE Q08 -> Q09 -> Q11` (`3,753` -> `2,603` -> `483,966` 확인)
- 다운로드 버튼 `5`개(`download_buttons_count: 5`) 렌더링 확인
- AppTest 저널: `mode: 0o600`, `163`개 이벤트, `15`개 단계, `ui_finals: ['PUBLISHED', 'PUBLISHED', 'PUBLISHED', 'PUBLISHED']`
