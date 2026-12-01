# EcoJeju-Agent Candidate B.2.1 최종 수정

**자체 QA PASS_WITH_MINOR**. 이전 동결본에서 별도 작업 사본을 만들어 도구 결과 중복 전송, 배포 메타데이터, 심사용 15쪽 기획서를 정리했습니다.

|항목|판정|
|---|---|
|B2_1_SELF_QA|PASS_WITH_MINOR|
|PROVIDER_20KB_FIX|PASS|
|RELEASE_METADATA|PASS|
|PDF_FINAL_AUDIT|PASS|
|REAL_GPT_LIVE|NOT_RUN_PENDING_APPROVAL|
|INDEPENDENT_QA|PENDING|
|WINDOWS_NATIVE|DEFERRED_BY_USER|
|SUBMISSION_READINESS|NOT_READY|

|실제 모의 요청 세 번째 턴|B.2 직렬화 바이트|B.2.1 직렬화 바이트|CSV 검산 합계|
|---|---:|---:|---:|
|제주시 지역별 재활용 수거함|23,584|16,811|3,753|
|제주시 지역별 종량제 수거함|23,576|16,807|2,603|
|한림읍 재활용 수거함|12,492|11,275|188|

제주시 두 수량 질문의 26개 지역별 결과와 한림읍 70행·188개가 원본 CSV와 일치합니다. 검증된 결과는 동일한 도구 호출 ID의 출력으로 한 번 전달하며 20,000바이트 한도를 계속 적용합니다. 진짜 초과 요청은 모의 전송 전에 거절했습니다. Q03/Q06의 결과·대화 참조와 Source·Metric·기준일을 대조했습니다.

B.2의 앵커는 Candidate B 시점 payload 1,123,749바이트를 표시했으나 실제 B.2는 1,124,676바이트였습니다. 새 앵커는 실제 payload 1,125,073바이트와 114개 구성 파일을 기준으로 생성했습니다. 새 런처는 크기가 틀릴 때 먼저 중단하고 정식 SHA-256 검사도 이어서 수행합니다.

Chrome의 핵심 7문항은 OFFLINE·MOCK LIVE 각각 통과했고, 전체 기본 브라우저 회귀의 다운로드는 185개입니다. 기존 자연어 테스트 2건은 맥락 없는 질문을 제한하는 현행 계약에서 그대로 실패했습니다. Mac에서 최종 ZIP을 청정 환경에 설치하고 재실행을 확인했습니다.

기존 보안 Major 2건은 B.2 독립 감사의 RESOLVED 판정을 명시했습니다. B.2.1의 보안 자체 회귀와 독립 재검토는 구분합니다. 실제 OpenAI API 요청 0회이며 Windows 네이티브 실행은 사용자 지시에 따라 보류했습니다. Baseline A, Candidate B, B.1, B.2의 동결 해시를 확인했습니다.

- 실행 ZIP `submission/EcoJeju_Agent_Candidate_B_2_1.zip` · SHA-256 `14597d44d619a3190c94bd3b09b4c56ea0f942b552cb9775c9b2decb46e993ad`
- 기획서 `submission/EcoJeju_Agent_Candidate_B_2_1_proposal.pdf` · SHA-256 `6d955c946d71d8aa2f85ecbee7d90a97cc0b4c6d95ee8058ebd71509661c8f51`
- 검증 자료 `REGRESSION_REPORT.md`, `SECURITY_REPORT.md`, `PDF_FINAL_AUDIT.md`
