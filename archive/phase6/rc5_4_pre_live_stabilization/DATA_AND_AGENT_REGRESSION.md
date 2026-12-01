# 실제 활성 회귀와 역사적 결과 분리

|실제 실행 묶음|PASS|FAIL|ERROR|SKIP|
|---|---:|---:|---:|---:|
| 신규 안정화 | 39 | 0 | 0 | 0 |
| RC5.3 Provider 계약 | 55 | 0 | 0 | 0 |
| 시작·무결성 | 17 | 0 | 0 | 0 |
| 현재 MAIN 활성 계약 | 57 | 0 | 0 | 0 |
| 다중 후보·질의·통합 | 250 | 0 | 0 | 0 |
| 이전 독립 QA 원본 | 17 | 1 | 0 | 0 |

추가로 최종 application106개 독립 시작/오프라인54개가 통과했다(verify_final_startup.log). python -O에서는 assert가 제거돼도 남는 명시 조건 **67개**를 실행했다. 실제 Chrome은20셀·8개 모바일 흐름·300개 다운로드를 검사했다. 이 조건/파일/반복 수를 고유 pytest 수에 더하지 않는다. 새 실행 사본8문항/40파일은 scratch/verified_mock에 있고 mock_oracle.json으로 검산한다.

수치 불변: 제주시1294행/26지역, 한림읍70/이름 빈칸1, 서귀포388/17지역, 도움센터116/108현재명칭+8REVIEW_REQUIRED, 인구43행/제주시483966·서귀포178151명. Whitelist7개와 Source/Metric/Filter/Finish/Call ID 검증, 지도·시계열·동등시설비교·인구당비율 차단을 보존했다. 데이터 원본·정제본·운영 Registry·기존 승인 로직은 변경하지 않았다.

이전 독립 QA18개 중1개는 결함 관찰값인 Mock Multi UNSUPPORTED를 기대해 수정 후 COMPLETED에서 FAIL한다. 원본을 수정하지 않았고 현재 정상 계약은 새39개/Chrome에서 확인했다. 현재 MAIN57은 닫힌 widget을 읽던2개 AppTest reader만 이번 소유 사본에서 명시적 재열기로 이관했다. 기대 원본 질문·호출0·실행ID는 유지했다. 원본 reader 결과55 PASS/2 FAIL도 active_final.xml에 보존한다.

RC5.3 원본40-suite1775 PASS/43 FAIL은 **과거 기록**이다. 이번에40-suite1818개를 전부 재실행하지 않았으며 현재 전체 PASS라고 쓰지 않는다. 기존42 UI·상태 계약과 추가 과거 고정 해시1건, QA 자기참조 출력 이력은 보존한다. 최신 active 목록과 그 결과를 별도로 제시한다. 보호 파일을 제외하거나 QA 기대값을 바꾸어 결과를 맞추지 않았다.

초기 새33개 반례에서11 FAIL/22 PASS가 있었고, 그 중2개는 내부 API가 UIError를 낼 것이라는 새 fixture의 잘못된 가정이었다. ERROR 계약은 실제 UI의 빈 입력 처리이므로 해당4모드 검사를 AppTest UI로 바로잡았다. 나머지 실제 결함은 수정했다. 최초 로그/XML을 보존했다. 초기 병행 실행에서 같은 active.log 경로를 쓴 stdout 혼재도 남겼으며, 이후 실행별 이름을 분리한 active_final/active_current XML·log를 판정 증거로 사용한다.

최종 명령(root):
- python3 -B phase6/rc5_4_pre_live_stabilization/tools/run_tests.py new
- 같은 도구의 startup, active active_current, polish polish_complete, multi, independent
- python3 -B phase6/rc5_4_pre_live_stabilization/tools/run_verified.py verify_final 및 mock
- 키 없는 allowlist 자식에서 python3 -I -O -B phase6/rc5_4_pre_live_stabilization/tools/optimized_contract.py
- python3 -B phase6/rc5_4_pre_live_stabilization/tools/browser_regression.py

기존 증거가 있는 출력은 덮어쓰지 않고 새 실행 이름/출력 디렉터리를 선택한다. 재현자는 stage·fixture·dummy DB만 사용하고 운영 승인 원장/키 파일에 접근하지 않는다.
