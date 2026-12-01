# 회귀 실행 결과

환경: Python 3.14.5 / macOS-27.2.1-arm64-arm-64bit-Mach-O. 네트워크·원본 쓰기 차단 guard, -B, pytest cache 비활성화, 출력/tmp/시험 SQLite 격리 사용. 원본 테스트는 읽기 전용이다. 기존 과거 suite의 호환 fixture와 신규 질의 계약 검증을 구분한다.

| 집합 | PASS | FAIL | ERROR/SKIP |
| --- | --- | --- | --- |
| 수정 전 독립 QA 원본87 | 83 | 4 | 0/0 |
| 수정 후 독립 QA 원본87 | 87 | 0 | 0/0 |
| Phase5-M 기존 후보100 | 100 | 0 | 0/0 |
| 신규 질의 계약93 | 93 | 0 | 0/0 |
| DATA32+22+14 | 68 | 0 | 0/0 |
| DATA QA script 조건79 | 79 | 0 | 별도 script 집계 |
| 기존 전체 MAIN1174 | 1170 | 4 | 0/0 |
| RC1 새 ZIP 추출본 unittest22 | 22 | 0 | 0/0 |

MAIN1174는 위 후보/DATA/이번 QA/RC1과 구분된 고유 pytest 집합이다. 재실행 횟수·시나리오·검산·파일 수를 고유 pytest 수에 합산하지 않는다. 기존 Mock5문항/13회 가짜 Provider 호출, 후보15시나리오/75파일, 원본7지표 검산, 정제4JSON 두 번 재현 모두 통과했다. RC1은 Rule5+Mock5/다운로드5 및 보안·원본 검산을 포함한다. 새 clean venv 설치를 반복했다고 주장하지 않으며 현재 Python에서 ZIP 새 추출본을 실행했다.

기존 MAIN python -O6경로, 후보7 명시 검사, QA17 명시 검사(일반/-O 각각), 신규10 -O 명시 검사 모두 종료0이다. pytest assert를 최적화해 검사한 결과가 아니다. SQLite 재사용·프로세스 재시작·경합 테스트는 기존 회귀의 격리 DB에서 통과했고 운영 승인DB는 전후 SHA가 같다.

## 기존4 FAIL

| suite | 실제 test ID |
| --- | --- |
| after | `phase0.codex_qa.reviews.phase4p_qa_major_reaudit.tests.test_ledger::test_15_operating_ledger_readonly_state` |
| design_old | `phase3d.integration.tests.test_design::test_export_bytes_unchanged_by_design` |
| legacy | `phase0.antigravity.reviews.phase2p1_external.tests.test_independent_p2p1::test_issue_001_regression_hole_with_cleanhouse_keyword` |
| main_new | `phase4p.live.qa_major_remediation.tests.test_remediation::test_canonical_unknown_id_blocks_before_provider` |

각각 운영 승인7행 기대와 실제8행, 실행 nonce가 다른 JSON 전체 bytes 비교, 과거 면적 오답 COMPLETED 기대, 승인08 미등록 기대와 실제 사용 완료 차이다. 순서는 위 표 기준이며 테스트·운영 원장·과거 FAIL을 수정하지 않았다. 전체 회귀 완전 PASS로 주장하지 않는다.

## QA 출력 자기참조

기존 hardening 테스트는 phase0 전체 snapshot 이후 tmp 출력이 phase0 안에 생성되면 자신의 added 파일을 발견한다. 이번에는 보호 대상에서 파일을 제외하지 않고 출력/tmp를 이 폴더로 옮겨 원본 엔진64개 PASS 및 phase0 전체 내용 불변을 확인했다. 과거 QA 자기참조 FAIL은 별도 관찰로 보존했다.

## 수정 중 발생한 실패와 처리

초기 의미 계약 구현에서 고정 기존 SourceRef의 선택적 dataset_id 생략을 처리하지 못한 StopIteration이 발생했다. 원래 고정 계약의 EXISTING 참조 의미를 그대로 적용해 해결했다. 중간 신규 반례는 빈 지역 목록과 지역 필터가 모순일 때 IndexError를 발견했고 명시적 실패로 수정했다. 초기 XML/로그는 *_initial.*에 남아 있다. 이 구현 중간 실행은 QA87 중58 PASS/29 FAIL, 기존 후보100 중46 PASS/54 FAIL, 신규84 중83 PASS/1 FAIL이었다. 최종 수정본의87/100/93 전부 PASS와 분리하며 중간 FAIL을 삭제하지 않았다.

RC1 첫 검사21 PASS/1 FAIL은 제품 가드보다 외부 QA 가드가 먼저 DNS를 막아 오류 코드가 달라진 테스트 장착 순서 문제였다. 네트워크 연결 차단은 유지하고 제품의 자체 DNS 차단 검사를 그대로 실행하도록 래퍼를 조정해 원본22개 PASS를 확인했다. RC1 코드/기대값 변경과 실제 DNS/API 호출은 없다.

## 재현

```sh
python3 -B phase5_data_expansion/query_contract_remediation/run_checks.py candidate100
python3 -B phase5_data_expansion/query_contract_remediation/run_checks.py qa-after
python3 -B phase5_data_expansion/query_contract_remediation/run_checks.py new
python3 -B phase5_data_expansion/query_contract_remediation/replay_data_tests.py
python3 -B phase5_data_expansion/query_contract_remediation/run_checks.py regression
python3 -B phase5_data_expansion/query_contract_remediation/run_remaining.py
python3 -B phase5_data_expansion/query_contract_remediation/run_optimized.py
python3 -B phase5_data_expansion/query_contract_remediation/recheck_rc1.py
python3 -B phase5_data_expansion/query_contract_remediation/run_checks.py script flows phase5_data_expansion/query_contract_remediation/verify_flows.py
```

반복 실행은 새로운 출력 이름 또는 별도 재감사 폴더를 사용해 이번 증거를 덮어쓰지 말아야 한다. 실제 전체 명령과 exit code는 evidence/*_run.json에 보존했다.
