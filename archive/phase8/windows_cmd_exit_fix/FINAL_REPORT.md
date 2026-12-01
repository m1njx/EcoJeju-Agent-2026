# Windows CMD 종료 조사 최종 보고

판정 `CMD_FIX_BLOCKED`. 실제 Windows의 cmd.exe 잔존 원인은 UNKNOWN이다. 대화형 셸의 정상 잔존, QA 하네스 전용 CMD, 제품 배치의 `pause` 또는 CMD의 배치 종료 확인 프롬프트를 아직 구분하지 못했다. 사용자 제공 Windows 결과를 FAIL로 보존한다. QA 오판으로 바꾸지 않는다.

실제 ZIP의 두 배치는 공통 런처를 call한 직후 `if errorlevel 1 pause`를 호출한다. 공통 런처가 종료 코드 130을 반환하고 이 분기까지 배치 실행이 이어진다면 pause 대기는 가능한 원인이다. 실제 시험에서 그 경로에 도달했는지, 콘솔에 무엇이 보였는지 확인할 증거는 없다. 따라서 제품 코드 수정, 새 ZIP 생성, USB 폴더 변경을 하지 않았다.

기존 후보 SHA-256 `377c749cab75069dd7b0a164a263a404c24cb05917823e3ba95588a93c37e2d6`, 기존 PDF SHA-256 `89ddf388f955ca764b328bb7b04c83f25140c890f6265e3045ea01c8eead5afc`와 두 파일의 전달 폴더 보존을 확인했다. Mac 무과금 회귀: 공식 일반·`-O` 각 66/66, 중복 SIGINT 20/20, 실제 Streamlit 11/11 및 같은 포트 재기동 10/10, SIGTERM 143, 데이터 및 다운로드 계약 PASS. 실제 Windows CMD 여부는 NOT_VERIFIED. 유료 API 호출 0회.

Windows QA에서 사용한 정확한 CMD 실행 방식과 Ctrl+C 후 콘솔 문구, 관련 PID 관계 및 Python 종료 코드를 요청한다. `WINDOWS_RETEST_HANDOFF.md`에 비밀정보를 제외한 수집 범위를 기록했다. 독립 QA와 Windows 재검증은 대기 상태이며 제출 승인을 선언하지 않는다.

## 후속 USB 증거 반영

사용자가 전달한 기록에서 남은 CMD가 QA Python 하네스의 자식이며 명령이 `cmd.exe /d /c call ...`이라는 점을 확인했다. 해당 PID들을 별도로 열어 둔 대화형 CMD의 정상 잔존으로 볼 수 없다. 이로써 기존 Windows FAIL은 유지된다. 다만 종료 후 pause/배치 확인 문구는 확인되지 않았고 Python 종료 코드도 없어 세부 원인은 여전히 UNKNOWN이다. `evidence/windows_cmd_user_handoff.txt`, `ROOT_CAUSE_REPORT.md` 참조. 추가 코드·ZIP 수정 없음.

## Windows QA 폴더 추가 검토

실기기 원본 보고서·구조화 이벤트를 전달받아 확인했다 (`evidence/windows_native_qa/`). 전용 ConPTY의 CTRL+C 대조 시험과 Python/LISTEN 정리 후 cmd.exe 잔존 기록으로 Windows FAIL이 뒷받침된다. Python 종료 이후 Enter 입력도 `interaction`에 기록돼 있으나 종료 코드는 미기록이며 cmd.exe가 잔존해 단순 pause로 단정할 수 없다. 하네스 코드와 원본 콘솔은 Windows 로컬에만 있어 추가 확인이 필요하다. 추측성 수정 및 신규 ZIP 발행은 하지 않았다.

## ConPTY 하네스 원본 조사

추가 USB의 QA 하네스와 관련 로그를 조사했다. 내부 CMD는 ConPTY와 중간 Python worker 아래 실행되며, CTRL 이벤트 로그는 해당 worker의 핸들러 기록이다. ConPTY에 CR을 보냈지만 내부 CMD의 수신·대기 지점은 기록되지 않았다. 로그상 pause/배치 확인/내부 CMD 종료 마커도 검출되지 않았다. Windows FAIL은 유지하되 CMD 잔존의 직접 원인은 UNKNOWN으로 남는다. 원본 파일과 ZIP을 수정하지 않았다. `CONPTY_HARNESS_ANALYSIS.md` 참조.
