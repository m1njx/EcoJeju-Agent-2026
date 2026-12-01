# Tool Calling·완료·Trace 감사

기존 RC5.4 검증 Runner의 stdlib 검증→106파일 Manifest/bytes 검사→readonly staging 재검증→실제 LIVE Provider 경로를 유지했다. 신규 실행 폴더의 관측/배치 cap hook만 자식 초기화에 추가했고 MAIN 파일·Registry·Query Intent·Tool/Finish Validator·exports 검사는 바꾸지 않았다.

Q5~Q7은 모두 catalogue→evaluate→finish가 실제 모델 함수 선택 순서다. Runtime은 Source/Metric/시설유형/지역·필터·원본/정제 해시와 실제 계산을 확인한 후 Result ID를 발급하며, 현재 실행의 분석 결과를 참조한 Finish만 허용한다. 공개 Validator/Smoke는 같은 issued evidence와 완료 계약을 소비한다. exports도 동일 신뢰 경계를 통과한 결과만 생성했다.

부모 validate_case는 서버의 실제 Call ID/함수순서·HTTP/usage 계수·계획 Binding·원본 전수 Oracle·현재 Run/Finish 연결을 추가 대조했다. 단순 JSON 구조나 모델이 쓴 완료 선언을 실행 증거로 수락하지 않았다. Q7의 제한 처리 성공(PASS)과 Agent 상태(LIMITED)는 별개다.

## Q5

|Tool|실제 서버 Call ID|Runtime 판정|
|---|---|---|
|catalogue|call_0KBWJHNGWmzHrVEJ9JgLnV73|VERIFIED|
|evaluate|call_o1ImNkvNyRiyRSghFemLawUH|VERIFIED|
|finish|call_eZst0RBEDN65Mh1gWMNmh80d|VERIFIED|

Run `4f20cdb042bd456890203e60bc83b2e4`; Finish Call `call_eZst0RBEDN65Mh1gWMNmh80d`; Finish Result `e9def82c41f14492aa00e8334bf31904`. 현재 실행의 실제 분석 결과 run_id/call_id/result_id와 연결하고 HTTP 관측 Call ID와도 일치했다.

## Q6

|Tool|실제 서버 Call ID|Runtime 판정|
|---|---|---|
|catalogue|call_PdIh23A51D3RsvgY7iQlzz6N|VERIFIED|
|evaluate|call_s0d8xE9u6umYUzE7zR6T3MnR|VERIFIED|
|finish|call_XGgMxcggFVGFRccJn3k8S8LD|VERIFIED|

Run `e32c63ab2f224c539accf16d68f38672`; Finish Call `call_XGgMxcggFVGFRccJn3k8S8LD`; Finish Result `f65f79a6eb494526a61ad560f4806df3`. 현재 실행의 실제 분석 결과 run_id/call_id/result_id와 연결하고 HTTP 관측 Call ID와도 일치했다.

## Q7

|Tool|실제 서버 Call ID|Runtime 판정|
|---|---|---|
|catalogue|call_B7fPqdZZJxquBHyX9O9WTDqk|VERIFIED|
|evaluate|call_eoM1mNIp2Fjvmj5ZzBe1dh9A|VERIFIED|
|finish|call_rU4cWL9bGTylrc04mpsgoeeC|VERIFIED|

Run `52d0989dad0f446e8821c1dfb747dbb8`; Finish Call `call_rU4cWL9bGTylrc04mpsgoeeC`; Finish Result `e69963d192064009a7eca8c388748e1d`. 현재 실행의 실제 분석 결과 run_id/call_id/result_id와 연결하고 HTTP 관측 Call ID와도 일치했다.

각 results/Q5~Q7의5종 파일은 원문/정규화 질문, Metric/Source/조건, 사용자 표와 값·분모·품질/제한, 실제 Live trace 및 provenance를 보존한다. trace.json v2의 runtime_trace도 유지한다. raw HTTP body/헤더·키·암호화 reasoning은 저장하지 않았으며 최종 사용자 답변은 검증된 Python 결과에서 작성했다. 자유로운 LLM 수치 서술 전체를 생성해 검증한 것으로 표현하지 않는다.
