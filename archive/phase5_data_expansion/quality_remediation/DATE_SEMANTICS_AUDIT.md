# B 날짜 의미 감사

| 항목 | 실제 근거 | 확인 범위 |
| --- | --- | --- |
| instlYmd | 저장 공식 Swagger: 설치 일자 | ISO 날짜 문법; 실제 설치 완료/예정/개소일과의 관계 미확인 |
| regDt | 저장 공식 Swagger: 등록 일시 | YYYY-MM-DD HH:MM:SS 문법; 관측일/갱신일/수정일로 해석 금지 |
| API 조회일 | 저장 manifest 및 요청 ledger의 UTC 취득구간 | 2026-11-13; 시설 사실의 기준일 아님 |
| 개소일·수정일·데이터 갱신일 | 실제 응답 필드 없음 | 생성/추정하지 않음 |
| 포털 메타데이터 수정일 | 공식 페이지 보존 근거 | 개별 시설 갱신일과 구분 |

원본순번116/dataCd838: instlYmd=2026-11-01,regDt=2026-10-30 11:20:21. 문법은 유효하고 취득 시점에는 모두 과거다. 설치일이 등록일보다 이틀 뒤라는 관찰은 재현되지만 설치 뒤에만 등록 가능하다는 문서 계약이 없다. 예정 시설 선등록인지 제공자료 오류인지도 확인되지 않았다.

v2는 syntax_valid=true,installation_after_registration=true,semantic_order_status=DATE_SEMANTICS_UNVERIFIED,invalid_order_asserted=false로 남긴다. 116행 전체에 날짜 관계 미확인을 명시하고, 위1행은 quality_flags에 검토 사유를 추가한다. 나머지 날짜 순서가 관행상 자연스러워도 날짜 의미가 외부 검증된 것은 아니다. 허위행으로 판정하거나 원문 날짜를 변경하지 않았다. 기존 QA의 순서 검사 FAIL은 보존하고 필수순서 가정의 재평가를 요청한다.
