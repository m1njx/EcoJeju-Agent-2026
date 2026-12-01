# 실제 회귀 결과

| 실행범위 | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|
| RC6.1 단위 | 99 | 0 | 0 | 0 |
| python -O 반복 | 99 | 0 | 0 | 0 |
| 현재 활성 회귀 | 248 | 0 | 0 | 0 |
| 최종 추출본 | 54 | 0 | 0 | 0 |
| 무해한 무결성 fixture | 15 | 0 | 0 | 0 |

명령: `python3 -B tools/run_tests.py unit`, `optimized`, `regression`(프로젝트 루트에서 산출물 경로 포함); `tools/verify_final_package.py`, `python3 -I -S -B tools/test_integrity.py`, `tools/run_browser_matrix.py`, `tools/test_launcher_lifecycle.py`. 실제 CLI·XML/log·JSON은 evidence에 있다. -O pytest 자체의 assert 경고1건은 런타임 검증을 assert로 대체했다는 뜻이 아니며 package/runtime은 명시적 예외 검증을 유지한다.

수정 전 자체42개 PASS를 baseline_42.xml에 보존했다. 최종 단위99개는 기존42개 재사용(표현 기대1건 이관)+신규57개이며 -O99개는 같은 범위의 반복이다. 지원 범위확장에 따른 자체사본 기대1건 이관과 최초 작성fixture의 multi Flag 누락24FAIL·import오류, 초기편집 재현/수정검사실패, QA서버 포트교체 접속실패·검사기fixture의 -I/-S 누락4ERROR(안전시작거절)는 각각 before_* 및 test_authoring_initial 로그로 보존했다. 최종 결과와 혼합해 숨기지 않는다. 기존 RC6/QA 테스트는 수정하지 않았다.

248개는 run_tests.py에 명시된 현행 활성 suite다. 과거 전체1775/43, 이전UI42건·고정해시·과거면적/승인소비시점/UUID차이·QA자기참조 이력은 그대로 보존했다. 이번 실행은 역사적 전체전수 재실행이 아니며 해당 실패들이 모두 사라졌다고 주장하지 않는다. 운영원장을 fixture 기대에 맞춰 수정하지 않았다.
