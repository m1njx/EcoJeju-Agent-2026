# Candidate B.2 LIVE 스레드 권한 핫픽스

**자체 QA PASS_WITH_MINOR**. 동결 B.1을 정식 검증한 별도 사본에서 B.2를 만들었습니다. 배포 ZIP은 [EcoJeju_Agent_Candidate_B_2.zip](submission/EcoJeju_Agent_Candidate_B_2.zip)이고, SHA-256은 `1067b5ee7b18dc8fdfc3c1d748c239272bbd6535ebdad26db3d2461e4ea5de74`입니다.

승인된 질문의 두 원장이 예약에 성공한 뒤에만 레거시 작업 스레드의 현재 HTTP 호출에 권한을 부여합니다. 정상 종료, 예외, 지연 작업 취소 또는 만료 시 새 DNS·연결을 허용하지 않습니다. 키 로딩과 계산 스레드는 각각 기존 검증·데이터 경로를 사용합니다.

|항목|판정|
|---|---|
|THREAD_CONTEXT_FIX|PASS|
|QUANTITY_ANALYSIS|PASS|
|CROSS_SOURCE_TRANSITION|PASS|
|SECURITY_REGRESSION|PASS|
|B2_SELF_QA|PASS_WITH_MINOR|
|REAL_LIVE_E2E|NOT_RUN_PENDING_APPROVAL|
|SUBMISSION_READINESS|NOT_READY|

외부 호출을 로컬 스텁으로 바꾼 실제 제품 서비스에서 B.1 실패를 재현하고 B.2가 한림읍 70행의 수거함 188개를 반환하는 것을 검증했습니다. 같은 세션의 다음 질문은 인구 Source로 전환해 43행을 반환했습니다. 제주시의 행을 합산한 독립 검산값은 483,966명입니다. Chrome에서 OFFLINE 7/7, MOCK LIVE 7/7과 이어지는 자료 전환을 검증했습니다. 최종 ZIP의 설치 직후 확인을 포함해 다운로드 175개를 보존했습니다.

기존 자연어 회귀 2건은 계속 실패합니다. 제주시 지역별 수거함 합계의 모의 Provider 세 번째 요청도 23,584바이트로 20,000바이트 제한을 초과합니다. 이번 수정은 수량 지표와 안전한 입력 한도를 보존합니다. 인구 데이터는 도 전체 43행에서 제주시를 읽을 수 있으며, 제주시만 필터링하는 두 질의 표현은 기존과 같이 미지원입니다.

B.1 480개, Candidate B·Baseline A 1108개, B.1 LIVE 증거 74개와 payload 데이터·메타데이터 32개의 해시를 재확인했습니다. Candidate B 보안 Major 2건은 기존 RESOLVED 판정을 유지합니다. B.2 독립 QA는 PENDING_REVIEW, Windows는 미실행 보류, 실제 OpenAI API 호출은 0회입니다.
