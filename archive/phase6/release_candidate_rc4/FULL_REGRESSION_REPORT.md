# 전체 회귀: 실패를 보존한 실제 결과

기존 원본 회귀 1818건: 1776 PASS / 42 FAIL / 0 ERROR / 0 SKIP. 신규 계약31/31 PASS(일반·-O 각각), 무결성60/60 PASS(일반·-O 각각), 추출본54/54 PASS(일반·-O 각각). 새 dialog AppTest8건: 6 PASS / 0 FAIL / 2 ERROR. 반복 실행을 신규 테스트로 이중 집계하지 않는다.

|그룹|실제 결과|원인/처리|
|---|---|---|
|기존 원본40개 suite|1776 PASS/42 FAIL/0 ERROR/0 SKIP (총1818)|최종1회씩만 집계. 아래4개 과거 +38개 UI 계약 차이|
|신규 Query/CSV/Trace/차트31|31 PASS/0 FAIL|일반과 -O 각각 같은31개. 반복을62개 신규로 계산하지 않음|
|신규 dialog AppTest8|6 PASS/0 FAIL/2 ERROR|두 건은 실제 AppTest dialog fragment/stale widget tree 제약. PASS로 바꾸지 않음|
|추출본 기능54|54 PASS 일반 및 -O|기존 Rule5/Responses Mock5·7지표 raw oracle·다운로드·임시 승인 원장·Source/완료·보안|
|무해한 Manifest/파일 fixture60|60 PASS 일반 및 -O|누락/추가/변조/링크/경계/최적화. 보안 독립 PASS 아님|
|실제 브라우저|118개 화면·260개 다운로드|5해상도·OFF/ON·모바일 반복·검색·오류/Live gate|

과거4 FAIL:
1. 과거 면적 오답을 기대하는 test_issue_001_regression_hole_with_cleanhouse_keyword. 올바른 UNSUPPORTED 유지.
2. test_15_operating_ledger_readonly_state:7개 고정 기대 vs 실제8개 소비 이력. 원장을 바꾸지 않음.
3. test_canonical_unknown_id_blocks_before_provider:승인08을 미등록으로 기대 vs 이미 소비. 실제 생성 전 차단 유지.
4. test_export_bytes_unchanged_by_design:서로 다른 실행 nonce/Result ID의 bytes 완전 동일 기대. 실행 식별자를 고정하지 않음.

추가38 FAIL:37건은 항상 생성되던 popover 내부 question/example 위젯 및 popover 타입을 바로 찾는 과거 AppTest, 1건은 st.bar_chart 프로토콜을 직접 찾는 테스트. 새 공식 dialog는 명시적으로 열어야 하고 Altair layer는 직접 값 라벨을 제공한다. 기능 기대를 완화하거나 QA 원본을 수정하지 않았다. 정확한 각 ID·메시지는 evidence/all_source_regression_summary.json이다. 이38개를 모두 과거 Legacy로 합치거나 PASS로 바꾸지 않는다. 독립 QA의 계약 마이그레이션 판정이 필요하므로 전체 회귀 CLEAN/PASS는 선언하지 않는다.

QA 출력 자기참조는 별도 이력이다. phase0 전체 snapshot 후 그 안에 자기 출력10파일을 추가해 added로 잡힌 구조(기존 FOUR_FAILURES_ROOT_CAUSE.md). 이번엔 QA 원본 쓰기를 차단하고 별도 RC4 출력으로 격리했다. 해당 원본 출력 경로를 직접 실행해 바꾸지 않았으므로 이전5번째 FAIL을 이번 PASS로 치환하지 않는다. 보호 목록을 축소해 합격시키지 않았고 별도67,671개 보호 원본 전후 SHA로 변경/누락/추가0을 확인했다.

초기 실행 오류도 보존: Manifest60을 -S 없이 실행한 최초 결과는10PASS/40FAIL/10ERROR(격리시작 가드가 올바르게 차단). 올바른 -I -S 명령60PASS. QA94 출력 루트 이동 시 ledger_worker.py 미복사로 초기7실패였고 원본 worker를 그대로 별도 폴더에 복사 후93PASS/1과거FAIL. 신규31의 첫 차트 spec 검사 위치오류30PASS/1ERROR는 실제 Altair layer의 동일 axis 계약을 확인하도록 driver를 수정해31PASS. 원본 QA 기대값·입력 수정0.

실행 도구: tools/run_offline_suites.py run_regression.py regression; tools/run_offline_suites.py run_remaining.py; tools/run_offline_suites.py tools/run_current_source_suites.py; tools/run_contracts.py [--optimized]; tools/run_integrity.py; tools/run_release_verification.py. logs/xml/json/guard/명령을 같은 산출물에 보존했다. Guard는 네트워크·.env.local 읽기·원본 쓰기·실제 원장 쓰기를 차단하고 test DB만 사용한다.
