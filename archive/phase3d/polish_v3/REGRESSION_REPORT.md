# 실제 회귀 결과

최종 고유 pytest **1158건: 1154 PASS / 4 FAIL / 0 ERROR / 0 SKIP**. 반복 및 설정 오류 실행을 고유 개수에 중복 합산하지 않았다. 전체 PASS라고 주장하지 않는다.

| 프로필 | 수집 | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|---:|
| engine | 64 | 64 | 0 | 0 | 0 |
| agent | 48 | 48 | 0 | 0 | 0 |
| adversarial | 28 | 28 | 0 | 0 | 0 |
| remediation1 | 26 | 26 | 0 | 0 | 0 |
| remediation2 | 35 | 35 | 0 | 0 | 0 |
| external2 | 36 | 36 | 0 | 0 | 0 |
| integration3 | 25 | 25 | 0 | 0 | 0 |
| ui3 | 9 | 9 | 0 | 0 | 0 |
| external3 | 19 | 19 | 0 | 0 | 0 |
| legacy | 25 | 24 | 1 | 0 | 0 |
| readiness | 32 | 32 | 0 | 0 | 0 |
| provider | 65 | 65 | 0 | 0 | 0 |
| catalogue | 20 | 20 | 0 | 0 | 0 |
| diagnostics_external | 22 | 22 | 0 | 0 | 0 |
| autonomous | 22 | 22 | 0 | 0 | 0 |
| postfix | 13 | 13 | 0 | 0 | 0 |
| old_qa | 57 | 57 | 0 | 0 | 0 |
| after | 94 | 93 | 1 | 0 | 0 |
| main_new | 35 | 34 | 1 | 0 | 0 |
| main55 | 55 | 55 | 0 | 0 | 0 |
| latest-after | 75 | 75 | 0 | 0 | 0 |
| own | 43 | 43 | 0 | 0 | 0 |
| qa71 | 71 | 71 | 0 | 0 | 0 |
| design_old | 15 | 14 | 1 | 0 | 0 |
| wrapper | 8 | 8 | 0 | 0 | 0 |
| local35 | 35 | 35 | 0 | 0 | 0 |
| live08_qa95 | 95 | 95 | 0 | 0 | 0 |
| ui_new | 28 | 28 | 0 | 0 | 0 |
| qa42 | 42 | 42 | 0 | 0 | 0 |
| polish | 16 | 16 | 0 | 0 | 0 |

기존1158개를 한 명령의 단일 pytest 실행이라고 표현하지 않는다. 기존1100 + 독립QA42 + 신규MAIN16으로 고유 node-ID를 합쳤다. 기존UI9/9,전단계MAIN28/28,독립QA42/42,이번MAIN16/16. Mock5문항·13호출 PASS, python -O6실행기 종료0. 실행 명령/종료코드는 evidence/*_run.json,JUnit/로그에 있다.

보존된 기존4FAIL:
- phase0.antigravity.reviews.phase2p1_external.tests.test_independent_p2p1::test_issue_001_regression_hole_with_cleanhouse_keyword
- phase0.codex_qa.reviews.phase4p_qa_major_reaudit.tests.test_ledger::test_15_operating_ledger_readonly_state
- phase4p.live.qa_major_remediation.tests.test_remediation::test_canonical_unknown_id_blocks_before_provider
- phase3d.integration.tests.test_design::test_export_bytes_unchanged_by_design

원인: 과거 면적 오답을 기대하는 Legacy1,실제 Live08 사용 전 원장7건/승인08미등록을 가정한 시점2,다른 실행 JSON nonce까지 동일해야 한다는 기대1. 원본·기대값 수정0. 현재 .env/승인/보안 경계를 약화해 통과시키지 않았다.

다섯 번째 QA 출력 자기참조: 과거 QA가 phase0 전체 snapshot 뒤 같은 보호 영역 안에 새 tmp10개를 썼던 별도 이슈다. 이번 원본 test_oracle_without_playbook은 그대로 실행하되 MAIN scratch를 phase3d에 두어64/64 PASS, 자기참조 미재현. phase0 쓰기나 보호 대상 제외로 FAIL을 만들거나 숨기지 않았다. 과거5FAIL 기록은 읽기 전용으로 보존한다. QA 개선 제안: 실행 전 보호 원본 집합을 동결하고 같은 실행이 만드는 새 QA 출력은 별도 소유 경로에 둔다. 보호 원본 changed/deleted 검사는 유지한다.

반복 실행 설정 오류: 재사용 basetemp 정리의 상대경로 dir_fd를 보수적 쓰기 가드가 외부 경로로 해석해 local35 34건/live95 26건 setup ERROR. 가드는 그대로 두고 실행마다 UUID 새 basetemp를 쓰게 했다. 원시 cleanup_guard_failed 로그/XML 보존, 후속35/35·95/95 PASS. 독립 테스트·판정 기준 수정 없음.

추가 브라우저 잔여 실패는 pytest4FAIL과 별개다: 자동 닫힘3관찰, Esc trigger 복귀3관찰. 핵심 편집/취소/숫자/파일/레이아웃 검사는 통과했으나 해당 잔여를 PASS로 바꾸지 않았다. 서버 로그의 WebSocketClosedError는 브라우저 오류·수치 실패와 별도 관찰하며 발생 주체/시각을 추정하지 않는다.
