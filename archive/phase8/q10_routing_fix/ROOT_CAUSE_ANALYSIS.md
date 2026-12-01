# ECOJEJU-AGENT Phase 8.16 — Q10 자연어 라우팅 근본 원인 분석 (ROOT CAUSE ANALYSIS)

## 1. 개요 및 분석 배경

Phase 8.15 실제 유료 API Chrome 테스트(`phase8/q10_real_chrome_retest/`)에서 사용자가 제출한 Q10 질문:
> **"한림읍 재활용 수거함 수량 합계는 몇 개인가?"**

해당 질문은 실제 제주 클린하우스 등록자료(`portal:15110514:20251224:1ae1ab16de12`)의 `한림읍` 지역(70행)에 대한 `재활용 수거함 수` 컬럼의 합계(188개)를 요구하는 명백히 지원 가능한 단일 수량 집계 질문이다.

그러나 Phase 8.15 실행 결과:
- 실제 OpenAI GPT API 호출: **0건**
- 상태: **`UNSUPPORTED`**
- 거부 사유: `UNPARSED_REQUIREMENT:재활용수거함수량인`
- `trace.json` 기록:
  ```json
  "candidate_query_intent": {
    "unsupported_requirements": ["UNPARSED_REQUIREMENT:재활용수거함수량인"]
  }
  ```

본 문서는 실제 코드 실행 경로와 Trace 대조를 통해 이 문제의 정확한 근본 원인을 분석하고 `CONFIRMED` 판정을 기록한다.

---

## 2. 과거 성공 사례(DIAG)와 Phase 8.15 실패 질문의 비교

### 2.1 과거 DIAG 실제 LIVE (Phase 8.8) 및 단위 테스트 질문
- **질문 원문**: `"한림읍 클린하우스 재활용 수거함 수량 합계"`
- **형태**: 명사구 형태의 질문 (조사 및 의문 종결어미 없음)
- **실행 경로**:
  1. `multi_service.py` -> `_legacy_quantity_request(q)` 호출
  2. `interpreter.py` -> `intent = 'aggregate'`, `primary` 데이터셋 선택
  3. `metrics.py` -> `field = '재활용 수거함 수'`, `aliases = {'재활용수거함수량', ...}` 매칭 -> `sum:재활용 수거함 수` 단일 바인딩
  4. `remaining`에서 `'재활용수거함수량'`, `'한림읍'`, `'합계'`, `'클린하우스'` 제거 -> `remaining = ""` (`unknown = False`)
  5. `metric_supported = True`, `bindings = [{'id': 'sum:재활용 수거함 수', ...}]`
  6. `_legacy_quantity_request` -> `True` 반환
  7. 검증된 단일 소스 레거시 수량 엔진(`legacy.run_analysis`)으로 라우팅 -> 성공

### 2.2 Phase 8.15 실제 Chrome 재테스트 실패 질문
- **질문 원문**: `"한림읍 재활용 수거함 수량 합계는 몇 개인가?"`
- **형태**: 자연스러운 한국어 의문문 (`"~는 몇 개인가?"` 포함)
- **결과**: `_legacy_quantity_request`에서 `False` 반환 -> Phase 5 다중 소스 런타임(`Runtime(registry).run`)으로 폴스루 -> 다중 소스 런타임은 레거시 수량 컬럼 합계(재활용 수거함 수, 종량제 수거함 수, CCTV 설치 수)를 직접 지원하지 않으므로 잔여 문자열 `"재활용수거함수량인"`을 파싱하지 못하고 `UNSUPPORTED` 처리.

---

## 3. 코드 레벨의 정확한 버그 원인 추적 (CONFIRMED)

실제 실행 경로:
`phase3p/multi_service.py:_legacy_quantity_request`
  -> `phase2p/ecojeju_agent/interpreter.py:interpret`
  -> `phase2p/ecojeju_agent/metrics.py:resolve(question, ds, areas)`

`metrics.py`의 `resolve` 함수(수정 전)에서 두 가지 결정적 결함이 확인되었다:

### 3.1 결함 1: 수량 컬럼 바인딩 후 의문사 `'몇개'`에 의한 중복 `record_count` 바인딩 생성
- 수정 전 코드 (`metrics.py:21-36`):
  ```python
  count_words = ('등록건수', '등록행수', '등록된행', '레코드수', '등록수', '개수', '몇개', '건수')
  count = any(word in text for word in count_words)
  ...
  if count:
      bindings.append({'id': 'record_count', 'column': None, 'operation': 'count', 'supported': True})
  ```
- 문제 발생 과정:
  1. `"한림읍 재활용 수거함 수량 합계는 몇 개인가?"`에서 `field = '재활용 수거함 수'`가 alias `'재활용수거함수량'`과 매칭되어 `bindings`에 `{'id': 'sum:재활용 수거함 수', ...}` 1개가 이미 추가됨.
  2. 질문에 `"몇 개인가"`가 포함되어 있어 `count_words` 중 `'몇개'`가 매칭되어 `count = True`가 됨.
  3. 라인 36에서 `count`가 참이므로 `record_count` 바인딩이 **추가로 삽입**됨 (`len(bindings) == 2`).
  4. 라인 41에서 `elif len(bindings) > 1: reason = '복수 지표는 한 번에 계산하지 않음; 지표를 각각 요청해야 함'`에 걸려 단일 지표 수량 질문이 복수 지표 혼합 질문으로 오인되어 거부됨.
