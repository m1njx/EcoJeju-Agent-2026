# Windows 실기기 인수 게이트

현재 `WINDOWS_RETEST_PENDING`. Mac에서 검증한 ZIP SHA `377c749cab75069dd7b0a164a263a404c24cb05917823e3ba95588a93c37e2d6`을 비공개 경로로 Windows에 전달한다. Windows 결과를 기록하기 전 최종 제출 승인으로 표시하지 않는다. 아래는 아직 실행하지 않은 절차다.

1. 비관리자 계정의 격리 경로에서 `certutil -hashfile "<전달 ZIP>" SHA256`으로 위 해시 일치를 확인한다. 키 파일을 열거나 내용을 출력하지 않는다. 사본만 별도 폴더에 압축 해제한다.
2. 지원 전제인 Python 3.12 x64 설치 여부를 기록한다. Python 자체는 ZIP에 포함되지 않는다. PATH·Python Launcher·WindowsApps 별칭·기본 설치 경로·공백/한글 경로와 직접 지정 없는 탐색을 점검한다. Python 미설치 시 안내가 정확해야 하며 오프라인 신규 Python 설치를 지원한다고 가정하지 않는다.
3. 기존 설치가 없는 상태와 재실행 상태, Streamlit 등 필수 패키지가 누락된 부분 venv, 중단된 설치, 긴 경로를 각각 격리한다. 네트워크 제한 상태에서 제공된 38개 해시 고정 wheel로 복구되는지와 사용자 파일 보존을 확인한다. 관리자 권한이 필요하거나 온라인 PyPI를 요구하면 해당 계약은 FAIL이다.
4. 실제 Windows CMD에서 `EcoJeju_Agent_Candidate_B_2_3\Start_EcoJeju.cmd --no-live-api`와 루트 `Start_Evaluation.cmd --no-live-api`를 각각 실행한다. 후자는 로컬 키 파일 존재·ACL 설정 경로를 사용하지만 키 내용을 보거나 출력하지 않는다. 어느 쪽도 실제 LIVE 버튼을 실행하지 않는다.
5. 각 CMD에 대해 정상 서버 시작 후 Ctrl+C 1회·연속 2회·연속 3회, 시작 중, 분석 후, 종료 순서 변경을 **각 최소 5회** 반복한다. CMD 응답 시간, 소유 부모·자식·후손 PID, 서버 포트를 기록하고 5/10/20초 상태를 확인한다. `netstat -ano`의 해당 포트 LISTEN과 PID는 `tasklist`로 교차 확인한다. **10초 내 프로세스와 LISTEN이 사라지고 제품 자체를 같은 포트로 재실행해 HTTP 응답이 나와야 PASS**다. 1회라도 잔존·시간 초과·재기동 실패면 FAIL이다. 정상 판정 전 `taskkill /F`로 정리하지 않는다. 무관 프로세스는 보존한다.
6. 실제 Job Object 연결·종료, 할당 실패/제한 정책과 부분 초기화, 여러 Ctrl+C에 대한 콘솔 동작을 관찰한다. Mac mock 결과를 Windows 결과로 사용하지 않는다. 강제 복구가 필요한 경우 실패로 기록하고 이후 시험을 분리한다.
7. Microsoft Edge에서 OFFLINE과 MOCK_LIVE로 각각 질문하고 결과·근거·출처·표를 확인한다. Q08 3,753, Q09 2,603, Q10 70행/188, Q11 43행과 Q03→Q06 문맥을 확인한다. 다운로드 5종을 받아 열고 현재 질문의 내용과 일치하는지 확인한다. 두 모드는 실제 LLM 검증이 아니다.
8. CP949/UTF-8의 한글 오류 메시지, NTFS ACL과 키 비노출, 양쪽 CMD의 재실행 및 동일 포트 재기동을 확인한다. 모든 로그는 키 값을 포함하지 않도록 한다. Windows 시험 중 외부 OpenAI·공공데이터 API 호출은 금지한다.

한 항목이라도 실측 실패하면 해당 항목 FAIL로 기록하고 구현 담당자에게 되돌린다. Windows Job, 실제 CMD, Edge, 오프라인 설치 및 ACL은 이 Mac QA에서 NOT_VERIFIED다.
