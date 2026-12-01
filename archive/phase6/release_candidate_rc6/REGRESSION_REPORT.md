# 실제 회귀 결과와 범위

| 검사 | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|
| 신규 제품 단위 | 42 | 0 | 0 | 0 |
| python -O 반복 | 42 | 0 | 0 | 0 |
| 선정한 현행 활성 회귀 | 248 | 0 | 0 | 0 |

배포본 검증: `{'tests': 54, 'passed': 54, 'failures': 0, 'errors': 0, 'mock_cases': 5, 'mock_tool_calls': 13, 'actual_api_calls': 0, 'runtime_root': '/private/var/folders/pc/1hfjv8gs17vc4qcl1h6phjs40000gn/T/ecojeju-rc6-rrui48zt/package', 'python_prefix': '/private/var/folders/pc/1hfjv8gs17vc4qcl1h6phjs40000gn/T/ecojeju-rc6-clean-02hwka76/venv', 'playbook_loaded': False, 'cases': {'normal': {'status': 'COMPLETED', 'denominator': 1294}, 'unsupported': {'status': 'UNSUPPORTED', 'denominator': None}, 'comparison': {'status': 'LIMITED', 'denominator': 1294}, 'quality': {'status': 'COMPLETED', 'denominator': 70}, 'multistep': {'status': 'COMPLETED', 'denominator': 70}}, 'status': 'PASS', 'manifest_sha256': 'cac74fb8c16be058168b39faa9945ab4e5b9e0a8c1bcb580e1def882e1622529'}`. 별도 무결성 단위: `{'tests': 12, 'failures': 0, 'errors': 0, 'actual_api_calls': 0}`. Chrome주검사 82 + 보충 19기록, 파일다운로드 415개. 반복 검사·브라우저셀·파일 수를 고유 단위 테스트 수에 합산하지 않았다.

명령: `python3 -B phase6/release_candidate_rc6/tools/run_tests.py unit|optimized|regression`; 무결성은 반드시 `python3 -I -S -B phase6/release_candidate_rc6/tools/test_integrity.py`. 배포본은 외부 verify_release의 verify 명령, Chrome은 tools/browser_rc6.py 각폭 및 browser_supplement.py. 실제 원시로그/XML/JSON을 evidence에 보존했다.

활성 목록은 tools/run_tests.py의SUITES로 고정했다. UI57, 기존안정화39, 생산통합57, 기존Live55, 로컬Flag40의 합248을 선정했다. 이번 제품단위42은 총량원장·재사용·경합·실패/한도·Mock Live·단일자료Live Bridge·Windows ACL모의를 포함한다. 기존 UI원본·QA 기대값은 수정하지 않았다.

역사적1775PASS/43FAIL(42개구UI/상태+고정해시)·Legacy/승인소비시점/UUID·QA출력자기참조는 이전보고와 원본으로 보존한다. 이번 선택활성 검사를 저장소전체/역사적전체PASS라고 표현하지 않는다. 과거42구조 테스트를 삭제/skip/xfail하지 않았다. 전체저장소 재수집은 이번 릴리스 활성 검증 범위 밖이다.

개발 중 실제 실패도 보존했다: 초기Dialog잔존 재현→제품editor에서fragment계산 제거; 잘못된격리옵션으로 무결성실행3ERROR→정확한-I-S명령 통과; 동일출력폴더 재사용 안전거절→새 출력폴더; PDF용Brotli 미설치→제작도구전용 설치. 이 실패들을 최종 기능PASS로 숨기지 않는다. 원본 보호/운영원장은 fixture로 대체해 실제 원본을 수정하지 않았다. -O의pytest경고1건은 런타임 assert 미실행경고이며 핵심조건은 명시적 require/예외다.


## 최종 빌드 보완과 범위

반복 script rerun에서 초기화 함수 참조가 누적되지 않도록 원래 함수를 한 번만 고정했다. 2,500회 재바인딩 후 원래 초기화가 정확히 한 번 호출되는 신규 회귀를 추가했다. 최종 단위42/42, 최적화반복42/42와 최종 Manifest의 Chrome101흐름을 확인했다. 기존248개 활성 회귀가 다루는 원본 엔진/기존 UI 파일은 수정하지 않았으며 전체 역사적 테스트를 모두 PASS라고 합산하지 않는다.

중간 빌드의5개Chrome 동시부하에서30/90초 timeout,취소41.5/73.1초를 관측했다. 최종 단일순차 검사와 구분한다. Provider 전환은 기존textarea 존재가 아니라 실제 backend 헤더 갱신을 기다린 뒤 입력하도록 드라이버를 고쳤다. 초기 실패로그/해시/파일을 pre_reset_idempotence 및 각 로그에 보존했다. 최종 빌드의 다중 사용자 동시성능은 미검증이다.
