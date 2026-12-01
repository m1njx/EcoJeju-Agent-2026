# Phase4-P0 회귀 검증

작성: 2026-11-12T15:43:26.370453+09:00. Python3.14.5, pytest9.1.1. 실행: `PYTHONDONTWRITEBYTECODE=1 python3 -B phase4p/readiness/run_checks.py`.

|스위트|PASS|FAIL|ERROR|SKIP|종료 코드|
|---|---:|---:|---:|---:|---:|
|engine|64|0|0|0|0|
|agent|48|0|0|0|0|
|adversarial|28|0|0|0|0|
|remediation1|26|0|0|0|0|
|remediation2|35|0|0|0|0|
|external2|36|0|0|0|0|
|integration3|25|0|0|0|0|
|ui3|9|0|0|0|0|
|external3|19|0|0|0|0|
|legacy|24|1|0|0|1|
|readiness|32|0|0|0|0|

기존 기준271개 전체 PASS, Phase3-P 외부 감사 테스트19개 재실행 PASS, 신규 readiness32개 PASS다. Legacy는24 PASS/1 FAIL이며 과거 면적→1294 오답 기대값과 안전 수정의 LEGACY_EXPECTATION_MISMATCH다. 원문/실제 FAIL을 보존했다. 고유 Pytest 합계347건:346 PASS·1 FAIL·0 ERROR·0 SKIP. 최초28개 신규 실행과 최종32개를 합산하지 않았다.

키 변수명 변경에 맞춰 과거 스위트는 `-p phase4p.readiness.legacy_key_bridge`를 적용했다. 테스트의 더미 환경변수 이름만 매핑하며 assertion·입력값·기대 오류는 바꾸지 않았다. 과거 테스트 원문만 단독으로 새 Provider에 실행하면 옛 변수명 때문에 실패할 수 있으므로 재현 조건에 이 plugin을 명시한다. 실제 Provider가 옛 변수를 거부하는 것은 plugin 없는 신규 테스트에서 별도로 검증했다. 과거 테스트·감사·UI에 출력하지 않고 XML/log/반례 Trace를 readiness/evidence에만 썼다.

신규 테스트는 승인/키 경계, endpoint·헤더·redirect, 공식 요청 형식, user/function_call/function_call_output 순서, 불투명 암호화 추론 보존, call_id·source/region 연결, 불완전/오류 응답, 400/401/403/404/429/5xx, 예산/토큰 cap·누적 유지, 예외 비노출·키 echo 거절·사용량 오류/초과 중단, 실제 CSV 5개 경로 Mock 통합을 확인했다. Mock5경로는32개 중 통합 테스트 한 건에 포함되며 Pytest에5건을 추가 합산하지 않는다.

`python3 -O -B phase4p/readiness/verify_optimized.py`는 pytest/assert에 의존하지 않는 명시 예외/종료코드4개 검사로 PASS(종료0)다. evidence/optimized.json에 보존했다. 별도 generate_mock_evidence.py 실행은5/5·13회 Mock 전송과 실제 도구 Trace를 저장했다. API 호출/실제 키 조회0회다.

이전 외부 감사의 Playwright10 PASS는 보존된 역사 결과다. 이번 localhost health는 URLError로 접근 불가여서 브라우저10개는 NOT_RUN/BLOCKED이며 재실행 PASS에 합산하지 않는다. Phase3-P UI는 바이트 불변이고 AppTest9개는 이번에 실제 재실행됐다. Live는 승인 전 미실행 상태이며 Fake/Mock 성공을 실제 연결 성공으로 표시하지 않는다.
