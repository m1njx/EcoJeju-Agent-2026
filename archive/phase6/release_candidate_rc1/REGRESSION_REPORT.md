# 실제 검증 결과

원본 고유pytest 1174건: **1170 PASS / 4 FAIL / 0 ERROR / 0 SKIP**. 반복 실행을중복집계하지않았다. 원본/기대값 수정0. 실행명령·종료코드·JUnit은evidence/*_run.json/xml/log에 있다.

|프로필|수집|PASS|FAIL|ERROR|SKIP|
|---|---:|---:|---:|---:|---:|
|engine|64|64|0|0|0|
|agent|48|48|0|0|0|
|adversarial|28|28|0|0|0|
|remediation1|26|26|0|0|0|
|remediation2|35|35|0|0|0|
|external2|36|36|0|0|0|
|integration3|25|25|0|0|0|
|ui3|9|9|0|0|0|
|external3|19|19|0|0|0|
|legacy|25|24|1|0|0|
|readiness|32|32|0|0|0|
|provider|65|65|0|0|0|
|catalogue|20|20|0|0|0|
|diagnostics_external|22|22|0|0|0|
|autonomous|22|22|0|0|0|
|postfix|13|13|0|0|0|
|old_qa|57|57|0|0|0|
|after|94|93|1|0|0|
|main_new|35|34|1|0|0|
|main55|55|55|0|0|0|
|latest-after|75|75|0|0|0|
|own|43|43|0|0|0|
|qa71|71|71|0|0|0|
|design_old|15|14|1|0|0|
|wrapper|8|8|0|0|0|
|local35|35|35|0|0|0|
|live08_qa95|95|95|0|0|0|
|ui_new|28|28|0|0|0|
|qa42|42|42|0|0|0|
|polish|16|16|0|0|0|
|latest16|16|16|0|0|0|

기존4FAIL:
- phase0.antigravity.reviews.phase2p1_external.tests.test_independent_p2p1::test_issue_001_regression_hole_with_cleanhouse_keyword
- phase0.codex_qa.reviews.phase4p_qa_major_reaudit.tests.test_ledger::test_15_operating_ledger_readonly_state
- phase4p.live.qa_major_remediation.tests.test_remediation::test_canonical_unknown_id_blocks_before_provider
- phase3d.integration.tests.test_design::test_export_bytes_unchanged_by_design

첫1건은미지원면적을등록건수로바꾸던과거오류를기대한다. 다음2건은Live08사용전의원장7건/승인08미등록전제다. 마지막디자인1건은서로다른실행의nonce/참조ID포함JSONbytes동등성을가정한다. 실패는보존하고안전한현재동작을약화하지않았다.

QA출력자기참조1FAIL은별도기록이다. 과거QA는phase0 snapshot후같은보호경로에임시10파일을추가해added를발견했다. 이번은phase6소유출력으로격리해원본test_oracle_without_playbook을그대로64/64PASS. 보호대상제외나기대값수정으로통과시키지않았고기존5FAIL기록은수정하지않았다.

RC1 신규고유unittest22개는스냅샷/최종ZIP추출본에서각22/22PASS(반복을44개새테스트로합치지않음). Rule5·Mock5·5export검사·CSV독립검산·단일실제Registry·위조Source/숫자거절·수식방어·외부네트워크차단·Mock13호출을검사했다. Mock는Live가아니다. 기존Mock5/-O6실행기역시종료0.

실제브라우저2해상도×5질문10개/50다운로드PASS,HTTP200모두확인. 헤드리스캐시가없어첫실행은미수행IndexError,이후기설치Chrome새프로필로실행했다. 수집기의media55건오분류를rawJSON과저장파일로정정했고새브라우저실행을한것처럼보고하지않았다. PDF12페이지/12PNG/대체문자0/JavaScript없음,최종이미지직접검수.
