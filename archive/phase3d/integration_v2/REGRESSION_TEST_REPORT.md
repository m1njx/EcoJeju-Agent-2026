# 회귀 테스트 실제 결과

최종 고유 pytest **1100건: 1096 PASS / 4 FAIL / 0 SKIP**. 반복·초기 환경 오류 실행은 이 고유 집계에 중복 합산하지 않았다. 전체 테스트가 모두 PASS라고 선언하지 않는다.

| 실행 프로필 | 수집 | PASS | FAIL | SKIP |
|---|---:|---:|---:|---:|
| engine | 64 | 64 | 0 | 0 |
| agent | 48 | 48 | 0 | 0 |
| adversarial | 28 | 28 | 0 | 0 |
| remediation1 | 26 | 26 | 0 | 0 |
| remediation2 | 35 | 35 | 0 | 0 |
| external2 | 36 | 36 | 0 | 0 |
| integration3 | 25 | 25 | 0 | 0 |
| ui3 | 9 | 9 | 0 | 0 |
| external3 | 19 | 19 | 0 | 0 |
| legacy | 25 | 24 | 1 | 0 |
| readiness | 32 | 32 | 0 | 0 |
| provider | 65 | 65 | 0 | 0 |
| catalogue | 20 | 20 | 0 | 0 |
| diagnostics_external | 22 | 22 | 0 | 0 |
| autonomous | 22 | 22 | 0 | 0 |
| postfix | 13 | 13 | 0 | 0 |
| old_qa | 57 | 57 | 0 | 0 |
| after | 94 | 93 | 1 | 0 |
| main_new | 35 | 34 | 1 | 0 |
| main55 | 55 | 55 | 0 | 0 |
| latest-after | 75 | 75 | 0 | 0 |
| own | 43 | 43 | 0 | 0 |
| qa71 | 71 | 71 | 0 | 0 |
| design_old | 15 | 14 | 1 | 0 |
| wrapper | 8 | 8 | 0 | 0 |
| local35 | 35 | 35 | 0 | 0 |
| live08_qa95 | 95 | 95 | 0 | 0 |
| ui_new | 28 | 28 | 0 | 0 |

기존 489건은 488 PASS / Legacy 1 FAIL. 신규 MAIN 표시층 28/28 PASS, 기존 UI 9/9 PASS. Source/Completion MAIN43·MAIN55·QA71·QA75·QA57 및 최신 Live08 독립95 모두 통과했다. Mock 5문항·13회 Mock Provider 호출 통과. python -O는 6개 실행기 모두 종료0(기본·Autonomous·이전 QA·승인·Completion·Source), pytest assert 제거를 방어 검증으로 오인하지 않았다.

보존된 실패:
- phase0.antigravity.reviews.phase2p1_external.tests.test_independent_p2p1::test_issue_001_regression_hole_with_cleanhouse_keyword
- phase0.codex_qa.reviews.phase4p_qa_major_reaudit.tests.test_ledger::test_15_operating_ledger_readonly_state
- phase4p.live.qa_major_remediation.tests.test_remediation::test_canonical_unknown_id_blocks_before_provider
- phase3d.integration.tests.test_design::test_export_bytes_unchanged_by_design

Legacy는 과거 면적 오답 기대값이다. QA94의 원장7건 기대는 실제08 소비 후8건과 시점 불일치, MAIN35의 승인08 미등록 기대도 실제 PREVIOUSLY_USED와 시점 불일치다. 디자인15 중1건은 서로 다른 실행의 nonce/result ID를 포함한 JSON bytes 동일성을 요구한다. 원본 테스트·기대값·과거 결과는 변경하지 않았으며 이들을 PASS로 전환하지 않았다. 현재 실행에 속한5개 다운로드 bytes와 의미·수치·참조는 별도 검증했다.

과거 QA 출력 자기참조는 보호하는 phase0 안에 같은 실행의 새 tmp를 쓰는 구조였다. 이번에는 phase0 전체를 검사하는 원본 test_oracle_without_playbook을 그대로 실행하고 출력만 MAIN 소유 scratch로 격리해 엔진64/64 PASS. 보호 파일을 삭제/제외해 통과시키지 않았다. 루트 실제 .env.local은 별도 읽기 차단이며 QA 더미 .env fixture는 해당 원본 검사의 입력이다.

초기 실행 한계와 교정: 키 읽기 차단을 더미 파일까지 확장한 실행1건은 실제 루트 파일만 차단하도록 수정; QA94 subprocess worker를 새 출력 위치에 준비하지 않아6건 실패한 실행은 QA ledger_worker.py의 수정 없는 복사 후 재실행해93/94(시점 차이1건)로 회복했다. 최초 MAIN Live gate 테스트의 존재하지 않는 메서드 지정은 실제 propose 인터페이스로 바로잡았다. 원본 QA 수정 없음.

재현: python3 -B phase3d/integration_v2/run_checks.py regression (알려진 Legacy로 종료1), old-qa, after, main-new, main55, latest-after, own, qa71, live08-qa, wrapper, local35, design-old, ui-new, ui. run_checks.py 모드별 JUnit/XML·로그·명령·종료코드가 evidence에 있다. pytest 임시 파일/원장은 scratch에만 쓴다. 보호 원본은 읽기 전용이다.
