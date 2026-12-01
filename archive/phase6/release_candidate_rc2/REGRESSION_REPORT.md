# 실제 오프라인 검증

## 원본 MAIN 회귀

고유1174개: **1170 PASS / 4 FAIL / ERROR0 / SKIP0**. 원본 테스트·기대값 수정0, 반복 node-ID 중복 집계0이다. 실제 argv/exit/XML은 evidence/*_run.json·xml·log에 있다.

| 원문 ID | 결과 |
| --- | --- |
| `phase0.antigravity.reviews.phase2p1_external.tests.test_independent_p2p1::test_issue_001_regression_hole_with_cleanhouse_keyword` | FAIL |
| `phase0.codex_qa.reviews.phase4p_qa_major_reaudit.tests.test_ledger::test_15_operating_ledger_readonly_state` | FAIL |
| `phase4p.live.qa_major_remediation.tests.test_remediation::test_canonical_unknown_id_blocks_before_provider` | FAIL |
| `phase3d.integration.tests.test_design::test_export_bytes_unchanged_by_design` | FAIL |

각각 실행별 nonce가 포함된 export bytes 동일성 기대, 과거 면적 오답 기대, 승인08의 과거 미등록 기대, 운영 원장7건 기대다. 모두 역사적 전제와 현재 안전한 동작의 차이로 보존하며 PASS로 바꾸지 않았다. QA 출력 자기참조1FAIL은 별도 이력이다. 과거 phase0 안에 출력이 생성된10개 파일을 보호 snapshot이 새 파일로 탐지했다. 이번 출력은 phase6 소유 영역에 격리해 원본 engine64/64 PASS를 확인했고 보호 대상을 몰래 제외하지 않았다. 이전 독립 QA의1169/5도 그대로 보존한다.

## 실제 RC2 추출본

신규 고유54개: **54 PASS / FAIL0 / ERROR0**. 스냅샷·실제 ZIP 추출본·python -O에서 같은54개를 반복했으며162개 고유 시험으로 더하지 않는다. 기존 Rule5/Mock5/5종export/CSV oracle22개와 다중 Source·7지표·지표/Source/조건/Finish/CallID 변조·금지 지표·재현성·임시 승인 DB 등32개를 포함한다. Rule/Mock는 외부 LLM 성공이 아니다. Fake HTTP transport는13번, 실제 API0회다.

7개 지표는 가공집계 함수를 거치지 않는 표준 csv/Counter raw oracle과 전체 value를 비교했다. 원본5파일은 동일bytes, 정제 original/행 순서/품질 플래그는 경로만 이식한 동형 구조다. 승인01~08 재사용·실패 뒤 재사용은 임시DB에서 차단했다. 원본 프로세스 재시작/12·8프로세스 경합과 기존 -O6경로도 전체 회귀의 원본 프로필로 통과했다.

초기 새 검증은50 PASS/4 FAIL이었다. candidate production export가 원문을 candidate_query_intent에 보존하는 계약을 잘못 읽은 신규 하네스3건, 바깥/안쪽 비밀파일 차단 태그 차이1건을 정리했다. 원문 일치·존재·금지파일 거절을 약화하지 않았고 원본 제품 코드는 수정하지 않았다. 초기 로그와 verification_harness_changes.json을 보존했다.

## UI·설치·미완료

새 venv 설치 성공, 원래 소스/Playbook/global package 차단 probe3개 성공, negative CLI5개 종료2, ZIP 비밀 패턴0, PDF15/15 렌더·시각검수 PASS. 브라우저 핵심95화면/85실행/425파일 내용 PASS,375px strict 반복은4 PASS/2 자동화 오류다. 별도 visibility 진단3회2 PASS/1 중단, hit-test 진단2회2계속실행 PASS이며 기존 실패를 재분류하지 않는다. 상세는 BROWSER_E2E_REPORT다.

실행 명령: tools/install_isolated.py, extract_and_verify.py, verify_isolated.py <추출본> extracted / optimized --optimized, independence_probe.py, browser_isolated.py, finish_stress.py, diagnose_mobile_editor.py, probe_editor_hit.py, negative_cli.py, audit_zip_secrets.py. 최초 브라우저 하네스는 미지원 결과의 조건부 원본행 expander를 무조건 요구하려는 부분을 실제 도구상태 panel로 정렬하면서 중단·계속했다. 완료한 증거를 보존하고 중복 집계하지 않았다. 제품/원본 테스트 기대값은 바꾸지 않았다.

다른OS·실기기·전체스크린리더·고부하·신규 Multi-Source Live는 미실행이다. 실제 OpenAI/공공 API0회, 신규 독립 QA PENDING_REVIEW다.

## 최신 Phase 5·Citrus 원본 추가 회귀

위의 1,174개 기준 그룹에 더해 최신 다중 데이터·질의 계약·MAIN 통합·Citrus·DATA 원본 검사 644개를 실행했다. 추가 집합은 전부 PASS다. 전체 XML의 클래스·매개변수화 노드 ID를 비교해 중복이 없음을 확인했다. **통합 고유 1818개 중 1814 PASS / 기존 4 FAIL / ERROR 0 / SKIP 0**다. 기존 4 FAIL의 ID·내용은 그대로이며 QA 출력 자기참조 이력은 별도로 유지한다.

| 프로필 | 수집 | PASS | FAIL |
| --- | --- | --- | --- |
| query_contract93 | 93 | 93 | 0 |
| production_integration | 57 | 57 | 0 |
| production_ui | 4 | 4 | 0 |
| citrus | 24 | 24 | 0 |
| candidate_qa87 | 87 | 87 | 0 |
| query_qa90 | 90 | 90 | 0 |
| production_qa | 87 | 87 | 0 |
| data68 | 102 | 102 | 0 |
| candidate100 | 100 | 100 | 0 |

최초 원본 실행에서는 Production QA 62 PASS/25 FAIL, DATA 95 PASS/7 FAIL이 관찰됐다. 전자는 출력 상위 폴더와 원래 QA oracle 입력을 격리 폴더에 준비하지 않은 하네스 문제였고, 후자는 원래 정제·증거 폴더에 쓰려다 보호 장치에 걸린 경우였다. Production QA는 원래 oracle 바이트를 그대로 복사해 87/87 통과했다. DATA는 읽기용 입력 사본과 모듈·테스트의 BASE 출력 설정을 격리한 뒤 99 PASS/3 FAIL을 거쳐 102/102 통과했다. 3건도 결정성 증거의 출력 루트가 남아 있던 경계 문제였다. 계산 함수·기대값·원본 검사 목록은 바꾸지 않았으며 최초 로그와 중간 로그는 보존했다. 설정 위치는 tools/current_output_isolation.py, 근거는 evidence/current_profile_isolation.json이다. DATA 프로필 이름 data68은 과거 68개와 무결성 34개를 합친 실제 102개를 포함한다.

중복 실행을 중단하면서 생성된 candidate 22개짜리 부분 XML도 duplicate_interrupted_results.xml로 보존하고, 해당 프로필 100개를 다시 끝까지 실행했다. 최종 집계는 run.json 수집 수와 XML 노드 수가 다르면 중단하며, 중단된 22개를 별도 성공 건수에 더하지 않는다.

명령: `python3 -B phase6/release_candidate_rc2/tools/run_current_source_suites.py`. 실제 argv·로그·XML은 evidence/current_*/에 있다. 원본은 읽기 전용으로 실행했다. 독립 Production QA의 출력 루트 Q만 pytest 수집 후 이번 MAIN 소유 evidence/current_production_qa로 격리했다. 질문·기대값·보호 목록은 수정하지 않았다. 테스트의 쓰기와 통신은 공통 guard로 차단하고 SQLite는 임시 DB를 사용했다. 최신 추가 검사 원본을 ZIP에 모두 넣거나 반복 Mock/다운로드를 고유 검사로 가산하지 않았다.
