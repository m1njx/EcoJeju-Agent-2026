# Q10 완료 검증 계약 충돌 원인 및 조정 보고서 (ROOT_CAUSE_AND_CONTRACT)

**경로:** `phase8/q10_contract_fix/ROOT_CAUSE_AND_CONTRACT.md`  
**상태:** `RECONCILIATION_COMPLETE`  
**대회 데이터 승인 상태:** `GO` (`portal:15110514:20251224:1ae1ab16de12` 고정 원본 1종 한정)  
**외부 유료 API 호출:** 0건 (100% 무과금 로컬 환경 검증)

---

## 1. 문제의 본질 및 4개 레이어 구분

Phase 8.12 실시간 LIVE에서 발생한 Q10(`한림읍 클린하우스 재활용 수거함 수량 합계`) 실패(`LEGACY_QUANTITY_COMPLETION_INVALID`)의 본질은 버그가 아니라, **데이터의 4가지 레이어 간의 개념적 충돌**이었습니다.

### 4개 데이터 레이어의 정의와 실측 수치:
1. **A. `record_count` (분석 대상 데이터 행 수):**
   - 제주시 전체 원본: 1,294행
   - 한림읍 필터 대상: **70행** (`denominator_records = 70`)
   - 용도: 분석 계산의 근거가 된 원본 CSV 행들의 존재 증명 및 분모 확인.
2. **B. `aggregate_value` (실제 도구가 계산한 수량 합계):**
   - 한림읍 재활용 수거함 수량의 정수 합: **188개** (70행의 `재활용 수거함 수` 컬럼 값의 결정론적 SUM)
   - 용도: 사용자의 수량 합계 질의에 대한 수학적·결정론적 계산 결과.
3. **C. `finish_claims` (완료 검증에 사용되는 허용된 증거 참조):**
   - 기존 Candidate B 계약: `payload.record_count = 70` 참조만 허용 (`CLAIM_PATHS`에 `sum` 부재).
   - 조정된 신규 계약: `payload.record_count = 70` (행 수 증거)와 `payload.aggregate_value = 188` (계산 수량 증거) **모두를 허용된 증거 경로로 공존 지원**.
4. **D. 사용자 표시값 (실제 질문에 대한 최종 답변):**
   - `등록 행 수: 70 (source_record) 수량 기록 합계: 188 (recorded_count)`
   - 용도: UI 및 요약 보고서에서 행 수와 계산된 수량을 함께 표시하여 사용자에게 완결된 정답 제공.

---

## 2. 완료 검증 계약의 근본적 조정 내용

### 2.1 기존 계약의 한계
- 기존 계약에서는 `aggregate` 도구의 `finish_claims`가 무조건 행 수인 `record_count`만 참조하도록 제한되어 있었습니다.
- 이로 인해 LLM이 사실(Facts)에 나타난 수량 합계(188)를 응답하고자 클레임을 변형(`value: 188` 또는 `payload.sum`)하면 `verify_claims`가 `UNSUPPORTED_CLAIM` 예외를 던지고 세션이 `HALTED` 처리되는 구조적 취약점이 존재했습니다.

### 2.2 조정된 안전 계약 아키텍처
1. **결정론적 도구 계산값의 안전한 페이로드 노출:**
   - [engine.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_contract_fix/workcopy/payload/EcoJeju_Agent_Candidate_B/phase1p/ecojeju/engine.py#L231-L235)의 `Dataset.aggregate()`가 `sum_column`이 유효할 때 검증된 행들로부터 계산한 정수 합을 `payload['aggregate_value']`로 명시적 노출.
   - 188을 하드코딩하지 않고, 원본 CSV 70개 행을 직접 파싱·합산하여 동적 산출.
2. **엄격한 화이트리스트 클레임 경로 확장:**
   - [validation.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_contract_fix/workcopy/payload/EcoJeju_Agent_Candidate_B/phase2p/ecojeju_agent/validation.py#L48-L50)의 `CLAIM_PATHS`에 `'payload.aggregate_value'`만 추가.
   - 임의의 `payload.sum`이나 미인증 경로는 여전히 `UNSUPPORTED_CLAIM`으로 강력 차단.
3. **완료 증거 참조 다중화 및 동적 바인딩:**
   - [runtime.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_contract_fix/workcopy/payload/EcoJeju_Agent_Candidate_B/phase2p/ecojeju_agent/runtime.py#L191-L198)에서 `last['finish_claims']`에 행 수 참조(`record_count`)와 수량 참조(`aggregate_value`)를 모두 제공.
   - 모델이 행 수(70)를 클레임해도 합법(Scenario 6 PASS), 수량 합계(188)를 클레임해도 합법(Scenario 7 PASS).
   - 모델이 선택한 클레임 경로에 따라 `execution_evidence['finish']['reference']`가 동적으로 연동되어 `completion.py`의 검증을 완전 통과.
4. **도구 지침 및 스키마 명확화:**
   - [providers.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_contract_fix/workcopy/payload/EcoJeju_Agent_Candidate_B/phase2p/ecojeju_agent/providers.py#L225-L235)에서 `finish` 스키마 설명 및 시스템 프롬프트에 "수량 합계 질문은 `payload.aggregate_value`를, 행 수 질문은 `payload.record_count`를 복사"하도록 명확히 지시.

---

## 3. 절대 금지 수칙 준수 검증

- **188 하드코딩 금지:** `engine.py`는 `sum(g['sum'] for g in groups)`로 동적 계산하며, 188이라는 숫자는 코드 어디에도 하드코딩되지 않았습니다.
- **`UNSUPPORTED_CLAIM` 검증 삭제 금지:** `verify_claims`는 그대로 유지되며, 허위 값(999 등)이나 미허용 경로는 철저히 차단됩니다.
- **임의 `payload.sum` 경로 허용 금지:** `CLAIM_PATHS`에는 `payload.aggregate_value`만 정식 등록되었으며, `payload.sum`은 거절됩니다.
- **모델 주장 수치 무검증 승인 금지:** 모델이 제출한 수치는 반드시 도구 실행 영수증(`receipts[-1]`)의 실제 계산 결과와 타입·값이 일치해야만 승인됩니다.
