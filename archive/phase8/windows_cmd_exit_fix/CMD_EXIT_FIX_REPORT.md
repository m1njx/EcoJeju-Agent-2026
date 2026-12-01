# CMD 수정 판정

실제 잔존 원인이 미확정이므로 사용자 조건에 따라 제품 코드·배치·검증기·Manifest·Anchor를 수정하지 않았다. 이 판정은 기존 배치의 pause 가능성을 무해하다고 판정하거나 QA를 오판으로 확정하는 것이 아니다. Windows QA에서 사용한 정확한 실행 명령(`cmd /c`, `/k`, 직접 실행 여부), 생성 주체·부모 PID, Ctrl+C 이후 콘솔 마지막 화면과 제품 Python 종료 코드를 확보한 뒤 최소 수정 여부를 결정한다. `WINDOWS_RETEST_HANDOFF.md` 참고.

## 후속 승인된 핫픽스

이전 BLOCKED 시점 이후 사용자가 예방 수정을 명시적으로 허용했다. 두 배치 모두 기존 `if errorlevel 1 pause`를 제거했다. call 직전 ERRORLEVEL 환경변수 그림자를 지우고 call 직후 `%ERRORLEVEL%`을 저장한다. 130은 메시지 없이 그대로 `exit /b 130`; 0은 그대로 반환; 기타 코드는 안전한 오류 문구를 출력하고 원래 코드로 `exit /b`한다. 어떤 코드도 0으로 강제하지 않고 입력 대기를 요구하지 않는다. 배치가 CMD Ctrl+C 확인 프롬프트에 먼저 차단되면 위 코드에 도달하지 않을 수 있으며 이 동작과 Windows 특수 종료 코드는 실기기 미검증이다.

변경은 `Start_Evaluation.cmd`, `Start_EcoJeju.cmd` 및 내부 배치의 해시 갱신을 위한 `DELIVERY_MANIFEST.json` 세 ZIP 항목이다. `launch_product.py`, 공통 Python 탐색·venv·Job, Anchor, 데이터 및 wheel은 바이트 동일하다. `hotfix_evidence/batch_static.json`의 0/130/1/2/음수 모델은 cmd.exe를 실행한 결과가 아닌 정적 검증이다.
