# 실제 Tool Calling 감사

전체 실제 Tool 호출은0회다. 첫 Provider 제안 요청이 네트워크에서 실패해 catalogue·aggregate·quality·compare·finish가 어느 것도 실행되지 않았다. registry 로딩·원본 검증·무과금 oracle 계산을 Tool 실행으로 집계하지 않는다.

|CASE|API 요청 시도|실제 도구|판정|
|---|---:|---|---|
|1 정상|1|없음|BLOCKED|
|2 면적|0|없음|UNVERIFIED|
|3 비교|0|없음|UNVERIFIED|
|4 한림읍 품질|0|없음|UNVERIFIED|
|5 다중 단계|0|없음|UNVERIFIED|

evidence/live_trace.json의 첫 trace plan/events/results/final_facts가 비어 있고 상태는 PROVIDER_TRANSPORT_ERROR다. source 선택과 지표 해석은 로컬에서 수행됐지만 LLM의 해석·도구 선택·call_id·중간 결과 반환·dynamic replanning은 Live로 검증되지 않았다. 기존 Mock/독립 감사에서 검증된 기능을 이번 실행에 전이하지 않는다.

원문 Trace의 NO_GO/PRE_APPROVAL은 이전 Agent 실행 계약으로 지문과 함께 보존한다. canonical 결과와 이번 manifest의 current_data_gate=GO가 현재 승인 상태다. 이를 새 NO_GO 판정으로 해석하지 않는다.
