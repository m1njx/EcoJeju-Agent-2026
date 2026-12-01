# Phase 8.11 Mac 청정 HOME 및 신규 가상환경 설치 검증 보고서 (`CLEAN_INSTALL_REPORT.md`)

- **검증 대상 런처 디렉터리**: [workcopy/delivery/EcoJeju_Agent_Candidate_B_2_3/](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/workcopy/delivery/EcoJeju_Agent_Candidate_B_2_3)
- **검증 스크립트**: [run_clean_install_and_security.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/tools/run_clean_install_and_security.py)
- **원시 증거 파일**:
  - [clean_install.json](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/evidence/clean_install.json)
  - [clean_install_launch.log](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/evidence/clean_install_launch.log)
  - [clean_install_restart.log](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/evidence/clean_install_restart.log)

---

## 1. 청정 설치 및 재기동 검증 절차

기존 사용자 홈 디렉터리(`~/.config`, `~/Library/Application Support/EcoJeju`, 기존 `.venv`)와 완전히 분리된 일회용 임시 프로필 디렉터리(`HOME=/private/var/folders/.../ecojeju-p811-clean-install-.../profile`)를 생성하고, 공식 배포 런처 `launch_product.py`를 표준 라이브러리 격리 모드(`python -I -S`)로 실행했습니다.

```sh
python3 -I -S launch_product.py --port <PORT> --no-live-api --no-browser
```

1. **Delivery 무결성 및 Anchor 사전 대조**:
   - `launch_product.py`가 `DELIVERY_MANIFEST.json`(7개 항목 크기·SHA-256) 및 `RELEASE_ANCHOR.json`(`zip_bytes = 1,129,245`, `files = 115`, `zip_sha256 = 6aba5fa7...`, `manifest_sha256 = dcd483e8...`)을 표준 라이브러리만으로 검증했습니다.
2. **외부 검증기 `check-zip` 및 `check` 통과**:
   - 프로젝트 모듈 import 전에 `verify_release.py check-zip`으로 `EcoJeju_Agent_Candidate_B_payload.zip`을 검증한 뒤 `~/Library/Application Support/EcoJeju/Product/Candidate_B_2_3/releases/6aba5fa7.../EcoJeju_Agent_Candidate_B`에 압축을 해제하고 `verify_release.py check`를 통과했습니다.
3. **신규 가상환경(`venv_candidate_b`) 생성 및 바이너리 전용 설치**:
   - 청정 프로필 하위에 신규 가상환경(`venv_candidate_b`)을 생성하고 `pip install --only-binary=:all: -r requirements.txt` 및 `pip check`를 통과했습니다 (`No broken requirements found.`).
4. **앱 스테이징 기동 및 헬스체크 통과**:
   - `verify_release.py app`이 읽기 전용 임시 스테이징 사본(`0o444`/`0o555`)을 재검증(`VERIFIED_BEFORE_PROJECT_IMPORT`)한 후 루프백(`127.0.0.1`) Streamlit 서버를 기동하여 `/_stcore/health` HTTP 200(`ok`) 응답을 확인했습니다.

---

## 2. 실측 결과 요약

| 측정 항목 | 결과 | 세부 내용 |
| :--- | :---: | :--- |
| **청정 프로필 최초 설치 및 기동 (`boot_seconds`)** | **`10.64초`** (`PASS`) | `check-zip` → 압축 해제 → `check` → 신규 `venv` 생성·설치 → 스테이징 재검증 → `/_stcore/health` 200 도달 |
| **동일 프로필 2차 재기동 (`restart_seconds`)** | **`0.71초`** (`PASS`) | 설치 마커(`.requirements-...`) 인식 후 즉시 무결성 검증 및 `/_stcore/health` 200 도달 |
| **프로젝트 import 전 무결성 검증 마커** | **`true`** | `VERIFIED_BEFORE_PROJECT_IMPORT`, `files: 115`, `staged_bytes_reverified: true` 확인 |
| **신규 가상환경 `pip check`** | **`returncode = 0`** | `No broken requirements found.` |
| **종료 후 루프백 포트 해제 (`port_released_after_stop`)** | **`true`** | 프로세스 그룹 종료 후 잔여 좀비 워커 및 포트 점유 없음 |
| **무과금 모드 유료 원장 생성 수 (`paid_ledgers_created`)** | **`0`개** | `--no-live-api` 실행 중 `evaluation.sqlite3` 생성 0건, 실제 API 호출 0회 |
