# CMD 잔존 원인 조사

판정 `CMD_FIX_BLOCKED`: 사용자 요약의 서버·Python 종료 및 cmd.exe 잔존은 보고된 사실이지만 Windows 원본 로그, CMD의 생성 명령·부모 PID·콘솔 내용·실제 종료 코드를 이 Mac에서 확보하지 못했다. 따라서 (A) 기존 대화형 CMD의 정상 프롬프트, (B) 제품 또는 QA가 생성한 전용 CMD, (C) 배치 pause 또는 Ctrl+C 확인 프롬프트를 구분하거나 QA 오판을 확정할 수 없다.

검증 대상 SHA-256 `377c749cab75069dd7b0a164a263a404c24cb05917823e3ba95588a93c37e2d6`의 실제 ZIP에서 키를 읽지 않고 배치를 조사했다. `Start_Evaluation.cmd` 7행과 내부 `Start_EcoJeju.cmd` 3행이 각각 `windows_launch.cmd`를 call하고, 다음 행에 둘 다 `if errorlevel 1 pause`가 있다. 공통 `windows_launch.cmd`는 Python을 직접 실행하고 `exit /b %errorlevel%`를 사용한다. 세 파일에서 `cmd /c`, `cmd /k`, `start`, `start /wait`의 명시 호출은 발견되지 않았다 (`evidence/cmd_inspection.json`). 이는 제품 실행의 모든 조상 프로세스를 알았다는 뜻은 아니다.

Microsoft 문서에 따르면 `if errorlevel 1`은 종료 코드가 1 이상일 때 참이고, `pause`는 사용자 입력을 기다린다. 따라서 공통 배치가 130을 반환하고 진입점이 이 행까지 계속 실행된다면 pause에 걸릴 수 있다. 하지만 실제 Windows Ctrl+C 시 이 조건으로 복귀했는지, 배치가 확인 메시지에 머문 것인지, 사용자 대화형 셸로 복귀한 것인지 증거가 없다. 코드상의 가능성을 실기기 직접 원인으로 단정하지 않는다. `exit /b`도 현재 배치 반환에 관한 것이지 사용자가 연 대화형 CMD의 종료를 보장하지 않는다.

참고: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/if ; https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/pause ; https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/exit

## USB 추가 증거 반영

사용자 전달 `evidence/windows_cmd_user_handoff.txt`는 QA Python 하네스가 `cmd.exe /d /c call ...`로 생성한 배치 실행 프로세스가 10초 후 남았다고 보고한다. 첫 단일 시험 CMD PID는 26960과 28516이며 직계 부모는 각각 QA Python PID 28868, 21596이다. 따라서 이 기록에서 지목된 PID를 수동 입력을 위해 따로 열어둔 대화형 CMD의 정상 잔존이라고 설명할 수 없다. Microsoft의 `cmd` 설명에 따르면 `/c`는 명령 수행 후 명령 처리기를 종료한다: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/cmd .

다만 자료에는 Ctrl+C 후 `pause` 혹은 `Terminate batch job` 문구가 나왔다는 증거가 없고 Python 종료 코드도 없다. 마지막으로 확인된 화면은 검증 JSON 뒤 빈 줄과 커서 제어 코드다. 따라서 전용 `cmd /c` 잔존은 증거가 강화됐지만 실제 정체가 배치 pause, 콘솔 확인 처리, 제어 이벤트 전달, 하네스 대기 중 무엇인지는 여전히 UNKNOWN이다. Python 프로세스와 LISTEN이 해제됐다는 Windows 사용자 보고와 구분한다. 변경 전 QA 하네스의 프로세스 생성 플래그, Ctrl+C 주입 코드와 캡처·대기 코드를 비밀정보 없이 검토해야 하므로 추측성 제품 변경과 신규 ZIP은 보류한다.

## Windows QA 폴더 직접 확인

사용자가 전달한 `EcoJeju_Windows_Final_QA`의 CMD 보고서와 구조화 자료를 확인했다 (`evidence/windows_native_qa/`). 시험은 전용 ConPTY에 실제 Ctrl+C 키 입력을 보내고 별도 대조 대상으로 이벤트 수신을 확인했다. 서버를 열었던 단일·중복 시험에서 제품 Python과 LISTEN은 2.36~2.75초에 정리됐지만 QA 소유 cmd.exe가 10초 후에도 남았다. 추가 시작 중 시험도 별도로 보고됐다. 이는 사용자 요약을 뒷받침하며 Windows FAIL을 유지한다.

구조화 자료의 `interaction`에는 `enter_after_owned_python_exit`가 기록돼 있고 `outer_exit`은 null이며 해당 cmd.exe가 남았다. 이 기록만으로 Enter 전달 성공·대기 위치·CMD의 모든 화면 버퍼를 확증할 수는 없지만, 130 반환 후 단순 pause만이 원인이라고 단정하기 더 어렵다. 하네스 소스와 원본 콘솔 기록은 이번 전달 폴더에 없고 Windows 로컬 `%USERPROFILE%\AppData\Local\EcoJeju_Shutdown_QA`에 있다고 색인에 명시돼 있다. 실제 CTRL 이벤트 주입 구현, ConPTY 입력/출력·화면 캡처 및 자식 코드 수집을 확인하기 전 수정 원인은 UNKNOWN. 기존 오류 판정·ZIP 보존.

## QA 하네스 코드 분석

전달된 하네스 전체에서 중간 `pty_worker.py`가 기록한 CTRL_C_EVENT와 내부 CMD 처리 증거를 구분했다. 3.5초 이후 ConPTY에 Enter를 기록하는 코드가 있지만 내부 CMD가 입력을 읽었는지 확인하지 않는다. 하네스 로그 8개에서 pause·배치 종료 확인·내부 CMD 종료 마커는 탐지되지 않았다. 상세와 원본 해시는 `CONPTY_HARNESS_ANALYSIS.md`, `evidence/conpty_harness_review.json`. 원인은 여전히 UNKNOWN이며 제품 수정 및 새 ZIP은 보류한다.

## 사용자 승인 후 제한적 예방 수정

사용자의 후속 지시로 원인이 미확정이어도 명확한 130→조건부 pause 가능성을 제거할 권한을 받았다. 이 수정은 원인 확정 또는 Windows 해소 판정이 아니다. 실제 `cmd /c` 잔존은 여전히 UNKNOWN이며 실제 Windows 확인이 필요하다.
