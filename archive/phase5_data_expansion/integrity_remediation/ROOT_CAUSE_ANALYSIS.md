# 근본 원인 분석

수정 전에 QA 코드를 바이트 그대로 전용 격리 루트에 복제해 실행했다. 45개 중36 PASS/9 FAIL을 재현했다. 수정 후 같은 코드·기대값은45 PASS/0 FAIL이다. source QA를 직접 실행해 쓰지 않았으며 원문코드 동일성은 before_45.json,after_45.json의 qa_code_byte_identical에 있다.

Major LQA-01: files는 필수 무결성 증거였지만 validate_inputs가 호출자 목록만 반복했다. files=[]면 0회 비교 후 성공했고 evaluate는 실제 A 원문↔정제행 대응을 검사하지 않았다. 결과387/389가 정상처럼 반환됐다. 증거 목록 삭제가 검증 강도를 낮추는 비단조적 계약이다.

Major LQA-02: files로 검증한 원본과 raw_files로 조회하는 원본의 역할/Source ID가 연결되지 않았다. EXISTING 포인터를 A로 바꾸면 정상인 A 바이트 해시를 검증하고도 제주시2025라는 고정라벨을 붙였다. 출처 선택과 실제 계산 입력의 분리 문제다.

관련 Medium LQA-03/04도 처리했다. evidence에는 정확한 필수7키만 허용하며 빈/위조source_id,unit,filters 등 추가키는 명시 거부한다. 결과에 검증한 Source ID·버전·SHA·행수·계산·단위·시점·지역·주의문·품질요약을 결합한다. 9개 실패는 독립 Major9건이 아니라 위2개 공통원인과 요청/출력2개 계약 문제다.

신뢰 기준은 integrity.py의 TRUSTED_CONTRACT.json SHA 상수다. 이는 공급자 서명이 아니라 이번 고정 입력 검산 후 배포하는 로컬 계약이다. 외부 metadata가 스스로 필수검증집합을 바꾸거나 신규Source를 자동 승인할 수 없다. 새로운 공식판은 별도 검증·명세·앵커 변경 검토가 필요하다. 코드와 앵커 상수까지 함께 임의 변경 가능한 환경을 방어하는 디지털서명 체계라고 주장하지 않는다.
