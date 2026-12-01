# 완료 계약 및 검증기 심층 감사 보고서 (COMPLETION_VALIDATOR_AUDIT)

**경로:** `phase8/q10_completion_remediation/COMPLETION_VALIDATOR_AUDIT.md`  
**상태:** `COMPLETE`  
**감사 대상 모듈:**
- `phase2p/ecojeju_agent/completion.py`
- `phase2p/ecojeju_agent/validation.py`
- `phase2p/ecojeju_agent/runtime.py`
- `phase3p/multi_service.py`

---

## 1. 완료 계약 검증 아키텍처 개요

Candidate B의 완료 검증 아키텍처는 모델의 자체적인 주장(생성 텍스트)을 신뢰하지 않고, **신뢰된 런타임의 실행 증거(Execution Evidence)와 원본 데이터셋 간의 엄격한 상호 교차 검증**을 수행합니다.

```mermaid
flowchart TD
    A["LLM Propose (Step 3: finish)"] --> B["runtime.py: validate(args, SCHEMAS['finish'])"]
    B --> C["validation.py: verify_claims(claims, verified)"]
    C -->|UNSUPPORTED_CLAIM| D["runtime.py: stop(exc.code)"]
    C -->|Claims Valid| E["runtime.py: stop('COMPLETED')"]
    E --> F["completion.py: completion_valid(trace, registry)"]
    F -->|False| G["trace['status'] = 'RESULT_VALIDATION_FAILED'"]
    F -->|True| H["trace['status'] = 'COMPLETED'"]
    D --> I["multi_service.py: run_analysis()"]
    G --> I
    H --> I
    I -->|status != 'COMPLETED'| J["raise legacy.UIError('LEGACY_QUANTITY_COMPLETION_INVALID')"]
    I -->|status == 'COMPLETED'| K["Return Verified Envelope"]
```

---

## 2. 모듈별 심층 코드 감사

### 2.1 `phase2p/ecojeju_agent/validation.py` 감사

