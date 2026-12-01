# 동결 B.2.2 실제 GPT LIVE 브라우저 검증

판정 **FAIL**. 모델 `gpt-5.6-luna`, 승인된 동결 ZIP `a6ce80d0348c9db483fb4b71494aca7cb39087cb6efde07f2c9d422d974dca3b`. 새 사용자 승인과 신규 독립 원장으로만 실행했습니다.

|문항|검증 의도|상태|원장 요청|HTTP|판정|
|---|---|---|---|---|---|
|Q01|제주시 등록 현황|COMPLETED|3 · 실제 모델|200, 200, 200|PASS|
|Q02|한림읍 시설 등록 현황|COMPLETED|3 · 실제 모델|200, 200, 200|PASS|
|Q03|두 도시 자료의 병렬 분석|LIMITED|3 · 실제 모델|200, 200, 200|PASS|
|Q04|지원되지 않는 2024년 조건|UNSUPPORTED|0 · API 0|-|PASS|
|Q05|환경 관리 우열의 제한|UNSUPPORTED|0 · API 0|-|PASS|
|Q06|Q03 기준일 후속|LIMITED|3 · 실제 모델|200, 200, 200|PASS|
|Q07|가까운 시설 질문|UNSUPPORTED|0 · API 0|-|PASS|
|Q08|지역별 재활용 3,753|ERROR|1 · 실제 모델|미확인|FAIL|
|Q09|지역별 종량제 2,603|-|0 · API 0|-|미실행|
|Q10|한림읍 수량 188|-|0 · API 0|-|미실행|
|Q11|수량 후 인구 43행|-|0 · API 0|-|미실행|
|Q12|빈 입력 오류 안내 후 재질문|-|0 · API 0|-|미실행|

실제 질문·Tool IDs·Source·Metric·Run 참조·토큰·파일 해시는 `evidence/progress.json`에 기록했습니다. `evidence/downloads/Q*/`에는 실제 제품의 분석 CSV, 정비 CSV, 계획 JSON, 실행 Trace JSON, 요약 Markdown이 있습니다. 통과 문항에 연결해 확인한 파일은 35개입니다. 브라우저 오류 관측 0건. 요청의 일부가 한도·오류로 정지했다면 `PRODUCT_ANALYSIS_REJECTED`와 원장 중단 코드 `LEGACY_QUANTITY_COMPLETION_INVALID`를 구분합니다.

Q03/Q06의 자료별 기준일과 원래 비교의 Run 참조를 확인했습니다. 이후 Q08의 첫 요청에서 중단함에 따라 수량 결과의 LIVE 완료, 인구 전환, LIVE 질문 반복은 검증하지 못했습니다.

## Q08 중단 원인

13번째 신규 원장 슬롯에서 `PROVIDER_TIMEOUT`, HTTP 상태와 토큰은 미기록입니다. 상위 UI는 `LEGACY_QUANTITY_COMPLETION_INVALID`로 종료했고 세션을 HALTED 처리했습니다. B.2.2의 레거시 `contracts.Limits.call_timeout` 기본값은 3.0초이며, `Agent.run`이 이 값을 작업 스레드 대기와 HTTP 전송에 전달합니다. 일반 다중 출처 Bridge가 요청에 넘기는 값은 10초입니다.

실패 요청의 예약액과 출력 상한으로 역산한 요청은 2,899바이트이며 동일 질문을 시작한 무과금 모의 HTTP에서도 2,899바이트를 관측했습니다. 20KB 거절은 해당 요청에서 발생하지 않았습니다. 검증된 격리 payload에서 실제 HTTP 함수의 오프너만 로컬 스텁으로 대체해 3.0초 인자·작업 스레드의 정책 허용 범위를 확인했습니다. 스텁이 `TimeoutError`를 내도록 하면 동일한 원장 오류와 HALTED가 재현됐습니다. 성공을 반환하는 스텁으로는 3회 모의 왕복과 3,753개를 확인했습니다. DNS·TLS·전송 지연의 원격 원인은 HTTP 증거 부족으로 미확인입니다. `evidence/timeout_probe.json`에 비교를 보존했습니다.

상대 비교와 근접 검색 등의 검증되지 않은 계산을 제한했습니다. 유료 HTTP 오류를 의도적으로 유발하는 추가 시험은 없었습니다.
