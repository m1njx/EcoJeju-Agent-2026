# 실제 오프라인 회귀 결과

환경: `3.14.5` / `macOS-27.2.1-arm64-arm-64bit-Mach-O`. 원본 테스트와 기준값은 수정하지 않았다. 모든 테스트 자식에서 네트워크·원본 쓰기를 audit hook으로 차단하고 실제 키 환경변수를 제거했다. 운영 원장 대신 후보 임시 SQLite를 사용했다. 일부 과거 Synthetic Registry 호출자의 호환 fixture는 기존 감사 절차 그대로 사용하며 신규 후보에는 적용하지 않는다.

| 집합 | PASS | FAIL | SKIP |
| --- | --- | --- | --- |
| 기존 MAIN 고유 pytest1174 | 1170 | 4 | 0 |
| 신규 후보 pytest100 | 100 | 0 | 0 |
| DATA32+22+14 (동일 바이트 복제·출력 격리) | 68 | 0 | 0 |
| DATA 독립 QA 원본의 경로만 격리한 검사 | 79 | 0 | 0 |

79개는 assert 없는 스크립트 검사이며 pytest와 별도 집계한다. 반복 재실행 및 7지표/15시나리오/75파일 검증은 위 테스트 총수에 중복 가산하지 않는다. 최초 신규85→88→100개로 반례를 보강했고 최종100개 기준이다.

기존 Mock5문항 PASS, 실제 가짜 HTTP/Tool Calling13회, 실제 API0회다. 후보15시나리오 모두 공통 완료 검증 통과(정상/제한/거절 구분), 75개 실제 파일이 메모리 export와 같은 내용/SHA로 저장됐다. 기존 python -O 검사6개 실행 경로 및 후보의 명시적 검사7개가 모두 종료0이다. 최적화 모드에서 pytest assert가 제거되는 방식으로 검증하지 않았다.

기존 4 FAIL은 그대로 기록한다. ① 과거 면적 질의에 COMPLETED/1294를 기대하는 Legacy ② 운영 승인 원장 7행 기대와 실제 소비 8행의 차이 ③ 승인08을 미등록으로 기대하지만 실제 사용 완료인 상태 차이 ④ 서로 다른 실행 nonce가 포함된 다운로드 JSON의 전체 바이트 동일성 기대. 모두 원본 테스트·기대값·승인 원장을 변경하지 않았다.

QA 출력 자기참조 문제는 별도다. `phase1p/tests/test_hardening.py::test_oracle_without_playbook`는 phase0 전체를 보호한 다음 tmp 출력 파일을 만든다. tmp 경로가 phase0 아래면 스스로 보호 집합을 바꾸는 실행 배치다. 이번에는 보호 대상을 제외하지 않고 `--basetemp`와 모든 QA 출력만 후보 scratch/evidence로 배치했다. 원본 엔진 64개 모두 PASS이며 phase0 전체 시작/종료 내용 해시도 일치했다. 과거 자기참조 FAIL 기록은 수정하지 않았다.

DATA 격리 최초 실행에서는 검산 independent_values.json/출력 results 폴더 누락으로 data32 31/1, data22 21/1이 발생했다. evidence/*_initial.* 원문을 보존했다. 원본 검산 파일을 동일 바이트로 복사하고 폴더만 생성한 뒤 32/22 전부 PASS, DATA14 및 QA79도 PASS였다. 기대값 수정은 없다.

| 기존 suite | PASS | FAIL | SKIP |
| --- | --- | --- | --- |
| adversarial | 28 | 0 | 0 |
| after | 93 | 1 | 0 |
| agent | 48 | 0 | 0 |
| autonomous | 22 | 0 | 0 |
| catalogue | 20 | 0 | 0 |
| design_old | 14 | 1 | 0 |
| diagnostics_external | 22 | 0 | 0 |
| engine | 64 | 0 | 0 |
| external2 | 36 | 0 | 0 |
| external3 | 19 | 0 | 0 |
| integration3 | 25 | 0 | 0 |
| latest-after | 75 | 0 | 0 |
| latest16 | 16 | 0 | 0 |
| legacy | 24 | 1 | 0 |
| live08_qa95 | 95 | 0 | 0 |
| local35 | 35 | 0 | 0 |
| main55 | 55 | 0 | 0 |
| main_new | 34 | 1 | 0 |
| old_qa | 57 | 0 | 0 |
| own | 43 | 0 | 0 |
| polish | 16 | 0 | 0 |
| postfix | 13 | 0 | 0 |
| provider | 65 | 0 | 0 |
| qa42 | 42 | 0 | 0 |
| qa71 | 71 | 0 | 0 |
| readiness | 32 | 0 | 0 |
| remediation1 | 26 | 0 | 0 |
| remediation2 | 35 | 0 | 0 |
| ui3 | 9 | 0 | 0 |
| ui_new | 28 | 0 | 0 |
| wrapper | 8 | 0 | 0 |

실제 명령은 각 evidence/*_run.json에 있다. 전체 재현: `python3 -B phase5_data_expansion/main_integration_candidate/run_regression.py regression`, `python3 -B phase5_data_expansion/main_integration_candidate/run_remaining.py`, `python3 -B phase5_data_expansion/main_integration_candidate/replay_data_tests.py`, `python3 -B phase5_data_expansion/main_integration_candidate/run_candidate_tests.py`. 원본 회귀의 종료1을 성공으로 바꾸지 않는다. 기본 전체 회귀가 완전 녹색이라는 주장도 하지 않는다.
