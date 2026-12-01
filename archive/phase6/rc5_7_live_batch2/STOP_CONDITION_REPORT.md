# 중단 조건 및 세션 종료

Batch2 최종 `PASS`, 중단 코드 `없음 — 승인된3문항 종료`, 원장 상태 `COMPLETED`다. 추가 문항/배치/새 승인 자동 발급·재시작0이다.

|조건|강제 방법|
|---|---|
|12회/출력600/예약$0.09|질문별 scope와 별도 배치 원장으로 요청 직전 원자 검사. 인증도 계수|
|예약토큰 상한|Q5/Q6/Q7의29k/29k/30k, 총88k와 prior61,910+현재≤200k 검사|
|가격/모델/승인/원장 오류|불일치 시 첫 API 전 또는 다음 요청 전 거절|
|API/HTTP/Timeout/usage 오류|안전 코드만 저장하고 HALTED, 재시도/다른 모델/Offline 성공 대체 금지|
|Source/Metric/필터/품질/Tool/Oracle/Finish 불일치|기존 Runtime FAIL-CLOSED와 추가 부모 검증, 다음 질문 거절|
|비교 부당 완료|Q7 기대LIMITED와 정의·시점·행별Source·제한 설명/실계산 참조 요구|
|보호 원본 변경|문항 전후 전체 보호 snapshot 대조, Batch1 DB 별도 포함|
|중복/동시 실행|새 UUID·UNIQUE·BEGIN IMMEDIATE·STARTED 실행/PID 결속·세션 marker|

최종 보호 내용 파일 91,892개 대조 결과 `PASS`, 비허용 차이 0건이다. 운영/Live08/Batch1 DB·MAIN·RC1~RC5·DATA/QA/Playbook 원본을 바꾸지 않았다. .env.local은 직접 열람 대신 신뢰된 로더만 사용했고 보존 검사는 내용 아닌 metadata다.

예산 잔여로 추가 질문을 실행하지 않았다. Q5/Q6 지원 질문은 정확한 COMPLETED만, Q7은 계약에 따른 LIMITED만 기대값으로 인정했다. 문항별 실제 판정·실패/미실행은 QUESTION_RESULTS와 안전한 JSON에 구분했다. 새ZIP·push·배포·대회 제출·공공데이터 API0회다.
