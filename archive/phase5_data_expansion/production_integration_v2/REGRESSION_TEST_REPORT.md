# 최종 오프라인 회귀

환경 Python 3.14.5 / macOS-27.2.1-arm64-arm-64bit-Mach-O. 원본 테스트/기대값은 수정하지 않았다. 출력/tmp/시험SQLite는 본 폴더로 격리하고 키 환경변수를 제거했다. 실제 운영DB는 쓰지 않았다. Feature Flag의 기본 검증은 false이며 통합 테스트는 명시적으로 true/false를 나눴다.

| 집합 | PASS | FAIL | ERROR/SKIP |
| --- | --- | --- | --- |
| Minor 수정 전 최신 QA90 | 89 | 1 | 0/0 |
| Minor 수정 후 같은 QA90 | 90 | 0 | 0/0 |
| 기존 후보 | 100 | 0 | 0/0 |
| 기존 Query 계약 | 93 | 0 | 0/0 |
| 이전 QA 원본 | 87 | 0 | 0/0 |
| 신규 MAIN backend | 57 | 0 | 0/0 |
| 신규 MAIN UI AppTest | 4 | 0 | 0/0 |
| DATA32+22+14 | 68 | 0 | 0/0 |
| DATA QA script | 79 | 0 | 별도 script 조건 |
| 기존 전체 MAIN1174 | 1170 | 4 | 0/0 |
| RC1 새 ZIP 추출본 | 22 | 0 | 0/0 |

RC1은 Rule5/Mock5/다운로드5 및 무결성·보안 검사 포함이며 새 venv 설치를 반복한 주장은 아니다. 기존Mock5문항/13회 가짜 Provider 호출, 승인 원장 재사용·경합·프로세스 재시작 검사, 기존 python -O6경로·신규10 명시 검사도 통과했다. pytest assert 제거를 보안 검증으로 사용하지 않았다. 모델/데이터API 실제 호출0회다.

## 기존4 FAIL 보존

| suite | 실제 test ID |
| --- | --- |
| design_old | `phase3d.integration.tests.test_design::test_export_bytes_unchanged_by_design` |
| legacy | `phase0.antigravity.reviews.phase2p1_external.tests.test_independent_p2p1::test_issue_001_regression_hole_with_cleanhouse_keyword` |
| main_new | `phase4p.live.qa_major_remediation.tests.test_remediation::test_canonical_unknown_id_blocks_before_provider` |
| after | `phase0.codex_qa.reviews.phase4p_qa_major_reaudit.tests.test_ledger::test_15_operating_ledger_readonly_state` |

위 표 순서대로 실행별 nonce가 포함된 JSON bytes 동일성 기대, 과거 면적 오답 기대, 승인08 미등록→기소비, 승인 원장7→8행 기대의 불일치다. 실제 기대값·원장·과거 FAIL을 변경하지 않았다. QA 출력 자기참조는 별도다. phase0 snapshot 뒤 같은 phase0 아래 출력하면 자기 파일 추가로 FAIL하므로 보호 대상을 제외하지 않고 출력만 새 영역으로 격리했다. 엔진64 PASS와 phase0 불변을 확인했다.

## 구현 중 검출·수정/제한

신규 backend 초기55 중54/1은 C도시 facts 순서가 canonical JSON 키 순서가 된 문제였다. 원문 city 행 순서로 표시하도록 고쳐57 PASS를 확인했다. 숫자/기대값은 바꾸지 않았다. 초기 UI AppTest3 중1 PASS/2 FAIL은 analysis 삭제 뒤 취소 콜백 KeyError였고 no-op 방어 뒤4 PASS다. 초기 로그/XML은 *_initial.*에 보존했다.

Browser 자동화 초기 cached Chromium 부재는 설치된 Chrome의 격리 profile로 해결했다. 로딩 중간 프레임 병합은 같은 앱/실제 계산에1.5초 지연만 둔 fixture로 검증했다. 추가 편집 연속 제스처의 타임아웃은 보조 검사 UNVERIFIED로 보존하고 필수114화면/320다운로드와 혼동하지 않는다. 최종 새 세션10개와 Source선택/기존수량HTTP도 별도로 통과했다.

## 실제 명령

```sh
python3 -B phase5_data_expansion/production_integration_v2/run_checks.py qa-after
python3 -B phase5_data_expansion/production_integration_v2/run_checks.py candidate100
python3 -B phase5_data_expansion/production_integration_v2/run_checks.py contract93
python3 -B phase5_data_expansion/production_integration_v2/run_checks.py qa87
python3 -B phase5_data_expansion/production_integration_v2/run_checks.py new
python3 -B phase5_data_expansion/production_integration_v2/run_checks.py ui-integration
python3 -B phase5_data_expansion/production_integration_v2/replay_data_tests.py
python3 -B phase5_data_expansion/production_integration_v2/run_checks.py regression
python3 -B phase5_data_expansion/production_integration_v2/run_remaining.py
python3 -B phase5_data_expansion/production_integration_v2/recheck_rc1.py
python3 -B phase5_data_expansion/production_integration_v2/browser_e2e.py
python3 -B phase5_data_expansion/production_integration_v2/final_render_checks.py
```

브라우저 명령은 먼저 serve.py false/true와 로딩 fixture를 띄워야 한다. 정확한 mode/port와 제한은 BROWSER_E2E_REPORT.md를 따른다. 실제 개별 명령/exit code/XML은 evidence/*_run.json에 있다. 반복 실행/시나리오/파일/script 조건을 고유 pytest 총수로 합치지 않는다.
