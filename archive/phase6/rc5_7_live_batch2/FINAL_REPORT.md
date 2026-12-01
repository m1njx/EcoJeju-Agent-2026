# RC5.7 실제 Live Batch2 결과

**BATCH2_LIVE=PASS**, 이번 Q5~Q7의3문항만 새 승인·전용 원장으로 실행했다. Batch1 독립 QA PASS를 읽기 전용으로 확인했고 과거 승인이나 잔여비용/호출 수를 전용하지 않았다. 이번 새 부모 승인 ID `ECOJEJU-EVAL-RC57B2-40094b94c66b497c93ce71d173e656f9`다.

이번 API **10회 = 인증 1 + 모델 9**, HTTP200 10건, 실제usage 9건이다. input 9,644/output 297/total **9,941토큰**, 예약대리 **49,006토큰**, 로컬 예약 **$0.0304024 / 승인$0.09**다. 출력600·전체API12회와 예약토큰88,000(사용자global200,000 이내)을 지켰다. 실제 청구액은 NOT_VERIFIED이며 예약금액이 절대 청구 상한은 아니다.

Q5는 원문 지역별 값 전부·합116·현재명칭108/대기8 분리를, Q6는 인구43행 전수·483,966/178,151명·원본행/기준연월을 검산했다. Q7은 출처/정의/시점 차이의 LIMITED와 실제 병렬 계산1,294/388·현재 실행 Finish 참조를 검사했다. 지원 질문의 잘못된 지표 대체·무조건 동등 비교·임의 지역배정을 허용하지 않았다. 문항별 실제 판정은 QUESTION_RESULTS에 구분했다.

기존 검증 Runner의 Manifest106파일→readonly staging→LIVE Provider→Registry/Query/Tool/Completion/exports 경로를 유지했다. 새 래퍼는 안전 HTTP 관측과 추가 배치 cap만 붙였고 MAIN을 바꾸지 않았다. 실제 모델이 catalogue/evaluate/finish를 선택한 증거와 결정적 Python 계산·최종 설명을 연결했다. HTTP200만으로 성공을 선언하지 않았다. Mock3문항·신규가드20개 정상/-O는 별도 증거다.

Batch1+Batch2 실제 성공 범위는 **7/7**. 합계 API 23회, 모델 21회, usage 21672토큰, 예약대리 110916토큰으로 global200,000 이내다. 배치별 비용/요청 상한은 별개로 유지했고 더 실행하지 않았다.

보호 내용 파일 91,892개 전후 `PASS`. 운영/Live08/Batch1 DB·MAIN·RC1~RC5·원본 DATA/QA/Playbook 변경0, 키 평문/헤더 기록0, 추가 공공데이터 API·새ZIP·push·배포·제출0이다. 실제 키는 기존 신뢰된 로컬 로더로만 메모리 주입했고 AI가 .env.local을 직접 열람/출력하지 않았다.

|게이트|상태|
|---|---|
|BATCH2_LIVE|PASS|
|SEVEN_QUESTION_LIVE_COVERAGE|7/7 실제 자체 검증 성공|
|BATCH1_INDEPENDENT_QA|기존 PASS 보존|
|BATCH2_INDEPENDENT_QA|PENDING_REVIEW|
|WINDOWS_RUNTIME|NOT_VERIFIED|
|SECURITY_INDEPENDENT_QA|PENDING|
|SUBMISSION_READINESS|NOT_READY|

중단 코드: 없음 — 승인된3문항 종료. 새 API를 요청하지 않는 Gemini 인계서를 작성했다. 전체 역사적 Agent/UI 회귀·브라우저·실Windows를 이번에 재실행한 것으로 주장하지 않는다. 이번 자체 결과만으로 독립 보안·최종 제출 승인을 선언하지 않는다.
