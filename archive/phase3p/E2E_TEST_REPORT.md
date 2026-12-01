# UI·통합·회귀 검증 결과

작성: 2026-11-12T14:33:54.199879+09:00

| 검증 | PASS | FAIL | ERROR | SKIP |
| --- | ---: | ---: | ---: | ---: |
| 기존 엔진 |64|0|0|0|
| 기존 Agent/Provider |48|0|0|0|
| 기존 감사 반례 |28|0|0|0|
| 기존 P2-P.1 회귀 |26|0|0|0|
| 기존 P2-P.2 회귀 |35|0|0|0|
| 기존 Antigravity 신규 독립 테스트 재실행 |36|0|0|0|
| Legacy 원문 재실행 |24|1|0|0|
| 신규 Agent·UI adapter·다운로드 통합 |25|0|0|0|
| 신규 Streamlit AppTest |9|0|0|0|
| 고유 테스트 합계 |295|1|0|0|

기존 회귀 기준은64+48+28+26+35=201개다. 최종 신규34개는 test_integration.py25개와 test_ui.py9개이며 new_tests.xml의 고유 노드 기준이다. artifacts/test_results.json에는 최초 분리 실행 기록(신규22+9)이 남아 있고 이후 추가3개를 포함한 최종 결과는 new_tests.xml/final_test_summary.json이다. 중복 집계하지 않았다. 외부 테스트 재실행은 Codex 수행이며 새로운 독립 감사로 표시하지 않는다.

Legacy 실패는 test_issue_001_regression_hole_with_cleanhouse_keyword다. 과거 `'COMPLETED'` 및 면적 질의에 등록1294 답변을 기대하나 실제 안전 수정은 UNSUPPORTED다. 24 PASS/1 FAIL 원문·로그를 보존했다. 이 분류만으로 FAIL을 PASS로 바꾸지 않았다.

| 필수 사례 | 실제 검증 |
| --- | --- |
| 지역별 현황 | 실제 Agent→표/그래프 입력의 지역별 수를 독립 csv.Counter와 대조 PASS |
| 한림읍 품질 | 실제 필터·분모70·이름 빈칸1·후보 행의 지역 일치 PASS |
| 면적·인구·혼합 미지원 | 허위 수치·계산 표 없음 PASS |
| 서귀포 비교 | DATA_UNAVAILABLE·실제 replan·제주시 대안 PASS |
| 빈/잘못된 입력 | 이전 결과 제거·친화 오류 PASS; 빈 표 렌더링은 격리 fixture로 확인 |
| 다운로드 | 실제 파일 저장·CSV/JSON 재파싱·사유·해시·원본 참조 PASS; 브라우저 다운로드 이벤트 BLOCKED |
| 동일 계획 재실행 | 수치·분모·조건·실행 지문 동일 PASS |
| Trace | 실제 호출 순서·원문 지문 보존·더미 비밀정보 비노출 PASS |
| 좌표계 | UNKNOWN·map false·행 참조·좌표 검사 상태 전파 PASS |
| API키/Playbook 없음 | 외부 호출 없이 오프라인 계산 및 Playbook import 금지 fixture PASS |

실행 명령·각 종료코드는 artifacts/test_results.json, 최종 신규 명령은 final_test_summary.json에 있다. python -O 추가 검증은 pytest assert를 쓰지 않고 명시 조건·예외·종료코드로 판정했으며 optimized_check.json의 PASS/optimized=true를 확인했다. 기존 반례의 optimized_validation.json도 변조 결과 거절을 재현했다.

실제 Streamlit 서버는 bind에서 종료코드1: PermissionError Operation not permitted다. 관련 스택 위치와 명령은 server_smoke.json에 기록했다. 서버·브라우저 Smoke는 BLOCKED이고 실제 화면·모바일·접근성·스크린샷은 미검증이다. AppTest는 시뮬레이션 UI 테스트9 PASS다. 새 UI 독립 감사는 PENDING_REVIEW다.
