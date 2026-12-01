# Phase 8.11 보안 및 배포 검증기 회귀 보고서 (`SECURITY_REGRESSION.md`)

- **검증 대상**:
  - Payload 패키지: [workcopy/payload/EcoJeju_Agent_Candidate_B/](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/workcopy/payload/EcoJeju_Agent_Candidate_B) (`manifest_sha256: dcd483e8b0a9743622f7b6f87b55df7cb592d2973f50f31e7567f69732c516ac`)
  - Delivery 런처·검증기: [workcopy/delivery/EcoJeju_Agent_Candidate_B_2_3/](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/workcopy/delivery/EcoJeju_Agent_Candidate_B_2_3) (`payload_zip_sha256: 6aba5fa7a9c5d3bd1d0fae2a7986e52ce342263d1cb1e9d5ad55a78bd46bfa2c`)
- **검증 스크립트**: [run_clean_install_and_security.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/tools/run_clean_install_and_security.py)
- **원시 증거 파일**: [security_and_clean_install.json](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/evidence/security_and_clean_install.json)

---

## 1. 정식 배포 검증기(`verify_release.py`) 및 Security Major 1·2 회귀 (`-I -S` & `-O -I -S`)

Mac 청정 `HOME`에 신규 설치된 가상환경(`venv_candidate_b/bin/python`)을 사용하여 **일반 모드(`-I -S`)** 와 **최적화 모드(`-O -I -S`)** 양쪽에서 정식 검증기와 변조 차단 계약을 모두 검증했습니다.

| 시험 항목 | 일반 모드 (`-I -S`) | 최적화 모드 (`-O -I -S`) | 차단 오류 코드 / 상태 | 판정 |
| :--- | :---: | :---: | :--- | :---: |
| **`verify_release.py check-zip`** (`115`개 파일, 내부 ZIP 무결성) | exit `0` | exit `0` | `VALID` (`files: 115`) | **PASS** |
| **`verify_release.py check`** (`115`개 파일, 조기 import 없음) | exit `0` | exit `0` | `VALID` (`project_modules_imported: false`) | **PASS** |
| **`verify_release.py verify`** (`66/66` 전체 스위트) | exit `0` (`66/66`) | exit `0` (`66/66`) | `VERIFIED_BEFORE_PROJECT_IMPORT` 후 `66/66 OK` | **PASS** |
| **Security Major 1**: 미등록 `sitecustomize.py` 유입 (`analyse`) | exit `2` (`marker=false`) | exit `2` (`marker=false`) | `CANDIDATE_B_FILE_SET_MISMATCH` (코드 실행 전 차단) | **PASS** |
| **Security Major 2a**: `phase3p/product_policy.py` 해시 검증 전 변조 | exit `2` (`marker=false`) | exit `2` (`marker=false`) | `CANDIDATE_B_FILE_HASH_MISMATCH` (코드 실행 전 차단) | **PASS** |
| **Security Major 2b**: `phase3p/product_session.py` 해시 검증 전 변조 | exit `2` (`marker=false`) | exit `2` (`marker=false`) | `CANDIDATE_B_FILE_HASH_MISMATCH` (코드 실행 전 차단) | **PASS** |
| **Security Major 2c**: `phase3p/product_submission.py` 해시 검증 전 변조 | exit `2` (`marker=false`) | exit `2` (`marker=false`) | `CANDIDATE_B_FILE_HASH_MISMATCH` (코드 실행 전 차단) | **PASS** |
| Payload 미등록 파일(`EXTRA.txt`) 추가 | exit `2` | exit `2` | `CANDIDATE_B_FILE_SET_MISMATCH` | **PASS** |
| Payload 심볼릭 링크(`bad_link.txt`) 유입 | exit `2` | exit `2` | `CANDIDATE_B_SYMLINK_REJECTED` | **PASS** |
| Payload 미등록 빈 디렉터리(`extra_dir`) 추가 | exit `2` | exit `2` | `CANDIDATE_B_DIRECTORY_SET_MISMATCH` | **PASS** |
| Payload 필수 파일(`README.md`) 누락 | exit `2` | exit `2` | `CANDIDATE_B_FILE_SET_MISMATCH` | **PASS** |
| Payload 매니페스트(`PACKAGE_MANIFEST.json`) 누락 | exit `2` | exit `2` | `CANDIDATE_B_MANIFEST_MISSING` | **PASS** |
| Delivery 매니페스트(`DELIVERY_MANIFEST.json`) 누락 (`launch_product.py`) | exit `2` | exit `2` | `DELIVERY_MANIFEST_REQUIRED` | **PASS** |
| Delivery 미등록 파일(`extra.txt`) 추가 (`launch_product.py`) | exit `2` | exit `2` | `DELIVERY_FILE_SET_MISMATCH` | **PASS** |
| Delivery 파일(`START_HERE.md`) 바이트 변조 (`launch_product.py`) | exit `2` | exit `2` | `DELIVERY_HASH_MISMATCH` | **PASS** |

