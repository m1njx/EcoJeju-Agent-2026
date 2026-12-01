# 실제 오프라인 회귀

환경 3.14.5 / macOS-27.2.1-arm64-arm-64bit-Mach-O. 원본 코드·데이터·QA 기대값을 바꾸지 않고 출력·SQLite·임시 파일을 이번 영역에 격리했다.

| 집합 | PASS | FAIL |
| --- | --- | --- |
| qa52-after | 87 | 0 |
| qa-after | 90 | 0 |
| candidate | 100 | 0 |
| contract93 | 93 | 0 |
| prior_integration | 57 | 0 |
| ui_integration | 4 | 0 |
| integration | 24 | 0 |
| 기존 전체 MAIN 1174 | 1170 | 4 |
| DATA32+22+14 | 68 | 0 |
| 이전 후보 QA87 | 87 | 0 |
| RC1 새 추출본 | 22 | 0 |

전체 MAIN ERROR 0 / SKIP 0. 반복 실행·script·시나리오·다운로드 수를 고유 pytest에 합산하지 않는다. 기존4FAIL은 다음 원문 ID를 유지한다.

- `phase3d.integration.tests.test_design::test_export_bytes_unchanged_by_design`
- `phase0.antigravity.reviews.phase2p1_external.tests.test_independent_p2p1::test_issue_001_regression_hole_with_cleanhouse_keyword`
- `phase4p.live.qa_major_remediation.tests.test_remediation::test_canonical_unknown_id_blocks_before_provider`
- `phase0.codex_qa.reviews.phase4p_qa_major_reaudit.tests.test_ledger::test_15_operating_ledger_readonly_state`

분류: 과거 면적 오답 기대, 승인08의 과거 미등록 기대, 원장7건 기대, 실행별 nonce 포함 export bytes 동일성 기대다. QA 출력 자기참조1건은 별도 시험 소유 경계 문제이며 출력만 이번 영역으로 옮겼다. 보호 파일을 검사 대상에서 몰래 제거하지 않았다. Phase0 및 보호 자산 SHA 검사로 원본 불변을 확인했다.

원본 후보100/계약93/QA90/직전QA87/MAIN57/UI4, 신규24, 기존 MAIN1174를 실제 실행했다. 기존 python -O 6개 경로 및 신규 -O 명시 검사12개, 승인 원장 재사용·경합, Mock5, RC1 Rule5·Mock5도 별도 증거를 보존했다. DATA68개와 기존 DATA QA script79조건도 통과했다. RC1은 새 ZIP 추출본 + 현재 설치 Python이며 새 venv 설치 완료라고 주장하지 않는다. 실제 유료·공공 API 호출은0회다.

주 명령: run_checks.py new / prior-new / ui-integration / candidate100 / contract93 / qa-after / qa52-after / regression, run_remaining.py, recheck_rc1.py, verify_scenarios.py. 전체 argv/cwd/exit/XML은 evidence/*_run.json이다. 초기 누락 helper·경로·180초 시험 timeout·바깥 RC1 guard 문제는 harness_corrections.json에 보존하고 최종 성공과 구분했다. 하네스600초는 전체 오프라인 시험 시간일 뿐 제품 호출/비용/토큰 한도를 바꾼 것이 아니다.