[validation.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/workcopy/payload/EcoJeju_Agent_Candidate_B/phase2p/ecojeju_agent/validation.py#L48-L60)는 클레임 가능한 경로와 값의 정확성을 엄격히 통제합니다.

```python
CLAIM_PATHS = {
    'payload.record_count',
    'payload.matched_records',
    'payload.row_count',
    'payload.exact_duplicate_excess_records',
    'payload.structural_identity',
    'payload.semantic_comparability'
}

def verify_claims(claims, results):
    for claim in claims:
        if claim['path'] not in CLAIM_PATHS or claim['result_index'] >= len(results):
            raise AgentError('UNSUPPORTED_CLAIM')
        value = results[claim['result_index']]
        if 'result_id' in claim and claim['result_id'] != value.get('execution_result_id'):
            raise AgentError('UNSUPPORTED_CLAIM')
        try:
            for key in claim['path'].split('.'):
                value = value[key]
        except (KeyError, TypeError):
            raise AgentError('UNSUPPORTED_CLAIM') from None
        if type(value) is not type(claim['value']) or value != claim['value']:
            raise AgentError('UNSUPPORTED_CLAIM')
```

#### 감사 소견:
1. **화이트리스트 경로 제한:** `CLAIM_PATHS`에는 `payload.sum`이나 `payload.groups` 하위 경로가 존재하지 않습니다. 오직 분모 행 수(`record_count`) 및 매칭 행 수(`matched_records`) 등 행 단위 증거 경로만 허용됩니다.
2. **타입 및 값 일치 강제:** 클레임 값의 타입과 실제 값이 단 1이라도 다르면 즉시 `UNSUPPORTED_CLAIM` 예외가 발생합니다.
3. **취약점:** 사용자가 질문으로 "수량 합계"를 물었을 때 모델이 실제 수량 합계를 클레임하면, 이 검증기가 이를 불법 클레임으로 간주하여 즉시 분석을 파기합니다.

---

### 2.2 `phase2p/ecojeju_agent/runtime.py` 감사

[runtime.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/workcopy/payload/EcoJeju_Agent_Candidate_B/phase2p/ecojeju_agent/runtime.py#L180-L192)는 도구 실행 후 완료 참조를 생성하는 로직을 보유합니다.

```python
# 런타임 완료 참조 필드 매핑
finish_field = {
    'aggregate': 'record_count',
    'query': 'matched_records',
    'quality': 'exact_duplicate_excess_records'
}.get(name)

if finish_field and finish_field in result.get('payload', {}):
    last['finish_claims'] = [{
        'result_index': len(verified) - 1,
        'path': 'payload.' + finish_field,
        'value': result['payload'][finish_field],
        'result_id': result_id
    }]
```

#### 감사 소견:
1. **`aggregate`의 `finish_field` 고정:** 도구 `aggregate`는 수량 합계(`sum`)를 연산할 수 있는 기능이 있음에도 불구하고, `finish_field`는 예외 없이 `'record_count'`(행 수)로 하드코딩되어 있습니다.
2. **Q10에서의 불일치 유발:** 한림읍 집계 결과 `res['payload']`는 다음과 같습니다:
   - `record_count: 70`
   - `groups[0]['sum']: 188`
   하지만 `finish_claims`에는 `value: 70`만 담겨 LLM에 전달됩니다.
3. **복구 로직 부재:** `runtime.py`는 `query` 도구의 페이지 매개변수 오류에 대해서는 1회 복구(`replan`)를 허용하지만, `finish` 도구의 클레임 오류(`UNSUPPORTED_CLAIM`)에 대해서는 아무런 복구 절차 없이 즉시 치명적 예외로 중단합니다.

---

### 2.3 `phase2p/ecojeju_agent/completion.py` 감사

[completion.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/workcopy/payload/EcoJeju_Agent_Candidate_B/phase2p/ecojeju_agent/completion.py#L170-L190)의 `_validate()` 함수는 실행 증거 전체를 검증합니다.

```python
_require(finish is not None and plan[-1]['tool'] == 'finish' and finish['step'] == len(plan)-1)
_require(finish['call_id'] == plan[-1]['call_id'] and finish['call_id'] not in call_ids)
validate(plan[-1]['arguments'], SCHEMAS['finish'])
claims = plan[-1]['arguments']['claims']
verify_claims(claims, verified)
_require(finish['claims'] == claims and trace['final_facts'] == last_facts)
ref = finish['reference']
_require(type(ref) is dict and ref['result_index'] == len(receipts)-1)
_require(ref['result_id'] == receipts[-1]['result_id'])
expected_path = {
    'aggregate': 'payload.record_count',
    'query': 'payload.matched_records',
    'quality': 'payload.exact_duplicate_excess_records',
    'compare': 'payload.semantic_comparability'
}.get(receipts[-1]['tool'])
_require(ref['path'] == expected_path)
verify_claims([ref], verified)
if claims:
    _require(any(v['result_index'] == ref['result_index'] and v['path'] == ref['path']
                 and v['value'] == ref['value'] and v.get('result_id', ref['result_id']) == ref['result_id'] for v in claims))
```

#### 감사 소견:
1. **`expected_path` 하드코딩:** `completion.py`는 `aggregate`의 완료 참조 경로가 반드시 `'payload.record_count'`여야 한다고 못박고 있습니다.
2. **`claims`와 `ref`의 동치 강제:** 만약 모델이 `claims` 배열에 요소를 제공하면, 그 중 최소 하나는 반드시 `ref`(`payload.record_count = 70`)와 완전히 동일해야 합니다.
3. **공백 클레임(`claims: []`)의 특이성:** 감사 결과 `claims: []`는 `if claims:` 블록을 건너뛰므로 에러 없이 통과합니다(Case E 성공 확인). 반면 잘못된 요소를 1개라도 넣으면 검증이 실패합니다.

---

### 2.4 `phase3p/multi_service.py` 감사

[multi_service.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/workcopy/payload/EcoJeju_Agent_Candidate_B/phase3p/multi_service.py#L141-L150)의 에러 변환 계층입니다.

```python
if _legacy_quantity_request(question):
    selected = provider.for_legacy() if provider is not None else None
    if provider is not None and selected is None:
        raise legacy.UIError('LEGACY_PROVIDER_REQUIRED')
    result = legacy.run_analysis(question, provider=selected)
    if result['status'] != 'COMPLETED':
        code = result['status']
        if code in {'PROVIDER_TIMEOUT', 'PROVIDER_DEADLINE_EXCEEDED', 'PREVIEW_APPROVAL_EXPIRED', 'TOTAL_TIMEOUT'}:
            raise legacy.UIError(code)
        raise legacy.UIError('LEGACY_QUANTITY_COMPLETION_INVALID')
```

#### 감사 소견:
1. **포괄적 에러 변환:** `result['status']`가 `'COMPLETED'`가 아니면, 타임아웃 4종을 제외한 모든 내부 에러(`UNSUPPORTED_CLAIM`, `RESULT_VALIDATION_FAILED`, `INTENT_MISMATCH`, `SCHEMA_RANGE` 등)가 무조건 단일 에러 코드인 `LEGACY_QUANTITY_COMPLETION_INVALID`로 변환됩니다.
2. **원인 은닉 효과:** 이로 인해 실제 실패가 클레임 경로 오류인지, 값 불일치인지, 혹은 다른 런타임 제약인지 상위 UI 계층 및 원장에서 구별할 수 없게 만듭니다.