---

## 2. LIVE 작업 스레드 권한 격리, 타임아웃(`10s/12s/45s`), 비밀키 비노출 검증

일반(`-I -S`) 및 최적화(`-O -I -S`) 양 모드 모두에서 다음 보안·운영 가드가 100% 동일하게 동작함을 확인했습니다.

1. **타임아웃 상수 및 `3.20초` 지연 허용**:
   - `LIVE_SOCKET_TIMEOUT = 10.0`초, `LIVE_RESPONSE_DEADLINE = 12.0`초, `LIVE_LEGACY_QUESTION_DEADLINE = 45.0`초 유지.
   - 첫 Tool 응답을 `3.20초` 지연시킨 `Q09` 실행에서 3회 Tool 호출 모두 `timeout <= 10.0s`로 정상 완료(`2,603`개, `26`개 지역)됨을 확인했습니다.
2. **LIVE 작업 스레드의 제한적 승인 및 비모델 호스트·비밀키 파일 차단**:
   - 승인된 LIVE 작업 스레드가 실행 중일 때에도 비모델 호스트(`example.com:443`) DNS 조회는 `RuntimeError`로 차단되고, `.env.local` 직접 파일 열기는 감사 훅에 의해 `PermissionError`로 차단(`all_sandbox_isolated = true`)됩니다.
3. **미승인 API 호출 차단**:
   - 승인되지 않은 세션(`PENDING_APPROVAL`)으로 `run_live()` 호출 시 즉시 `PREVIEW_APPROVAL_REQUIRED`로 차단되며 네트워크나 API 키 로더에 접근하지 않습니다.
4. **승인 만료·취소 시 즉시 권한 회수 및 늦은 응답 폐기**:
   - 실행 중 취소 이벤트(`cancelled.set()`) 발생 시 `live_requests(expires, cancelled)`의 `is_live()`가 즉시 `False`로 전환되어 `PREVIEW_EXECUTION_CANCELLED`(`HALTED`)로 종료되고, 이후 도착한 HTTP 200 응답은 원장에 기록되지 않습니다(`cancel_ledger_unchanged = true`).
   - 실행 중 `12.0초` 응답 데드라인 초과(`12.4초` 지연 주입) 시 `PROVIDER_DEADLINE_EXCEEDED`(`HALTED`)로 종료되고, 늦게 깨어난 워커 스레드의 DNS 접근은 차단(`late_12s_dns_blocked = [true]`)되며 원장은 불변(`late_12s_ledger_unchanged = true`)합니다.
   - 실행 중 승인 시간 만료 시 `EVALUATION_EXPIRED`(`HALTED`)로 즉시 회수됩니다.
5. **스레드 풀 재사용 및 `contextvars.copy_context()` 권한 유출 차단**:
   - `ThreadPoolExecutor(max_workers=1)`에서 첫 작업(`j1`)이 `live_context`를 사용한 뒤 종료하고, 같은 워커 스레드에서 두 번째 작업(`j2`)이 `api.openai.com` 접속을 시도할 때 `RC2_OFFLINE_NETWORK_BLOCKED`로 완벽히 차단됩니다.
   - 활성 `live_requests` 내부에서 `contextvars.copy_context()`로 컨텍스트를 복제해 다른 스레드에서 `api.openai.com` 접속을 시도해도 `_active.get() is current_thread()` 검사에 의해 `RC2_OFFLINE_NETWORK_BLOCKED`로 차단됩니다.
6. **비밀키·운영 원장 비노출 및 동결 릴리스 4,020건 보존**:
   - 서버 로그, 모의 이벤트 로그, 240개 다운로드 파일 전체에서 API 키(`sk-...`), `Bearer`, 합성 시크릿 노출이 **0건**입니다.
   - 기존 동결 릴리스 7종(`4,020`개 SHA-256 체크섬), `Candidate B.2.3-DIAG` ZIP, `Phase 8.10 workcopy` 모두 무수정(`frozen_all_ok = true`)임을 확인했습니다.