- 의문문에서 `"몇 개"`는 수량 컬럼 자체의 수량을 묻는 수량사/종결 표현이며, 별도의 `record_count`(등록 행 수)를 동시에 요청한 것이 아니다.

### 3.2 결함 2: 의문형 종결어미 `'인가'` 미처리로 인한 미해석 잔여어(`unknown`) 발생
- 수정 전 코드 (`metrics.py:28-34`):
  ```python
  phrases = ('클린하우스', '등록된', '등록', '현황', '지역별', '읍면동별', '지역', '읍면동',
             '행', '유형별', '합계를', '합계', '총합', '수량', '개소', '시설', '평균', '가장큰', '가장', '큰', '동네',
             '알려주세요', '알려줘', '분석해주세요', '분석해줘', '분석해', '분석', '비교해줘', '비교해', '비교',
             '보여주세요', '보여줘', '점검해줘', '찾아줘', '집계', '몇', '개야', '인가요', '야')
  for word in phrases: remaining = remaining.replace(word, '')
  remaining = re.sub(r'[?.!,\"\'`]|20\d{2}(?:년)?', '', remaining)
  remaining = re.sub(r'(의|에서|에는|에|은|는|이|가|을|를|와|과|및|도|해줘|줘|수)+', '', remaining)
  ```
- 문제 발생 과정:
  1. `"한림읍 재활용 수거함 수량 합계는 몇 개인가?"`에서:
     - `'재활용수거함수량'` 제거
     - `'한림읍'` 제거
     - `'합계'` 제거
     - `'몇개'` 제거
     - `remaining`은 `"는인가?"`가 됨.
  2. `phrases`에는 `'인가요'`는 있지만 **`'인가'`**가 누락되어 있음.
  3. 라인 34의 조사 제거 정규식에서 `'는'`과 `'가'`가 제거됨 (`"는"` + `"인"` + `"가"`).
  4. 가운데 남은 **`"인"`**이 제거되지 않고 `remaining = "인"`으로 잔류함.
  5. `unknown = bool(remaining)` -> `True`가 되어 `reason = '요청 속성을 허용 Metric Registry·실제 컬럼에 대응할 수 없음: 인'` 발생.
  6. 결과적으로 `metric_supported = False`가 되고, `_legacy_quantity_request`가 `False`를 반환함.

### 3.3 대화체 표현(Case B, Case C)에서도 발생하던 결함
- **Case B**: `"한림읍 재활용 수거함이 몇 개야?"`
  - `'몇개'`로 인해 `sum:재활용 수거함 수`와 `record_count`가 동시 바인딩되어 `len(bindings) == 2` 발생.
- **Case C**: `"한림읍 재활용 수거함 총합 알려줘"`
  - 기존에는 `'총합'`은 phrases에 있었으나 `'총'`만 들어간 경우나 다양한 어미가 결합될 때 취약함.

---

## 4. Phase 8.11과 Phase 8.14 간의 코드 비교 확인

Phase 8.11(`phase8/final_non_diagnostic_integration/`)과 Phase 8.14(`phase8/q10_contract_fix/`)의 코드를 대조한 결과:
- `interpreter.py`, `metrics.py`, `multi_service.py`, `query_contract.py`는 **100% 동일**했음.
- 즉, Phase 8.11이나 Phase 8.14의 수정 과정에서 질문 해석기가 변질된 것이 아니라, **기존 Candidate B.2.3부터 줄곧 존재하던 자연어 종결 표현 처리 결함**이었음.
- Phase 8.8(DIAG) 및 Phase 8.14에서는 고정 명사구 테스트셋(`"한림읍 클린하우스 재활용 수거함 수량 합계"`)만 사용하여 이 결함이 잠재되어 있다가, Phase 8.15에서 실제 사용자가 구어체 의문문(`"~는 몇 개인가?"`)을 입력하면서 처음으로 트리거된 것임.

---

## 5. 판정 요약

- **판정 (VERDICT)**: **`CONFIRMED`**
- **원인 분류**:
  1. 의문 종결어(`'몇개'`)의 `record_count` 중복 바인딩 버그 (CONFIRMED)
  2. 서술/의문 종결어미(`'인가'`, `'얼마'`, `'인지'` 등) 누락으로 인한 잔여어 잔류 버그 (CONFIRMED)
- **해결 방안**:
  - `metrics.py`에서 명시적 행 수 요청(`'등록건수'`, `'등록행수'` 등)과 범용 의문어(`'몇개'`, `'개수'`)를 분리.
  - 이미 수량 컬럼(`sum:*`)이 바인딩된 경우 범용 수량 의문어가 불필요한 `record_count`를 추가하지 않도록 조정.
  - 한국어 의문/요구 종결 어미(`'인가'`, `'인지'`, `'얼마'`, `'총'` 등)를 `phrases`에 보강.
