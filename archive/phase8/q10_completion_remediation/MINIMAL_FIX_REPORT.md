# 최소 수정안 분석 및 위험 평가 보고서 (MINIMAL_FIX_REPORT)

**경로:** `phase8/q10_completion_remediation/MINIMAL_FIX_REPORT.md`  
**상태:** `COMPLETE`  
**원칙 준수:**
- 추측성 변경 금지 (`AGENTS.md`)
- 신규 기능 개발 금지
- 188 하드코딩 금지
- 모델 잘못된 응답 맹목 승인 금지
- OFFLINE 결과를 LIVE로 위장 금지
- 수정 범위 최소화

---

## 1. 후보 수정안 검토 및 평가

사용자 지침에 제시된 4가지 후보 영역에 대해 기술적 타당성, 보안 영향, 위험도를 분석했습니다.

### 후보 1: Validator 허용 경로 / 매핑 (`CLAIM_PATHS` 확장)
- **개념:** `CLAIM_PATHS`에 `payload.sum` 또는 `payload.groups[0].sum`을 추가하고, `aggregate`의 `finish_claims`에 수량 합계를 함께 제공하거나 매핑하는 방식.
- **평가 및 위험:**
  - **위험도: 높음 (HIGH)**
  - `completion.py`의 `_validate()`는 `aggregate`의 완료 참조가 반드시 `payload.record_count`여야 한다고 강력히 전제하고 있습니다 (`_require(ref['path'] == 'payload.record_count')`).
  - 이를 수정하려면 완료 계약 v2의 코어 스키마 전체를 변경해야 하며, 이는 `AGENTS.md`의 "완료 계약 무단 변경 금지" 및 "신규 기능 개발 금지" 원칙에 위배됩니다.

### 후보 2: Legacy Service 에러 변환 세분화
- **개념:** `multi_service.py`에서 `UNSUPPORTED_CLAIM`이나 `RESULT_VALIDATION_FAILED`를 `LEGACY_QUANTITY_COMPLETION_INVALID`라는 단일 에러 대신 세분화된 에러 코드로 노출.
- **평가 및 위험:**
  - **위험도: 중간 (MEDIUM)**
  - 에러의 가시성은 향상되나, 에러 발생 자체를 방지하지 못하므로 근본적인 해결책이 될 수 없습니다.

### 후보 3: Completion 계약 검증 완화 (맹목 승인)
- **개념:** `verify_claims`에서 값이 다르더라도 대략 맞으면 통과시키거나 클레임 검증을 우회.
- **평가 및 위험:**
  - **위험도: 치명적 (CRITICAL - 금지)**
  - 프롬프트 지침에서 **"모델 잘못된 응답 맹목 승인 금지"**로 명시적으로 금지된 사항입니다. 무결성 보증이 붕괴됩니다.

### 후보 4: Provider 지침 및 Tool Schema 명확화 (가장 유력한 최소 수정 대상)
- **개념:** LLM이 단일 지역 수량 질문에서 사실(Facts)의 수량 합계를 보고 클레임을 변형하지 않도록, Step 3에서 제공되는 `finish` 스키마 설명 및 시스템 프롬프트를 명확히 정제.
- **세부 내용:**
  1. `providers.py`의 `finish` 도구 설명:
     ```python
     # 변경 전:
     schema['description'] = '연결된 도구 결과의 finish_claims 참조 하나만 그대로 제출. 그룹별 숫자·설명 반복 금지.'
     # 변경 후보:
     schema['description'] = '연결된 도구 결과의 finish_claims 참조 하나만 그대로 제출. 단일 수량 합계(188 등)나 payload.sum을 생성하지 말고 주어진 record_count 참조를 그대로 복사.'
     ```
  2. 시스템 프롬프트 문구 보강:
     ```python
     # 변경 전:
     '그룹별 facts를 claims로 열거하지 않는다.'
     # 변경 후보:
     '단일 수량이나 그룹별 facts의 숫자를 claims로 열거하지 않는다. finish_claims 참조 하나만 finish에 복사한다.'
     ```
- **평가 및 장점:**
  - **위험도: 낮음 (LOW)**
  - 완료 계약, 검증기 규칙, 계산 엔진 코드를 일체 건드리지 않고 LLM의 도구 호출 정합성을 높이는 최소 침습 수정입니다.

---

## 2. 현 단계 코드 동결 및 진단 선행 원칙

### 코드 수정 유보 결정:
1. **증거 기준 엄수:** 현재 Phase 8.12의 증거는 Seq 27이 52토큰으로 끝났다는 메타데이터뿐이며, 원문 JSON 문자열이 기록되지 않았습니다.
2. **추측성 패치 배제:** 후보 4가 가장 유력하더라도, 원문 바디가 부재한 상태에서 코드를 패치하는 것은 추측성 변경에 해당합니다.
3. **진단 우선 방침:** 따라서 본 Phase 8.13에서는 동결된 Candidate B 원본 및 비진단 통합본을 수정하지 않고 보존하며, **진단 저널을 활성화한 제어된 재실행(Controlled Diagnostic Retest)**을 통해 정확한 실패 단계를 육안 확인한 후 최소 수정을 확정하는 것이 가장 과학적이고 안전한 경로입니다.
