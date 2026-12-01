# 연도·시점 가드 원인과 수정

## 수정 전 실제 원문

`2024년 제주시와 서귀포시 중 어디가 환경 관리가 더 좋아?`

before.json 및 before/YEAR의 5종 파일에서 원래 상태는 UNSUPPORTED이나 참고 SOURCE_PARALLEL이 첨부되고 2025-12-24 제주시1294행/2024-08-23 서귀포388행 카드가 표시됨을 확인했다. 독립 QA P73-ISS-03의 원문·화면도 읽었다.

근본 원인은 기존 날짜 정규식이 연도 뒤 월 숫자를 요구하여 **2024년 단독**을 시점 조건으로 보존하지 못한 것이다. 남은 문자열은 UNPARSED_REQUIREMENT로만 분류됐고, 표시 계층 judgement_pair는 구조화된 시간 거절 플래그만 확인했다. 원래 계산이 2024년 운영 현황을 증명한 것은 아니지만 참고 전체 기록이 요청 연도 결과로 오해될 수 있었다.

## 수정

Query Contract의 temporal_scope가 달력 날짜·연도·범위와 상대 기간·현재 운영·시계열 연산을 의미 슬롯으로 추출한다. 원문 표현을 requested_time_scope/time_scope_evidence에 보존하고 REQUESTED_TIME_SCOPE_NOT_SUPPORTED로 거절한다. SOURCE_PARALLEL의 기존 능력은 FIXED_SOURCE_SNAPSHOT만 수락하며 Source별 날짜 의미는 기존 Registry/원문 parallel_metadata로 검증한다. Registry에 새 날짜나 지표를 추가하지 않았다.

표시 계층도 시간 슬롯과 같은 temporal_scope를 재검사해 플래그가 달라져도 기간 미적용 참고 대체를 금한다. 기존 레거시 수량 합계 진입 경로 역시 기간 요구가 있으면 우회하지 않는다. Runtime/Validator/Smoke가 동일 추출·능력 대조를 사용한다.

등록 일시는 관측일이 아니며 데이터기준일자도 개별 시설 운영 상태를 증명하지 않는다. 특정 연도 숫자를 하드코딩해 차단한 패치가 아니다. 1999/2024/2025/2030, 구분자 날짜, 작년/올해/최근 기간·추이 및 월 단독/단축 연도/계절을 새 테스트로 다룬다. 단, 자연어 시간 표현 전체를 완전하게 해석하는 범용 NLU라는 주장은 하지 않는다.
