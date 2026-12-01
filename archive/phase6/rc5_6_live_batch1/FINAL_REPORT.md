# RC5.6 실제 Live Batch1 결과

**BATCH1_LIVE=PASS**. 이번 사용자 승인 범위의1차4문항만 실행했으며 2차는 NOT_AUTHORIZED다. 실제모델 `gpt-5.6-luna`, Provider LIVE의 결과와 원본 Oracle를 대조했다. 문항별 판정은 QUESTION_RESULTS에 있다.

전체 API 13회 = 무료 인증1회 + Responses 12회. HTTP200 13건, 실제 모델usage 12건. 보고 input 11,385/output 346/total 11,731토큰. 예약대리토큰 61,910, 로컬 예약 **$0.0391640 / 승인$0.11**다. 전체 요청16회·출력600·사용자예약ceiling200,000을 지켰고 최종 계획의 더 엄격한112,000토큰을 적용했다.

실사용량 기준 추정은 기존 예약 단가로$0.0053844, 공식 기본 단가로$0.0026922다. **실제 청구액은 계정 청구 내역 미조회로 미확인**이며 로컬 예약액이 절대적인 청구 상한은 아니다. 실패/재시도 요청을 숨기지 않았고 자동 재시도/자동 재시작0회다.

Oracle: 제주시1,294행/26지역, 한림읍70행/단지명빈칸1, 서귀포388행/17지역, 도움센터116건과108현재명칭+8검토대기를 원본에서 확인했다. 종량제2,603과 재활용3,753은 다른 컬럼의 합이며 추가 Live 질문 없이 독립 재계산으로만 대조했다. 새 데이터 수집/공공데이터 API 호출0회다.

기존 검증 Runner의 Manifest106파일 검사·readonly staging·Provider/Registry/Query Intent/완료/exports 검증을 보존했다. 신규 관측 hook은 요청별 상태/usage/함수Call ID를 기록하고 추가 배치 상한만 강제했다. LLM 공개 Tool이 실제 Python 결과를 호출한 사실과 최종 답변의 결정적 작성 방식을 구별한다. HTTP200만으로 성공을 판정하지 않았다.

새 평가DB/UUID 승인만 사용했으며 기존 Live-08·운영 원장을 재사용/변경하지 않았다. 실제 키는 신뢰된 로컬 로더로 메모리에 주입했고 AI의 직접 파일 열람·키 평문 출력·로그/보고서/Trace 삽입은 없었다. `.env.local`의 존재 여부만으로 AUTH_READY를 선언하지 않고 이번 GET HTTP200과 모델등재를 확인한 후 실행했다.

보호 내용 파일 91,787개 전후 대조 `PASS`. MAIN/RC1~RC5/DATA/QA/Playbook/기존Live 증거/운영원장 변경0, 새ZIP·push·배포·대회제출0이다. 자체 신규 가드17개 정상/-O 검사와Mock래퍼4문항은 실제 Live 증거와 별도로 보존했다. 전체 역사적 Agent/UI 회귀·브라우저·Windows 실행을 이번에 재수행했다고 주장하지 않는다.

|상태|판정|
|---|---|
|Batch1|PASS|
|Batch2|NOT_AUTHORIZED / NOT_EXECUTED / UNVERIFIED|
|전체7문항 REAL_LIVE_VALIDATION|PENDING — 1차 결과만 확보|
|이번 증거/래퍼 독립 QA|PENDING_REVIEW|
|SECURITY_INDEPENDENT_QA|PENDING|
|WINDOWS_RUNTIME|NOT_VERIFIED|
|SUBMISSION_READINESS|NOT_READY|

중단 사유: 오류 없이 승인된1차 종료. 남은 요청/예산으로2차 또는 새 질문을 실행하지 않았다. Gemini 인계서는 API 재호출 없이 증거를 재검증하도록 작성했다.
