# Phase 1-P.1 보완 및 회귀 검증 보고서

**구현 보완 완료 / 새 코드 독립 검증 PENDING_REVIEW / 공식 데이터 게이트 NO_GO.** 기존 Antigravity 감사 `PASS_WITH_MINOR`는 감사 당시 버전에 대한 기록으로 보존했다. 이 보고서는 새 코드가 외부 재감사를 통과했다는 뜻이 아니다.

## 이슈별 처리

| 이슈 | 처리 | 호환성 및 검증 |
| --- | --- | --- |
| ISSUE-P1P-001 | query.payload.page_empty 추가 | 반환 행이0이면 true, 아니면 false. 기존 status·matched_records·분모 유지. offset100의 빈 페이지 및 정상 페이지 검증 |
| ISSUE-P1P-002 | compare.payload.structural_identity, semantic_comparability 추가 | 실제 바이트 해시·헤더·원문 행 동일성과 의미적 비교 판정을 구분. 자기 비교는 structural_identity=true, semantic_comparability=CONDITIONAL 유지 |
| ISSUE-P1P-003 | quality.payload.terminology 추가, 새 보고·요청 용어 통일 | 단지명 빈칸4행, 완전 중복 초과3행, 원문 식별키 중복 의심18그룹, 공백 정규화 후보11그룹. 과거 보고서를 고쳐 쓰지 않음 |
| ISSUE-P1P-004 | Playbook 보조 검산 선택적 처리 | 경로 부재·ImportError는 SKIP 기록. 엔진/SQLite 검산은 계속 수행. 실제 검사 오류는 숨기지 않음 |

엔진 버전은 0.1.1이다. 기존 API 필드를 삭제하거나 상태 의미를 바꾸지 않았다. 기존 결과 지문은 엔진 버전·추가 필드 때문에 새로 달라지며 과거 지문을 새 실행에 재사용하지 않는다.

## 실제 검증

- 수정 전 기존 테스트59개 전부 PASS. 원래 FILE_INDEX의 대상30개 파일 해시도 일치했다.
- 초기 보완 후 기존59+추가4=63개 PASS를 확인한 뒤 Phase 2-P로 진행했다.
- 선택적 import 실패 회귀1개를 추가한 최종 결과는 **64 PASS / 0 FAIL / 0 ERROR / 0 SKIP**다. `artifacts/pytest.xml`을 따른다.
- 실제 CSV의 원본 해시·지역 집계·수량9개 컬럼·원본 행 참조 등 SQLite 및 Playbook 보조 검산 **50/50 PASS**. `artifacts/analysis/oracle_comparison.json`.
- 존재하지 않는 Playbook 경로를 명시한 별도 실행도 종료 코드0, **표준 라이브러리 검산46/46 PASS**. Playbook 추가4개 검사는 SKIP. `artifacts/without_playbook/summary.json`.
- 모의 ImportError 테스트에서도 보조 검산만 SKIP됨을 확인했다. 공통 Playbook 폴더를 실제로 이동·변경하지 않았다.

원본은 기존 manifest의 격리 CSV1개를 사용했다. 1,294행·15컬럼, SHA-256 `1ae1ab16de1274580791f6f67c99e614ee0b0291af858172da5617e75ba9693c`, 등록 일시는2025-12-24다. 등록 행·등록일을 고유시설 수·현장 관측일로 승격하지 않는다.

## 변경 파일과 보존

수정한 기존 파일은 `phase1p/ecojeju/engine.py`, `ecojeju/__init__.py`, `verification/run_analysis.py` 3개뿐이다. `phase1p/tests/test_hardening.py`를 추가했다. 기존59개 테스트 원문, Phase 1-P 산출물·보고서·색인, Phase 0 감사와 기존 `PASS_WITH_MINOR` 감사 문서는 보존했다. 과거 FILE_INDEX는0.1.0 소스의 역사 색인이므로 새 소스와의3개 차이를 변조로 판단하지 않는다. 새 대상 해시는 이번 FILE_INDEX를 사용한다.

현재 Phase 0는 Antigravity 독립 감사10개 산출물이 추가된185개 일반 파일이다. 이번 작업 시작 시점 기준185개와 Playbook262개의 전후 해시 일치를 확인했다. 데이터 raw 승격·원본 수정·외부 업로드·Git push·대회 제출·유료 API·Antigravity 자동 실행은 없다.

## 재현

프로젝트 루트 기준:

```sh
cd phase1p
PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest -p no:cacheprovider
PYTHONDONTWRITEBYTECODE=1 python3 -B -m verification.run_analysis --output-dir ../phase1p1/artifacts/analysis --preservation-baseline ../phase1p1/artifacts/preservation_before.json
PYTHONDONTWRITEBYTECODE=1 python3 -B -m verification.run_analysis --output-dir ../phase1p1/artifacts/without_playbook --playbook-dir /private/tmp/ecojeju-nonexistent-playbook-p1p1 --preservation-baseline ../phase1p1/artifacts/preservation_before.json
```

기존 Phase 1-P artifacts를 덮지 않도록 새 출력 경로를 사용한다. 원래 검산 스크립트의 기본 출력 경로는 호환을 위해 유지됐다. 명령을 재실행하면 이번 파생 증거의 시각은 달라질 수 있다.

## 후속 상태

4개 이슈는 Codex 구현·자체 검증 기준으로 처리 완료다. 외부 재감사 상태는 `PENDING_REVIEW`다. 수동 재감사 요청은 `ANTIGRAVITY_REVIEW_REQUEST.md`를 따른다. 정식 Phase 1 GO와 데이터 필수 인정은 계속 NO_GO다.
