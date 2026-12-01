# Q10 실시간 Chrome GPT LIVE 완료 실패 근본 원인 분석 보고서

**경로:** `phase8/q10_completion_remediation/Q10_ROOT_CAUSE.md`  
**상태:** `INVESTIGATION_COMPLETE`  
**원인 판정:** **메커니즘 수준: `CONFIRMED`** / **원문 페이로드 수준: `LIKELY`**  
**대회 데이터 게이트:** `GO` (`portal:15110514:20251224:1ae1ab16de12` 고정 1종 한정)  
**외부 유료 API 호출:** 0건 (100% 무과금 로컬 재현 및 검증)

---

## 1. 개요 및 관측된 실패 현상

Phase 8.12 실제 Chrome GPT LIVE 평가 중, 질문 Q10(`한림읍 클린하우스 재활용 수거함 수량 합계`) 실행에서 세 건의 정상 HTTP 200 응답(Seq 25, Seq 26, Seq 27)을 수신했음에도 불구하고, 애플리케이션 세션이 `HALTED` 상태로 전환되고 `LEGACY_QUANTITY_COMPLETION_INVALID` 오류와 함께 최종 결과와 다운로드 산출물이 생성되지 않는 실패가 발생했습니다.

### Phase 8.12 보존 증거 기록 요약
- **질문:** `"한림읍 클린하우스 재활용 수거함 수량 합계"`
- **요청 시퀀스 및 토큰 현황:**
  - Seq 25: `input_tokens: 767`, `output_tokens: 35`, HTTP 200 (도구: `catalogue`)
  - Seq 26: `input_tokens: 1920`, `output_tokens: 52`, HTTP 200 (도구: `aggregate`)
  - Seq 27: `input_tokens: 2792`, `output_tokens: 52`, HTTP 200 (도구: `finish` 또는 기타 제안)
- **종료 코드:** `LEGACY_QUANTITY_COMPLETION_INVALID`
- **화면 표시 오류:** `"Provider 또는 도구 응답 검증에 실패해 중단했습니다. 오프라인 성공으로 대체하지 않습니다."`
- **원장 상태:** `session_state: HALTED`, `reason: PRODUCT_ANALYSIS_REJECTED`

---

## 2. 근본 원인 메커니즘 분석

### 2.1 Q08/Q09(성공)와 Q10(실패)의 구조적 차이

1. **질문 해석 차이:**
   - **Q08/Q09:** `"제주시 지역별 재활용/종량제 수거함 수량 합계"` -> `"지역별"` 키워드로 인해 `group_by='읍면동 명'`, `region=None`으로 해석됩니다.
   - **Q10:** `"한림읍 클린하우스 재활용 수거함 수량 합계"` -> `"한림읍"`으로 인해 `region='한림읍'`, `group_by=None`으로 해석됩니다.

2. **도구 실행 결과(`aggregate`)의 Facts 형태 차이:**
   - **Q08/Q09:** 도구 결과에 26개 읍면동 행이 포함되어 있어 특정 단일 숫자가 아닌 "그룹별 facts" 26개가 생성됩니다.
   - **Q10:** 단일 읍면동 필터로 인해 Facts에 단 하나의 수량 합계 스칼라 값이 명시적으로 노출됩니다:
     ```json
     {
       "status": "OK",
       "facts": [
         {"label": "등록 행 수", "value": 70, "unit": "source_record"},
         {"label": "그룹 등록 행 수", "group": null, "value": 70, "unit": "source_record"},
         {"label": "수량 기록 합계", "group": null, "value": 188, "unit": "recorded_count"}
       ],
       "finish_claims": [
         {"result_index": 1, "path": "payload.record_count", "value": 70, "result_id": "..."}
       ]
     }
     ```

3. **시맨틱 질의 목적과 완료 계약(`finish_claims`)의 충돌:**
   - 사용자의 질문은 `"한림읍 클린하우스 재활용 수거함 수량 합계"`이며, 정답 수치는 **188개**입니다.
   - 그러나 Candidate B의 계약 아키텍처에서 `aggregate`의 완료 참조(`finish_claims`)는 데이터 출처 행 연계를 증명하는 **행 수(`payload.record_count = 70`)**로 엄격히 고정되어 있습니다.
   - 시스템 프롬프트는 다음과 같이 지시합니다:
     > `"분석 도구가 성공하면 연결된 function_call_output의 finish_claims 참조 하나만 finish에 복사한다. 그룹별 facts를 claims로 열거하지 않는다. 최종 답변은 로컬 검증기가 모든 facts와 제한사항으로 작성한다."`
   - Q08/Q09에서는 그룹별 사실이 26개 열거되어 모델이 특정 숫자를 클레임하기 어렵고 지침대로 `finish_claims`를 그대로 복사했습니다.
   - 하지만 Q10에서는 질문 자체가 "수량 합계"를 묻고 있고, facts에 `수량 기록 합계: 188`이 단일 값으로 주어지자, LLM이 의미적 정답인 188을 답변해야 한다고 판단하여:
     - (가설 1) `path: "payload.record_count", value: 188`로 클레임 값을 변경했거나,
     - (가설 2) `path: "payload.sum", value: 188` 등으로 허용되지 않은 경로를 생성했을 가능성이 극히 높습니다.

