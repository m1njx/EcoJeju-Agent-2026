# Windows 실기기 재검증 게이트

상태: **WINDOWS_RETEST_PENDING**. 이 문서는 실제 Windows 실행 결과가 아니라 실행 절차다. 대상 ZIP SHA-256은 `446de6584fad188d42513196d3bcd94dfaf5d10cc09e0e0430219807e0090eff`이며 새 사본을 비공개로 전달한다. 이전 Windows ConPTY 실측에서 전용 `cmd /c`가 남았으므로, 기존 대화형 프롬프트라는 추측으로 해당 실패를 없애지 않는다. 실제 원인은 UNKNOWN이다.

1. `certutil -hashfile "<실제 전달 ZIP>" SHA256`으로 기준 해시 일치 후 안전한 별도 경로에 압축을 푼다. 비밀 키 파일의 내용·환경변수 값은 열거나 출력하지 않는다.
2. Python 3.12 x64 탐색 및 기존·부분 손상 venv 복구와 38개 고정 wheel의 오프라인 설치를 확인한다. Python 자체는 ZIP에 포함되지 않는다. 실제 CMD에서 한글·공백 경로 및 CP949/UTF-8을 확인한다.
3. `EcoJeju_Agent_Candidate_B_2_3\Start_EcoJeju.cmd --no-live-api`와 `Start_Evaluation.cmd --no-live-api`를 각각 실제 CMD에서 실행한다. 평가 진입점은 키 존재 및 ACL 검사를 통과해야 하되 키 값을 읽지 않는다. 유료 호출은 하지 않는다.
4. 두 진입점을 각각 QA가 만든 전용 `cmd.exe /d /c call` 및 사용자가 직접 연 대화형 CMD에서 구분한다. `cmd /c`는 실행 완료 후 해당 전용 CMD가 끝나야 하고, `cmd /k` 또는 기존 대화형 부모 CMD는 남는 것이 정상일 수 있다. 해당 PID·부모 PID·생성 방법을 기록한다.
5. 정상 종료 0, 중단 130, 일반 오류(의도적으로 유도한 비민감 테스트), 실제 콘솔 중단 코드를 확인한다. 정상 코드 0과 130에서 오류 메시지·`pause`가 없어야 하며 다른 오류의 메시지와 반환 코드가 일치해야 한다. 특히 `Terminate batch job (Y/N)?`, `Press any key to continue`, 일반 프롬프트 중 실제 화면을 구분한다. 하네스의 입력 전송 성공과 내부 CMD가 실제로 입력을 수신했는지, 출력·종료 코드 관찰을 구분한다.
6. 두 CMD 각각 정상 시작, 시작 중, 분석 후에 단일·중복 Ctrl+C를 최소 각 5회 시험한다. PID·부모 관계·프로세스 트리와 LISTEN 포트를 5/10/20초에 확인한다. 10초 이내 소유 자식·후손 및 LISTEN 해제와 **실제 제품의 동일 포트 재시작**을 모두 성공해야 한다. 한 번의 미해제·재시작 실패·전용 CMD의 이유 없는 잔존도 FAIL이다. 정상 판정을 위해 수동 `taskkill /F`를 사용하지 않는다. 다른 사용자 프로세스는 건드리지 않는다.
7. 실제 Windows Job Object의 할당·종료, 콘솔 이벤트 전달, CMD 배치 확인 프롬프트 및 할당 실패 상황을 관찰한다. Mac SIGINT·mock 결과로 대체하지 않는다.
8. Edge에서 OFFLINE과 MOCK_LIVE 질문·출처·근거·화면을 확인하고 `analysis.csv`, `maintenance.csv`, `plan.json`, `trace.json`, `summary.md`를 실제 다운로드 후 내용을 검증한다. 외부 OpenAI 및 데이터 API 호출은 금지한다.

비밀 없는 증거에 시작 명령, CMD·부모·제품 PID, 종료 코드, 관측 콘솔 문구, 포트, 시간 및 반복 횟수를 남긴다. 한 건이라도 중요 시험이 FAIL이면 원인과 함께 구현 담당자에게 반환한다. Windows 실기기 통과 전에는 최종 제출 승인을 선언하지 않는다.
