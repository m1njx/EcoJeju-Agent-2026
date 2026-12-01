# RC5 실제 회귀와 활성 계약

|실제 실행 묶음|PASS|FAIL|ERROR|SKIP|
|---|---:|---:|---:|---:|
|기존 원본 40스위트 /1818건|1776|42|0|0|
|활성 MAIN 단위·계약·AppTest|57|0|0|0|
|활성 편집 Chrome (37+물리닫힘2)|39|0|0|0|
|추출 RC5 기능·Mock·7지표·보안 계약|54|0|0|0|
|같은 추출본 python -O 반복|54|0|0|0|
|무해한 패키지 무결성 fixture|16|0|0|0|

추가 조건 검사: MAIN의 -O 명시 조건 13개, Flag 9개, 실제 RC5 화면 62개/HTTP 파일170개/편집10개, 추가 UX8개, 오류 후 버튼20개·복구 HTTP 파일20개. 이 조건·화면·파일 수를 pytest 테스트 수에 더하지 않는다. -O 반복54개를 새로운 고유54개로 합산하지 않는다.


과거 원본 기대값을 수정하지 않고 전체1818건을 재실행했다. 42 FAIL은 기존 UI 편집기37·차트1·과거 조건4이며 최신 실패 집합이 기존 MIGRATION_MAP과 정확히 일치한다. 별도 활성57/39 실행으로42개 목적을 연결했다. 이는 원본1818건이 PASS로 바뀌었다는 뜻이 아니다. `canonical_regression.json`도 결합 PASS 수가 아닌 매핑 감사로 표시한다. 원본 실패·과거 QA 자기참조 이력은 그대로 보존한다.

활성 목록은 `ACTIVE_TEST_PLAN.json`이다. Unit57은 new_unit.xml56 +display_unit.xml1이며 AppTest8과 RC4 계약31 등을 포함한다. Chrome39는37개 UI 목적과 AppTest 대응2개다. RC41-QA-01 보완은 새 소유 browser_driver.py에서 ERROR 후5개 라벨을 모두 검사하고, 실제 RC5에서도20개 개별 부재 검사를 수행했다. 원본 RC4.1/QA 테스트는 수정하지 않았다.

DATA 초기 실행은 출력 격리 helper 복사 누락으로 pytest 수집 전 종료1이었다. initial_data_harness_error에 보존했다. 같은 기존 helper를 RC5 소유 tools에 복사하고 원본 입력/기대값/보호범위 그대로102/102 통과했다. 제품 수정이나 테스트 축소가 아니다. 라이선스 부가 수집기의 첫 실행은 symlink resolve로 전역 Python metadata181개를 관찰해 별도 보존했으며, 실제 venv 경로로 수정한 결과37개(고정 의존성36+pip)를 확인했다. 실제 설치/54검증은 처음부터 새 venv prefix였으며 변경하지 않았다.

핵심 원본 묶음: 후보100·질의93·후보QA87·질의QA90·운영QA87·통합57·Citrus24·DATA102 모두 기존 정상 범위를 유지했다. 나머지 Provider·Source·Completion·승인 원장 경합/재사용 및 API 차단 테스트도1818 원본 실행에 포함된다. 테스트 DB/출력은 RC5 scratch로 격리했다. 실제 운영 원장을 소비/수동 변경하지 않았다.

재현 명령(프로젝트 root):
- `python3 -I -B phase6/release_candidate_rc5/tools/run_offline_suites.py run_regression.py regression`
- 같은 wrapper로 `run_remaining.py`, `tools/run_current_source_suites.py`
- `tools/run_new_unit.py`, `tools/run_display_unit.py`, `tools/run_optimized.py`
- `tools/start_instrumented.py false/true` 기동 후 `tools/run_migration_browser.py early` 및 `late`, `tools/merge_migration.py`
- `tools/canonical_regression.py`

짧게 적은 tools 경로에는 모두 `phase6/release_candidate_rc5/`를 붙인다. 원본1818 결과는 각 XML·명령 run.json에 있다. 독립 RC5 품질 인수는 PENDING_REVIEW, 보안은 SECURITY_QA_PENDING이다.