4. **검증기 예외 발생 및 UIError 변환 체인:**
   - [validation.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/workcopy/payload/EcoJeju_Agent_Candidate_B/phase2p/ecojeju_agent/validation.py#L48-L60)의 `verify_claims()`:
     ```python
     if claim['path'] not in CLAIM_PATHS: raise AgentError('UNSUPPORTED_CLAIM')
     if value != claim['value']: raise AgentError('UNSUPPORTED_CLAIM')
     ```
   - 모델이 188을 클레임하면 `70 != 188`이므로 즉시 `AgentError('UNSUPPORTED_CLAIM')`이 발생합니다.
   - [runtime.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/workcopy/payload/EcoJeju_Agent_Candidate_B/phase2p/ecojeju_agent/runtime.py#L214-L215)의 예외 핸들러가 이를 `stop('UNSUPPORTED_CLAIM')`으로 처리하여 `trace['status'] = 'UNSUPPORTED_CLAIM'`으로 종결됩니다.
   - [multi_service.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/workcopy/payload/EcoJeju_Agent_Candidate_B/phase3p/multi_service.py#L145-L150)에서:
     ```python
     result = legacy.run_analysis(question, provider=selected)
     if result['status'] != 'COMPLETED':
         code = result['status']
         if code in {'PROVIDER_TIMEOUT', 'PROVIDER_DEADLINE_EXCEEDED', 'PREVIEW_APPROVAL_EXPIRED', 'TOTAL_TIMEOUT'}:
             raise legacy.UIError(code)
         raise legacy.UIError('LEGACY_QUANTITY_COMPLETION_INVALID')
     ```
   - 이로 인해 `LEGACY_QUANTITY_COMPLETION_INVALID`가 최종 송출되고 세션이 `HALTED` 처리됩니다.

---

## 3. 원인 확정 판정 (ROOT CAUSE DECISION)

### 판정:
- **실패 유발 메커니즘 (Mechanism-Level): `CONFIRMED`**
- **실제 Phase 8.12 원문 페이로드 문자열 (Exact Serialized Payload): `LIKELY`**

### 판정 이유 및 근거:
1. **메커니즘 수준의 CONFIRMED 근거:**
   - 로컬 재현 스크립트([reproduce_all_cases.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/tools/reproduce_all_cases.py))를 통해 모델이 `finish_claims`의 70을 그대로 제출(Case A)하면 100% `COMPLETED`로 통과함을 입증했습니다.
   - 반면 모델이 단일 수량 합계 188을 클레임(Case B: `value: 188`)하거나 임의 경로(Case C: `payload.sum`)를 제출하면, 정확히 `UNSUPPORTED_CLAIM`이 발생하고 `LEGACY_QUANTITY_COMPLETION_INVALID`로 매핑되어 세션이 중단되는 동작이 재현되었습니다.
2. **원문 페이로드 수준의 LIKELY 근거:**
   - Phase 8.12는 비진단 프로덕션 빌드([phase8/final_non_diagnostic_integration/](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/final_non_diagnostic_integration/))로 배포되었기 때문에 Seq 27의 HTTP 응답 원문 JSON 바디가 디스크에 기록되지 않았습니다.
   - 보존된 데이터는 `input_tokens: 2792`, `output_tokens: 52`, `HTTP 200` 3건뿐입니다.
   - Phase 8.8(성공 시)의 Seq 27은 `output_tokens: 56`이었고 119자의 JSON 클레임 문자열이었습니다. Phase 8.12에서는 `output_tokens: 52`로 약 4토큰(15~20자 내외)의 차이가 발생했습니다.
   - 이는 모델이 Step 3에서 `finish` 클레임을 작성하면서 Phase 8.8과 다른 표현(경로 축약, 필드 생략 또는 값 변형)을 출력했음을 강하게 시사하나, 원문 바디가 부재하므로 특정 단일 JSON 텍스트로 확정할 수 없어 `LIKELY`로 판정합니다.

---

## 4. 정책 준수 및 추측성 변경 금지

`AGENTS.md` 및 Phase 8.13 지침에 따라:
1. 단일 원문 바디가 확정되지 않은 상태에서 임의의 추측성 기능 개발이나 코드 패치를 금지합니다.
2. 188이라는 숫자를 런타임에 하드코딩하거나, 잘못된 클레임을 맹목적으로 허용하는 보안 완화는 일절 수행하지 않습니다.
3. 안전한 해결 절차로서 **진단 저널 활성화 하에서의 제어된 재실행(DIAG Controlled Re-test)** 계획을 수립합니다.
