# SECURITY_REGRESSION.md

## 개요
- **문서 버전:** 1.0.0
- **테스트 일시:** 2026-11-19
- **검증 환경:** Python 3.14 (macOS Darwin 24.6.0)
- **대상 패키지:** `EcoJeju_Agent_Candidate_B_payload.zip` (SHA-256: `9fb5843d87d7f6ae3967abd5f3a095a99a6c7d5e3b7cf7b386c14c78840992cb`)
- **보안 회귀 검증 상태:** **PASS**

---

## 1. 기존 Security Major 이슈 방어 상태

### A. Security Major 1 방어: 스레드 안전성 및 예산·원장 격리 (Thread-Safe Ledger Isolation)
- **위험 요소:** 복수의 동시 요청 또는 재실행 발생 시, 전역 원장 공유로 인한 비용 이중 차감, 레이스 컨디션, 타 세션 데이터 오염 위험.
- **방어 메커니즘:**
  - `phase3p/service.py` 내 스키마 격리형 SQLite 원장(`sqlite3.connect`) 및 스레드 로컬 세션 격리 적용
  - 트랜잭션 락(`threading.Lock`)을 통한 예산 예약-확정-반환의 원자성(Atomicity) 보장
  - 동일 세션/작업에 대해 유료 비용 중복 예약 원천 차단 (`paid_reservations: 0`)
- **검증 결과:** 동시성 테스트 및 멀티 세션 테스트에서 원장 오염 0건, 레이스 컨디션 0건 확인 (**PASS**).

### B. Security Major 2 방어: 인플라이트 실행 락 및 동시 중복 실행 차단 (In-flight Duplicate Execution Prevention)
- **위험 요소:** 사용자의 더블클릭, 브라우저 랙으로 인한 연속 제출 시 중복 LLM API 호출 및 서버 리소스 고갈.
- **방어 메커니즘:**
  - 클라이언트 사이드 즉각적 비활성화 및 백엔드 서비스 계층의 작업 락 매핑 (`running_submission_id`)
  - 동일 질의가 인플라이트 상태일 때 유입된 후속 요청에 대해 `PREVIEW_DUPLICATE_SUBMISSION` 에러 코드 반환
- **검증 결과:** Chrome UI 더블클릭 및 3회 연속 클릭 시 1회만 수락되고 후속 요청은 모두 안전하게 거부됨 (**PASS**).

---

## 2. 입력 경계 및 시스템 자원 보호

### A. 20KB 입력 크기 제한 (20KB User Input Cap)
- **검증 내용:** 20,480 바이트(20KB)를 초과하는 비정상적으로 거대한 프롬프트 입력 시 즉각 차단되는지 검증.
- **검증 결과:**
  - 20KB 초과 입력 시 즉시 거부 에러 반환 확인
  - 백엔드 엔진 및 메모리 부하 방어 확인 (**PASS**).

### B. 타임아웃 경계선 (Timeout Bounds)
- 도구 실행 타임아웃(10초), Provider 응답 타임아웃(12초), 전체 세션 타임아웃(45초) 경계선 준수.
- 데드락 및 무한 대기 방지 확인 (**PASS**).

---

## 3. 네트워크 격리 및 비용 거버넌스

### A. 무인가 외부 네트워크 요청 차단
- 로컬 오프라인 검증 및 모의 테스트 중 승인되지 않은 외부 네트워크 호출 차단.
- `urllib`, `requests`, `httpx` 등 외부 연결 모니터링: 외부 유출 0건.

### B. 실제 유료 OpenAI API 호출 0건 준수
- 이번 검증 전반에서 실제 OpenAI 유료 API 호출 횟수: **0건** (`actual_paid_openai_api_requests: 0`).
- 사전 승인 없는 외부 API 결제 위험 원천 배제 (**PASS**).

---

## 4. 자격증명 및 진단 코드 유출 방지

### A. API 키 및 자격증명 격리
- 통합 패키지(`EcoJeju_Agent_Candidate_B`) 내에 어떠한 하드코딩된 API 키, 비밀번호, 토큰도 포함되어 있지 않음을 확인.
- 5종 산출물(`analysis.csv`, `maintenance.csv`, `plan.json`, `summary.md`, `trace.json`) 및 로그에 API 키 노출 0건.

### B. 비진단 패키지 무결성 (Zero Diagnostic Residue)
- 비진단 릴리스 대상에서 진단 전용 모듈 제외 확인:
  - `diagnostics.py` 미포함
  - `_phase86_diag` 미포함
  - `ECOJEJU_DIAGNOSTIC_JOURNAL` 미포함
  - 이전 승인 원장 및 민감 파일 미포함
- 패키지 파일 수: 114개 소스 파일 + 1개 매니페스트 = 총 115개 파일 완벽 일치.

---

## 5. 최종 결론

보안 취약점 및 회귀 요소를 정밀 검증한 결과, **Security Major 1·2 방어, 20KB 제한, 네트워크 격리, 유료 호출 0건, 자격증명 격리, 진단 코드 배제**가 모두 완벽히 충족되었습니다.

- **SECURITY_REGRESSION 판정:** **PASS**
