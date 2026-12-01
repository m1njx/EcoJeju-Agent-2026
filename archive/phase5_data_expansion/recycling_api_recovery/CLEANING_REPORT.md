# B 정제와 재현

원본 JSON 페이지2개를 그대로 보존했다. 신규 B 가공 파일만 다음 위치에 작성한다.

- phase5_data_expansion/processed/recycling_center_15109194_normalized.json
- phase5_data_expansion/processed/recycling_center_15109194_normalized.csv

JSON은 original(원문9필드/유형/값 그대로),source(파일·SHA·페이지·페이지내순번·전체순번),normalized(시군구·지역후보·후보코드·운영시간파생·CRS/경계상태),quality_flags로 구성한다. CSV는 원문필드에 출처와 후보/플래그 파생컬럼을 추가한다. 빈 문자열과0을 구분한다. 원문주소에 시명을 덧붙이거나 존재하지 않는 센터명을 생성하지 않는다.

명시적 변환: 문자열 NFC/양끝공백 후보, 주소근거가 있는 연 동8행만 연동 별칭 후보, 문서화한 운영시간문자열의 시각/지속시간 파싱. 좌표·설치일·등록일 원문은 유지하며 수치/날짜는 검사할 때만 파싱한다. 결측·정보없음·중복후보·좌표범위이탈·등록/설치순서 검토를 플래그로 남긴다. 삭제·임의좌표보정은0건이다.

실행: python3 phase5_data_expansion/recycling_api_recovery/scripts/prepare_b.py. 같은 입력으로2회 실행해 신규CSV·JSON·프로파일의 SHA-256이 모두 일치했다. 실제 해시는 evidence/determinism.json에 있다. 날짜 기반 런타임 값은 가공본에 넣지 않고 고정 원본 manifest의 취득시점만 검사에 참조한다. 원본순번과 원문값은 전수 대조 테스트로 확인한다.

기존 A/C 정제기는 실행하지 않았다. 기존 A/C 파일과 상위 문서의 해시는 전후 일치한다. 상위 기존 최종 보고서를 현재 상태로 덮어쓰지 않고 이번 복구 기록을 분리했다.
