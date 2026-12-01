# Windows CMD 종료 핫픽스 독립 교차 QA

**판정: CROSS_QA_PASS_WINDOWS_RETEST_PENDING**. 접근 가능한 Mac 범위에서 제출 차단 결함을 재현하지 않았으며 최신 ZIP은 Windows 실기기 재검증으로 전달할 수 있다. 이 판정은 Windows 통과나 최종 대회 제출 승인이 아니다.

대상 `phase8/windows_cmd_exit_fix/release/EcoJeju_Agent_Windows_CMD_Exit_FIXED_PRIVATE.zip`: 실측 **80,176,036 bytes**, SHA-256 `446de6584fad188d42513196d3bcd94dfaf5d10cc09e0e0430219807e0090eff`, 기준 일치. 시험 후에도 동일했다. 환경은 macOS 27.2.1 arm64, Python 3.14.5. 새 QA 폴더의 실제 ZIP 추출본에서 실행했으며 Streamlit은 격리 HOME의 시스템 Python 링크를 사용했다. 청정 Windows 설치를 의미하지 않는다.

| 항목 | 판정 | 근거와 한계 |
|---|---|---|
| ZIP·변경 범위 | PASS | 이전 ZIP SHA `377c749cab75069dd7b0a164a263a404c24cb05917823e3ba95588a93c37e2d6` 확인 후 비교. 비밀 키 항목 제외 시 변경은 `Start_Evaluation.cmd`, `EcoJeju_Agent_Candidate_B_2_3/Start_EcoJeju.cmd`, `EcoJeju_Agent_Candidate_B_2_3/DELIVERY_MANIFEST.json` 3개. 파일 추가·삭제 0. `launch_product.py`, `windows_launch.cmd`, `RELEASE_ANCHOR.json`, 분석 payload와 데이터, wheel은 바이트 동일. |
| 구조·무결성 | PASS | 외부 54항목 중 비밀 제외 53개 CRC 및 내부 39개 아카이브 CRC 정상, 배송 Manifest 8개·Anchor 런처/검증기/payload·wheel 38개와 잠금 해시 일치. 키 항목 CRC는 NOT_VERIFIED. 외부 SHA 일치와 키 항목 CRC 검사는 다르다. |
| 배치 종료 코드 | PASS — 정적 범위 | 두 진입점의 call 직후 종료 코드 저장, 130 별도 반환, 0 반환, 그 밖의 저장 코드와 stderr 메시지, 최종 `exit /b` 확인. `pause` 명령 없음. 평가 진입점의 키 누락·ACL 사전 실패는 별도로 1을 반환한다. 실제 Windows 반환·Ctrl+C 분기는 NOT_VERIFIED. |
| 중복 SIGINT 및 Mac 실제 앱 | PASS | 기존 재현 조건 20/20 부모 130·자식 및 LISTEN 미잔존·실제 제품 같은 포트 재기동 20/20. 실제 Streamlit SIGINT 10회, SIGTERM 10회에서 각각 130/143·LISTEN 해제·실제 동일 포트 재기동 성공. 별도 프로세스 트리 4회에서 기록한 후손 PID 미잔존. |
| OFFLINE·MOCK_LIVE 및 다운로드 | PASS | 두 모드의 Q08 3753, Q09 2603, Q10 70행/188, Q11 43행, Q03→Q06, 999 위조 거절, 5종 다운로드와 모의 예약/중복 제출 회귀를 실제 사본에서 실행. 외부 API 0회. |
| Windows CMD·Job·Edge | NOT_VERIFIED | Mac 정적 분석 및 POSIX 신호는 Windows 콘솔 Ctrl+C, `Terminate batch job (Y/N)?`, 0/130/실제 Windows 코드, Job Object, Edge 및 다운로드 실기기 결과를 대체하지 못한다. |
| 증거 덮어쓰기 | 확인된 이력 | 기존 자체시험 상세 5개가 덮어써졌다는 개발 담당자 공개 기록을 확인했다. 현재 다섯 파일은 각각 현재 hotfix 사본과 해시 일치하나, 옛 바이트가 복구됐음을 증명하지 않는다. 기존 보고서 및 이전 독립 QA를 포함해 이번에 선정한 보호 대상 10개는 감사 전후 해시 불변. 이번 QA 결과는 별도 경로에 독립 재생성했다. |

## 배치 수정의 실제 범위

두 진입점은 `set "ERRORLEVEL="` 이후 공통 배치 `call`에 이어 `set "ECOJEJU_EXIT=%ERRORLEVEL%"`로 결과를 보존하고 명시적으로 `exit /b` 한다. 반환 코드 130은 일반 오류 메시지나 pause 없이 반환하고, 0은 정상 반환하며, 기타 런처 오류는 코드가 포함된 메시지를 stderr에 출력한 뒤 저장된 코드를 반환하도록 작성돼 있다. 공통 배치의 Python 실행 후 `exit /b %errorlevel%`는 이전 ZIP과 동일하다. 이는 **소스 구조의 판독**이며 실제 Windows Ctrl+C가 call 다음 줄에 도달하는지는 확인하지 않았다.

`exit /b`는 배치 반환이고 이미 열려 있던 대화형 CMD 전체를 닫는 계약이 아니다. `cmd /c`는 전용 명령 완료 후 종료, `cmd /k`와 대화형 셸은 유지되는 사용 방식이므로 구분해야 한다. 이전 Windows 전용 ConPTY 시험에서 Python·LISTEN 정리 후 QA가 연 `cmd /c`가 남은 것은 실제 실패 보고이며 정상 대화형 프롬프트라고 재분류하지 않는다. `pause`가 그 직접 원인이라는 증거도 없다. Windows 콘솔의 배치 종료 확인과 이벤트 전파를 포함한 원인은 **UNKNOWN / UNRESOLVED_RISK**다.

재현한 BLOCKER 및 MAJOR는 없다. Windows의 Job Object 할당 실패와 `taskkill` 실패가 겹칠 때의 실제 후손 정리 및 CMD 콘솔 경계는 미검증 위험으로 남는다. Mac에서 원시 바인더는 재사용 옵션이 없을 때 `TIME_WAIT` 중 오류 48을 보였지만 실제 제품은 20/20 같은 포트에서 재기동했다. 이는 과거 Windows CMD 잔존의 원인을 증명하지 않는다.

Windows 전달 후 필수 조건은 `WINDOWS_RELEASE_GATE.md`에 기록했다. 실제 두 CMD의 단일·중복 Ctrl+C, 확인 프롬프트, 반환 코드·전용 CMD 종료, 후손·LISTEN과 같은 포트 재기동, Edge OFFLINE/MOCK_LIVE와 실제 다운로드 5종을 확인해야 한다. 운영 원장·기존 ZIP·PDF·USB와 키 원문은 열거나 수정하지 않았다. 키를 포함하는 ZIP 자체의 해시를 계산한 것은 키 항목을 읽은 것이 아니다. 외부 유료 API 호출과 제출은 하지 않았다.

공식 배포 검증기를 동일 추출본에서 일반 모드와 `python -O`로 각각 실행한 결과 `check-zip` 0, `verify` 0이며 각 **66/66 PASS**다. 명령과 로그는 `EVIDENCE_INDEX.md`에 있다. 이 검증은 Windows CMD 이벤트를 실측하지 않는다.
