# 실제 Tool Calling 및 완료 참조 감사

기존 검증 Runner를 파일 수정 없이 runpy로 재사용했다. Manifest106파일의 목록/해시와 외부 기준을 먼저 검증하고 readonly 임시 사본을 재검증했다. 새 래퍼는 자식 초기화에 관측/추가 cap hook만 붙였다. 기존 Provider, Source Registry, Query Intent, Completion Contract, exports 검증을 제거하거나 덮어쓰지 않았다. 새 래퍼·Live 증거의 독립 QA는 PENDING_REVIEW다.

Q1/Q2 공개 LLM Tool은 catalogue→production→finish다. production 내부에서는 기존 Rule 기반 해석과 결정적 Python aggregate/quality가 계산한다. 내부 엔진에 또 다른 LLM 요청이 있었다고 주장하지 않는다. Q3/Q4는 catalogue→evaluate→finish이며 A_TOTAL/B_TOTAL과 실제 Source가 원 질문 Binding과 일치해야 한다.

기존 후보 Runtime.validate는 발급된 실행 사실, Catalogue, 원 질문 의도와 계획, 실제 재계산, 출처·지역·지표, Finish 참조를 공통 계약으로 검증한다. service_router.exports가 동일한 검증 경계를 통과한 결과만 파일로 만들었다. 부모의 validate_case는 원문/계획 Binding·수치·실서버 Call ID·HTTP/usage 계수·5종 파일을 추가 대조했다. 단순 JSON 구조 검사로 완료를 인정하지 않았다.

## Q1

|Tool|실제 서버 Call ID|Runtime 검증|
|---|---|---|
|catalogue|call_A2CsCLcB6K6lIWZlSrWNsvtp|VERIFIED|
|production|call_oar5oocbAPiuKiVjIuDQCHiM|VERIFIED|
|finish|call_GBp1JDR9mYI7T0El2XukXLKj|VERIFIED|

현재 Run ID `508512a2c3e546259f4b4d9b8970ffd9`, Finish Call ID `call_GBp1JDR9mYI7T0El2XukXLKj`, Finish Result ID `7d91f81db6454e5388f4448dd673dfb8`. 실제 분석 Tool 결과의 run_id/call_id/result_id와 대조해 일치했다. HTTP 관측 함수목록과 Runtime Call ID 순서도 일치했다.

## Q2

|Tool|실제 서버 Call ID|Runtime 검증|
|---|---|---|
|catalogue|call_489144d5260e4e0ab41146066fe49b2a|VERIFIED|
|production|call_X9FiOMp8TqUOEpjPqjtjlI7F|VERIFIED|
|finish|call_j0vIRQH74Paefo0uKoL6zxtA|VERIFIED|

현재 Run ID `35d4cfe344dc4e24812647295ce6ad1e`, Finish Call ID `call_j0vIRQH74Paefo0uKoL6zxtA`, Finish Result ID `a3d1dd5041ec48dd829c6a88d4e99b4a`. 실제 분석 Tool 결과의 run_id/call_id/result_id와 대조해 일치했다. HTTP 관측 함수목록과 Runtime Call ID 순서도 일치했다.

## Q3

|Tool|실제 서버 Call ID|Runtime 검증|
|---|---|---|
|catalogue|call_K0u6OgzW1weBk8oiub96amAL|VERIFIED|
|evaluate|call_EAGjL0q1lykoJDluMpOqLVau|VERIFIED|
|finish|call_WhXMaCdZEboImXuLwmZIzQKC|VERIFIED|

현재 Run ID `cc3a4ce5411849bcb70f535fc283d723`, Finish Call ID `call_WhXMaCdZEboImXuLwmZIzQKC`, Finish Result ID `1ae89df9a2bc42fe87564e6e848527eb`. 실제 분석 Tool 결과의 run_id/call_id/result_id와 대조해 일치했다. HTTP 관측 함수목록과 Runtime Call ID 순서도 일치했다.

## Q4

|Tool|실제 서버 Call ID|Runtime 검증|
|---|---|---|
|catalogue|call_WRdhonDIEzaGh2vWki9cIgZa|VERIFIED|
|evaluate|call_LMi7fgnIYazxuHVFeOHOUbj7|VERIFIED|
|finish|call_wfVicuQWM3o52suRri8EJkq6|VERIFIED|

현재 Run ID `061ffdf200b64431980d90a38533230c`, Finish Call ID `call_wfVicuQWM3o52suRri8EJkq6`, Finish Result ID `30c67296de314ecbaf3927e0f75ee4ef`. 실제 분석 Tool 결과의 run_id/call_id/result_id와 대조해 일치했다. HTTP 관측 함수목록과 Runtime Call ID 순서도 일치했다.

trace.json v2는 original_question/normalized_question/source_selection/runtime_trace를 유지한다. 원시 API응답·인증 헤더·키·암호화 추론 내용은 저장하지 않았다. 사용자 최종 설명·분모·출처·제한은 검증된 Python 결과에서 작성되며 LLM의 임의 수치 생성에 의존하지 않는다.
