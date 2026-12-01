# ECOJEJU-AGENT Phase 8.16 — 보안 회귀 검증 보고서 (SECURITY REGRESSION)

## 1. 개요 및 보안 방침

Phase 8.16에서는 질문 해석기(`metrics.py`)의 최소 수정이 기존에 확립된 보안 계약을 훼손하지 않았는지 전방위적으로 검증하였다.

---

## 2. 주요 보안 항목별 회귀 검증 결과

### 2.1 Security Major 1 & 2 방어
- **LIVE 작업 스레드의 제한적 승인**:
  - `evaluation_environment` 및 `local_environment`를 통해 유료 API 호출 권한은 오직 사용자가 명시적으로 활성화한 세션의 스레드에서만 일시 부여됨.
  - 미승인 상태에서 LIVE 제출 시 즉시 차단 (`UNAPPROVED_LIVE_LEAK` 0건).
- **타임아웃 및 스레드 자원 격리**:
  - 소켓 10초, HTTP 응답 12초, 질문 전체 45초의 엄격한 데드라인이 유지됨.
  - 14.5초 지연 응답 도착 시 원장에 오염되지 않고 `HALTED` 상태 유지.

### 2.2 비밀키 및 민감 정보 비노출
- `.env.local` 파일 읽기 시도 시 감사 훅(`sys.addaudithook`)에 의해 즉시 `PermissionError` 차단.
- 모든 생성 산출물, Wirelog, 서버 로그, 브라우저 다운로드 5종에 대해 비밀키 패턴(`sk-proj-*`, `sk-*`, `Bearer *`) 정규식 전수 스캔 수행 -> **노출 0건**.

### 2.3 네트워크 정책
- 오프라인 및 모의 환경에서 외부 인터넷 통신 시도 시 `RuntimeError('P816_FIXTURE_NETWORK_DENIED')` 차단.
- 실제 OpenAI 유료 API 호출: **0건** (`actual_paid_openai_api_requests: 0`).

### 2.4 패키지 파일셋 및 무결성 검증
- 금지된 파일(`.git`, `.venv`, `__pycache__`, `.env*`, `.key` 등)이 패키지 내부에 전혀 포함되지 않음.
- 정적 배포 검사기 `verify_release.py`에 의한 66개 단위 테스트 전원 통과:
  - Normal 모드: 66/66 PASSED
  - Optimized 모드 (`python -O`): 66/66 PASSED
- `PACKAGE_MANIFEST.json`, `RELEASE_ANCHOR.json`, `DELIVERY_MANIFEST.json` 간 SHA-256 해시 100% 일치.

---

## 3. 결론

- **`SECURITY_REGRESSION` 판정**: **`PASS`**
- 기존 확립된 보안 방어선 및 제약 조건이 어떠한 완화나 누수 없이 유지됨.
