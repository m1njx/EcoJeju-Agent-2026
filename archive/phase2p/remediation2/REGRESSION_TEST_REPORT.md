# 실제 테스트 집계

작성: 2026-11-12T13:57:11.887140+09:00

공식 데이터 NO_GO / 대회 필수 인정 UNKNOWN / 실제 LLM LIVE_SMOKE_TEST_PENDING / 새 코드 독립 검증 PENDING_REVIEW.


기존166개: engine64 + agent48 + 과거 반례28 + Phase2P1 신규26 모두 PASS /0 FAIL /0 SKIP.
이번 신규35개: 지표24 + Provider11 모두 PASS /0 FAIL /0 SKIP. 서로 다른 스위트 수를 중복 집계하지 않았다. 실제 실행 명령과 종료코드는 evidence/regression.json, XML·로그는 같은 폴더에 있다.

외부 Antigravity 원문 테스트25개는24 PASS /1 FAIL /0 SKIP다. 실패 ID test_issue_001_regression_hole_with_cleanhouse_keyword는 “면적 질문이 COMPLETED이고 등록 건수1294를 반환한다”는 결함 존재를 긍정하는 역사 테스트다. 수정 후 UNSUPPORTED이므로 이 단정과 충돌한다. 이를 숨기거나 테스트를 고치거나 PASS로 재분류하지 않았다. 해당 테스트를 외부 작성자가 안전 기대값으로 개정하는 후속 감사가 필요하다. 별도 신규 안전 기대값 검사는 통과했다.

초기 회귀에서는 닫힌 어휘의 조사/등록 행 처리와 도시명 오인식·과거 오류코드 우선순위 회귀를 발견했다. initial/*.log로 보존하고 해석 경계를 수정한 후 재실행했다. 기존 테스트의 기대값·소스는 유지했다.

재실행: PYTHONDONTWRITEBYTECODE=1 python3 -B phase2p/remediation2/run_tests.py. 과거 감사의 출력 OUT만 메모리에서 신규 증거 위치로 재지정하며 원문·판정·Trace는 수정하지 않는다. fixture는 /private/tmp에 격리한다.
