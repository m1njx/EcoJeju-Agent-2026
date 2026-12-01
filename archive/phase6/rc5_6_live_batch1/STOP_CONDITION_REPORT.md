# 중단 조건 및 세션 종료

최종 Batch1 판정 `PASS`, 중단 코드 `없음 — 승인된4문항 종료`, 평가 원장 상태 `COMPLETED`다. 승인된1차 종료 후 추가 요청을 시작하지 않는다.

|조건|적용|
|---|---|
|총16회/출력600/예약$0.11/사용자 토큰200,000|기존 질문별 cap+배치 cap. 실제 적용 예약토큰112,000으로 더 엄격|
|인증·모델 접근 오류|GET1회에 포함, HTTP200 및 모델 목록 조건 전에는 질문 grant 미발급|
|Source/Metric/필터/계산/Tool/Finish 불일치|기존 Runtime FAIL-CLOSED 후 부모 검증까지 실패하면 즉시 종료|
|usage 누락/불일치·API 오류·Timeout|원시 오류 저장 없이 진단코드 기록, batch HALTED, 자동 재시도0|
|보호 원본 변경|매 문항 전후 전체 보호 snapshot 비교. 최종 PASS|
|원장 재사용/중복|SESSION_STARTED·LIVE_STARTED 배타 생성, 외부 원장 UNIQUE/STARTED 실행 결속|
|다음 Batch|NOT_AUTHORIZED. Q5~Q7 grant0, 실행0|

보호 파일 내용 91,787개 비교와 비밀 파일 metadata 확인에서 허용되지 않은 차이 0건이다. .env.local 내용 직접 열람/출력 없이 신뢰 로더만 사용했다. API 키/헤더 노출 검사는 새 산출물만 안전한 패턴으로 검사하며 실제 키 문자열을 꺼내 대조하지 않는다.

과거 RC1~RC5·Live-08 승인·운영 approvals.sqlite3·DATA/QA/Playbook은 보존한다. 새로운 ZIP·MAIN 수정·공공데이터 API·push·배포·대회 제출0회. 예산 잔여량을 추가 질문이나2차 실행 권한으로 사용하지 않았다.
