# Phase 5-M 최종 보고

## 판정

**CANDIDATE_PASS_WITH_LIMITATIONS — MAIN 자체 판정**. 실제 동작하는 격리 다중 출처 후보를 구현했다. 신규 후보100 PASS, DATA68 PASS 및 기존 DATA QA79검사 PASS, 지표7/7 원본 교차검산 일치다. 정상/제한/안전 거절15시나리오와75다운로드를 생성·검증했다. 기존 전체 회귀1174는1170 PASS/기존4 FAIL/0 SKIP이며 완전 통과로 바꾸지 않았다.

## 실제 구현과 수치

7개 원래 ID만 사용: A_TOTAL388, A_BY_REGION17지역388, B_TOTAL116/고유116, B_BY_REGION108명칭일치+8확인대기, B_HOURS8종116/24시간3, C_POPULATION43지역·제주시483966/서귀포178151명, SOURCE_PARALLEL1294/388. 기존 제주1294/26 및 한림70/빈칸1도 원본과 오프라인 Mock으로 검증했다.

Registry 고정 신뢰 경계·지표/Source/요청 결합·원문행 무결성·공통 완료 검증·Finish 참조·품질/출처 export를 구현했다. 후보 Runtime과 Validator/Smoke는 같은 validate를 사용한다. 기존 MAIN은 변경하지 않았고 기존 제주시 기능은 원래 Agent/서비스를 읽기 전용으로 재사용한다. 후보는 오프라인 규칙 Mock이며 신규 실제 LLM 검증은 수행하지 않았다.

## 보존과 제한

원본 보호 내용27968파일 변경0, 메타데이터7591항목 변경0. RC1 내용11191파일과 ZIP58멤버를 확인했고 ZIP SHA는 기존과 동일하다. 원장01~08 소비 상태와 읽기 전후 SHA 동일을 확인했으며 운영DB 쓰기는 차단했다. 시작 시 DB 내용은 읽지 않아 전체 작업 시작/종료 DB SHA 대조는 미수행이며 stat와 쓰기 차단 증거로 분리 보고한다.

B좌표2검토/전체116 CRS미확정, 날짜 관계1건 의미보류, 명칭108/별칭8, 과거 인구경계 미검증을 보존한다. 지도/거리/시계열/비율/부족도/수요예측은 차단한다. 신규 개별 지역 필터/복합 질의는 명시적 안전 거절이다. 한 프로세스의 발급 receipt를 검증하는 로컬 후보이며 저장 Trace의 암호학적 인증이나 독립 배포·실제 운영 통합으로 주장하지 않는다.

기존 4 FAIL은 그대로 기록한다. ① 과거 면적 질의에 COMPLETED/1294를 기대하는 Legacy ② 운영 승인 원장 7행 기대와 실제 소비 8행의 차이 ③ 승인08을 미등록으로 기대하지만 실제 사용 완료인 상태 차이 ④ 서로 다른 실행 nonce가 포함된 다운로드 JSON의 전체 바이트 동일성 기대. 모두 원본 테스트·기대값·승인 원장을 변경하지 않았다.

QA 출력 자기참조 문제는 별도다. `phase1p/tests/test_hardening.py::test_oracle_without_playbook`는 phase0 전체를 보호한 다음 tmp 출력 파일을 만든다. tmp 경로가 phase0 아래면 스스로 보호 집합을 바꾸는 실행 배치다. 이번에는 보호 대상을 제외하지 않고 `--basetemp`와 모든 QA 출력만 후보 scratch/evidence로 배치했다. 원본 엔진 64개 모두 PASS이며 phase0 전체 시작/종료 내용 해시도 일치했다. 과거 자기참조 FAIL 기록은 수정하지 않았다.

## 승인·독립 검증·다음 단계

신규 3종은 후보 데이터다. 공식 운영 GO는 제주시 20251224 고정 CSV 1종에 한정한다. 신규 A~F 운영 승인·실제 MAIN 등록·독립 후보 QA는 완료되지 않았다. `MAIN_INTEGRATION_READY=false`, `PRODUCTION_INTEGRATION_PENDING`, `PENDING_REVIEW`를 유지한다. Antigravity CLI 자동 실행 및 외부 API 호출은 수행하지 않았다.

신규 Critical/Major는 자체 검사에서 발견되지 않았다. 독립 후보 QA는 미수행이다. 후속 DATA QA와 MAIN 독립 QA가 원본·출처·Metric binding·완료 증거·75다운로드를 확인한 뒤에만 별도 운영 통합을 검토한다. ANTIGRAVITY_REVIEW_REQUEST.md와 DATA_QA_HANDOFF.md, MAIN_INTEGRATION_HANDOFF.md를 생성했다. 사용자 추가 입력 없이 허용된 구현·오프라인 검증·보고를 완료했으며 유료API/push/원격배포/대회제출은0회다.

## 생성 파일

candidate.py, code_anchors.json, oracle.py, tests/test_candidate.py, verify_candidate.py, verify_optimized.py, verify_determinism.py, check_assets.py, run_candidate_tests.py, 재현 runner/guard, SOURCE_REGISTRY_CANDIDATES.json과 요청된 모든 보고서 및 evidence/. 전체 목록·SHA·크기는 FILE_INDEX.json에 있다. 원본 수정 파일은0개다.
