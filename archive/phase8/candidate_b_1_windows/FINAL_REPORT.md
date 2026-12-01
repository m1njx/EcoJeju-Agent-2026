# Candidate B.1 제작과 검증 결과

Candidate B.1 ZIP을 만들고, 새 작업 사본에 비교 표현·후속 질문·자료 전환과 Windows 검증기 수정을 통합했습니다. Candidate B와 Baseline A의 기존 1,108개 파일 해시가 일치합니다.

|항목|판정|
|---|---|
|배포 ZIP|[EcoJeju_Agent_Candidate_B_1.zip](submission/EcoJeju_Agent_Candidate_B_1.zip)|
|수정한 핵심 문항|OFFLINE 7/7 및 Mock Live 7/7|
|제품 자료 전환|OFFLINE에서 다섯 경로와 레거시 수량 전환 확인|
|Mac 설치·실행·재시작|PASS|
|기존 활성 MAIN 회귀|248 PASS|
|B.1 배포 검증|일반·-O 각각 66 PASS|
|보안 회귀 무해 fixture|일반·-O 각각 19 PASS|
|Chrome|OFFLINE·Mock 결과 33개, 다운로드 165개|
|Galaxy Book Windows|NOT_VERIFIED|
|실제 GPT 재시험|NOT_RUN_PENDING_APPROVAL, 실제 API 0회|
|Gemini 제품 및 보안 독립 검증|PENDING_REVIEW|
|대회 제출|NOT_READY|

ZIP 해시는 `fd16d66f8327f27154c2c0ed66b6209d20e34744adc571b4d8358106fb42bedf`입니다. 외부 신뢰 기준은 EXTERNAL_TRUST_B1.json에 있으며 수신자는 별도 신뢰 채널의 값과 먼저 대조합니다.

Q03은 제주시 1,294행과 서귀포시 388행을 정의와 날짜를 붙여 병렬로 보여줍니다. Q06은 검증된 비교의 발급 ID를 참조합니다. 이전 자료의 수량 결과를 새 Source의 대화 맥락으로 전달하는 오류를 제거했습니다. 날짜 비교, 무맥락 질문, 환경 우열 제한을 그대로 검사했습니다.

별도 기존 제약이 남습니다. Mock Live에서 레거시 시군별 수거함 수량이 Provider 입력 크기 상한에 걸리는 동작이 원본 B와 B.1에서 동일했습니다. 기존 7.3·7.4 자연어 회귀는 128개 통과, 2개 실패입니다. 원본 B에서 동일 실패를 재현했습니다. 결과를 통과 수치로 포함하지 않았습니다. 재현과 근거는 LIVE_REGRESSION_RESULTS.md에 있습니다.

B.1은 Windows에서 다른 ctime 표현을 처리하면서 동일 파일 ID와 시각·크기 등을 검사합니다. 로컬 fixture로 이 경계를 확인했으며, 실기기 실행과 독립 보안 QA는 인계 상태입니다. 기존 B 보안 Major 두 건의 RESOLVED 판정은 유지됩니다.

별도 사용자 명시 승인 후 이 ZIP의 실제 GPT 재시험을 진행할 수 있습니다. 대상은 핵심 7문항과 자료 전환이며 한도는 USD 2.00, 총 API 30회, 120분입니다. 키와 원장에는 기존 제품의 승인 경로를 적용합니다. 실제 과금은 미확인입니다. 실제 대회 제출이나 원격 배포는 수행하지 않았습니다.
