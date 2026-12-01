# Phase 8.7 보안 회귀 및 포렌식 진단 감사 보고서 (`SECURITY_REGRESSION_REPORT.md`)

- **검사 대상**: [EcoJeju_Agent_Candidate_B_2_3_diag.zip](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q09_diagnostic_candidate/submission/EcoJeju_Agent_Candidate_B_2_3_diag.zip)
- **검증 스크립트·원시 근거**:
  - [verify_diagnostic_release.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q09_diagnostic_candidate/tools/verify_diagnostic_release.py) -> [security_and_forensics_qa.json](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q09_diagnostic_candidate/evidence/security_and_forensics_qa.json)
- **실행 한계**: 격리된 임시 환경과 합성 승인 원장·모의 HTTP만 사용했으며, 실제 OpenAI API(`0회`), 기존 `.env.local`·원본 `approvals.sqlite3`, Windows 실기기(`DEFERRED_BY_USER`)는 실행하지 않았다.
- **자체 보안·회귀 판정**: **`PASS` (Gemini 독립 보안 감사 `PENDING_REVIEW` 대기 중)**

---

## 1. 정식 배포 검증기 및 기존 보안 Major 1/2 회귀 (정상 `-I -S` & `-O -I -S`)

| 검사 항목 | 정상 모드 (`-I -S`) | 최적화 모드 (`-O -I -S`) | 실측 결과 |
| --- | --- | --- | --- |
| `verify_release.py check-zip` | `rc=0` | `rc=0` | `files=115`, `zip_sha256` & `manifest_sha256` 일치 |
| `verify_release.py check` | `rc=0` | `rc=0` | `files=115`, `project_modules_imported: false` |
| `verify_release.py verify` | **`66/66 OK` (`118.056s`)** | **`66/66 OK` (`147.462s`)** | `VERIFIED_BEFORE_PROJECT_IMPORT`, `staged_bytes_reverified: true`, `actual_api_calls: 0` |
| **MAJOR-1** 미등록 `.py` 모듈 삽입 후 `analyse` | `rc=2`, `marker=false` | `rc=2`, `marker=false` | `CANDIDATE_B_FILE_SET_MISMATCH` |
| **MAJOR-2** `product_policy.py` 변조 (pre-hash import) | `rc=2`, `marker=false` | `rc=2`, `marker=false` | `CANDIDATE_B_FILE_HASH_MISMATCH` |
| **MAJOR-2** `diagnostics.py` 변조 (pre-hash import) | `rc=2`, `marker=false` | `rc=2`, `marker=false` | `CANDIDATE_B_FILE_HASH_MISMATCH` |
| `DELIVERY_MANIFEST.json` 누락 후 `launch_product.py` | `rc=2` | `rc=2` | `DELIVERY_MANIFEST_REQUIRED` |
| Payload 내 symlink 삽입 후 `check` | `rc=2` | `rc=2` | `CANDIDATE_B_SYMLINK_REJECTED` |
| `RELEASE_ANCHOR.json` `zip_bytes` 불일치 후 `launch_product.py` | `rc=2` | `rc=2` | `DELIVERY_HASH_MISMATCH` |

---

## 2. 진단 로깅 경로·비밀정보 비노출·완료 포렌식·오류 비은폐 검증

| 검증 시나리오 | 정상 / `-O` 실측 결과 | 확인된 포렌식 & 보안 동작 |
| --- | --- | --- |
| **기본 비활성 (`ECOJEJU_DIAGNOSTIC_JOURNAL` 미설정)** | `default_disabled: true` | `diag.sink is None`, 저널 파일 미생성 |
| **비인가 저널 경로 차단** | 3종 전부 `DIAGNOSTICS_JOURNAL_PATH_INVALID` | 상대 경로(`relative.jsonl`), `.txt` 확장자, 패키지 내부(`inside_pkg.jsonl`) 거부 |
| **A. Q09 단독 (`2,603`, `26`지역)** | `COMPLETED`, `2,603`, `26`지역 | `run_id`, `correlation_id`, `PROVIDER_REQUEST`~`RUN_FINAL` 전 경계 기록 |
| **B/C. Q08 → Q09 → 인구 전환** | Q08 `3,753` -> Q09 `2,603` -> 인구 `43`행 | 질문별 `run_id` 분리, 결과 오염 `0건` |
| **D1. `call_id` 누락 고장 주입** | 상위 `LEGACY_QUANTITY_COMPLETION_INVALID` 그대로 전파 + 재시도 `PREVIEW_SESSION_STOPPED` | 저널에는 **`TOOL_CALL_ID_LINK` -> `AgentError` -> `PROVIDER_CALL_ID_MISSING` (`providers.py:316`)** 및 `SESSION_FINAL -> HALTED` 기록(오류 비은폐 + 하위 원인 특정) |
| **D2. 완료 인자 스키마 오류 고장 주입** | `LEGACY_QUANTITY_COMPLETION_INVALID` 전파 | 저널 **`COMPLETION_RESPONSE_SCHEMA` -> `AgentError` -> `SCHEMA_TYPE` (`providers.py:312`, `contracts.py:42/35`)** 기록 |
| **D3/D4/D5. 타임아웃·비행 중 만료·취소** | `PROVIDER_DEADLINE_EXCEEDED`(`HALTED`), `PREVIEW_APPROVAL_EXPIRED`, `KeyboardInterrupt` | 모두 `HALTED`/`FAILED` 기록 후 늦은 응답 폐기·원장 불변 |
| **D6/D7. 미승인 차단 & 오류 후 OFFLINE 복구** | 미승인 `PREVIEW_APPROVAL_REQUIRED`, 복구 `COMPLETED / 2,603` | 승인 없는 호출 `0건`, OFFLINE 정상 복구 |
| **비밀정보 카나리아 스캔 (`440`개 이벤트)** | **`canary_secret_hits: []` (`0건`)**, `file_mode: 0o600`, `failed_writes: 0` | 합성 API 키(`sk-canary-...`), `CANARY_RAW_MODEL_BODY`, `CANARY_BAD_FINISH`, `CANARY_EXC_SENSITIVE_MSG`, `CANARY_QUESTION_TEXT`, `CANARY_AUTH_TOKEN`, `approval_ref` **단 1건도 저널 미기록** |
