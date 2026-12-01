# 수정 후 무과금 회귀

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
|Provider 외부35+신규6|41|0|0|0|

기존271·외부 UI19·준비32·외부 Provider35·신규6이 통과했다. Legacy는24 PASS/1 FAIL의 역사적 기대값 불일치로 원문과 FAIL을 유지했다. 고유388개:387 PASS/1 FAIL/0 ERROR/0 SKIP. 반복 실행을 중복 집계하지 않았다. python -O의 명시4검사도 종료0이다.

기존 readiness/run_checks를 import해 OUT만 이번 evidence/regression으로 설정했다. 과거 더미 키 변수명은 기존 legacy_key_bridge를 테스트 전용으로 사용한다. 새41검사는 실제 키/네트워크를 막는 test_safety plugin으로 실행했다. 모든 pytest는 -B/PYTHONDONTWRITEBYTECODE=1/no:cacheprovider와 별도 basetemp/XML을 사용해 보호 영역 출력을 피했다.

실행 명령: `python3 -B -m pytest phase4p/live/tests phase0/antigravity/reviews/phase4p0_external/tests/test_independent_p4p0.py -p phase4p.live.test_safety -p no:cacheprovider --basetemp=/private/tmp/ecojeju-live-preflight --junitxml=phase4p/live/evidence/preflight_tests.xml -q`. 이 테스트는 실제 계정 API 연결 성공의 증거가 아니다.

Live 시도는 별도 manifest/Trace/journal로 관리한다. 실제 Provider 응답0·실제 도구0이므로 모델 정확성·call_id 왕복·사용량을 PASS로 집계하지 않는다. UI와 디자인 코드는 수정하지 않았으며 새 브라우저 실행은 이번 범위에 넣지 않았다.
