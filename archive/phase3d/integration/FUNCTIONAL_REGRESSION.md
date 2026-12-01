# 기능·보안 회귀 검증

작성 2026-11-12T16:19:23.633319+09:00. 기존 테스트 원문은 수정하지 않았다.

|suite|PASS|FAIL|ERROR|SKIP|
|---|---:|---:|---:|---:|
|engine|64|0|0|0|
|agent|48|0|0|0|
|adversarial|28|0|0|0|
|remediation1|26|0|0|0|
|remediation2|35|0|0|0|
|external2|36|0|0|0|
|integration3|25|0|0|0|
|ui3|9|0|0|0|
|external3|19|0|0|0|
|legacy|24|1|0|0|
|readiness|32|0|0|0|
|신규 디자인 고유 노드|15|0|0|0|

기존 회귀271 PASS, 외부 Phase3-P19 PASS, Live 준비32 PASS, 신규15 PASS다. Legacy24 PASS/1 FAIL은 과거 면적을 등록 건수로 답하던 동작을 기대하는 LEGACY_EXPECTATION_MISMATCH이며 실제 FAIL을 보존한다. 고유 합계362건·361 PASS·1 FAIL·0 ERROR·0 SKIP다. 최종 design_final.xml의24개는 디자인15+기존 UI9 재실행으로, 기존 UI9를 또 합산하지 않았다. 초기34/14 실행도 중복 집계하지 않는다.

회귀는 phase4p/readiness/run_checks.py를 import하고 OUT만 integration/evidence/regression으로 설정해 실행했다. 해당 소스/기존 보고서/감사 출력은 수정하지 않았다. 과거 ECOJEJU_LLM_API_KEY fixture는 기존 legacy_key_bridge plugin으로 더미 변수명만 매핑하며 실제 Provider는 OPENAI_API_KEY만 받는 계약을 그대로 유지한다. 실제 API/키는 쓰지 않았다. 모든 기록은 regression.json 및 XML/log에 있다.

재현:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -B -m pytest phase3d/integration/tests phase3p/tests/test_ui.py -p no:cacheprovider --basetemp=/private/tmp/ecojeju-design-final --junitxml=phase3d/integration/evidence/design_final.xml -q
```

검증한 보존 계약은 실제 Runtime·Metric Registry의 미지원 거절, 지역 품질 분모70/빈칸1, 제주시 전체1294/26지역, 서귀포 입력 부재와 replanning, 위조 결과/해시/지역 거절, 비밀정보 마스킹·재시도/예산/최적화 방어, CSV/JSON/Markdown bytes다. service.py·Engine·Agent·Provider 및 Live 준비 코드의 전후 해시가 동일하다.

새 그래프는 표시층에서 값별 내림차순 상위8개만 그리며 전체 표/export는 유지한다. 새 검사에서 graph 입력 값을 반환 rows와 직접 대조했고 사례3개는 실제 UI Session 결과 전체 지문·5개 export bytes를 direct service.run_analysis와 대조했다. 미지원에서 수치 카드0과 정상질문 복구, LIMITED 부족/자료비교 문구 분리도 실행했다. 실제 browser 검증10개는 이번에 실행하지 못했으며 과거 PASS를 재집계하지 않는다.
