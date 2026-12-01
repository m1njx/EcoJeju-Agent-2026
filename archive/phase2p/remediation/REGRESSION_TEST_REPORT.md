# 회귀 검증 결과

작성 시각: 2026-11-12T13:02:48.416121+09:00

공식 데이터 NO_GO / 필수 인정 UNKNOWN / 새 코드 독립 감사 PENDING_REVIEW / LIVE_SMOKE_TEST_PENDING. Antigravity CLI·실제 LLM·유료 API·Git push·제출·UI 개발은 수행하지 않았다.

| 스위트 | 수집 | PASS | FAIL | SKIP | 종료코드 |
| --- | ---: | ---: | ---: | ---: | ---: |
| engine | 64 | 64 | 0 | 0 | 0 |
| agent | 48 | 48 | 0 | 0 | 0 |
| adversarial | 28 | 28 | 0 | 0 | 0 |
| new | 26 | 26 | 0 | 0 | 0 |

기존64+48=112개와 감사28개를 합친140개 기준은 전부 PASS다. 신규26개는 별도 집계하며 총166 PASS /0 FAIL /0 ERROR /0 SKIP다. 기존 테스트·감사 반례 원문을 고치거나 삭제·xfail 처리하지 않았다. 과거 반례8개는 원래 기대값 그대로 PASS다.

신규 검사 중 인구 평균 요청이 UNSUPPORTED 대신 NEEDS_CLARIFICATION으로 종료되는1건을 발견했다. 기대값을 완화하지 않고 평균 연산을 명시적 미지원으로 분류해 수정했다. 초기 실패 XML·로그는 new_initial_failure.*로 보존했다. 이후 모든 스위트를 재실행했다.

Python3.14.5·기존 pytest9.1.1 환경이다. 명령은 run_regression.py 및 evidence/regression.json에 기록했다. 최적화 검사는 일반 pytest를 -O로 돌리지 않고 전용 subprocess에서 예외·종료 코드를 검사했다. 독립 재감사 PASS나 실제 LLM 성공을 뜻하지 않는다.
