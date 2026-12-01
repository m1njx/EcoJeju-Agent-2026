# 종료 및 회귀 시험

`test_windows_mock.py`: 0.25초 제한 대기 반복, Ctrl+C cleanup, Job 할당 실패, 종료 예외 시 핸들 정리, 자식 비정상 종료의 모의 검증 PASS. `test_process_posix.py`: 격리된 Mac 프로세스에서 같은 포트의 시작→SIGINT→종료 코드 130→포트 재사용 3회 및 다른 리스너 보존 PASS. 이 시험은 Windows 실제 콘솔과 Job Object를 모의한 것이다.

`test_actual_launcher.py`: Mac에서 변경된 실제 런처로 Streamlit health 확인 후 SIGINT, 종료 코드 130, 포트 해제 PASS. 시험 목적의 시스템 Python 링크를 이용했으므로 청정 설치나 Windows 실기기 검증이 아니다. 이전 부분 payload 복구, venv 모의·의존성 검증, 데이터 및 중복 원장 회귀는 evidence 참고. 두 CMD는 기준 ZIP과 바이트가 같고 같은 공통 경로를 사용함을 비교했으나 CMD 실제 동작은 Windows에서 확인해야 한다.

추가 Mac SIGTERM 실제 런처 시험의 첫 회차는 서버 종료 후 `SO_REUSEADDR` 없는 즉시 재바인딩이 `EADDRINUSE`로 실패했다 (`evidence/actual_sigterm_test.log`); 검사 시 해당 포트의 LISTEN 프로세스는 관찰되지 않았다. 원인은 확정하지 않았다. 재사용 옵션을 적용한 별도 회차는 종료 코드 143 및 바인딩 PASS (`evidence/actual_launcher_sigterm.json`). 따라서 모든 포트 재바인딩 조건에서 성공했다고 주장하지 않으며 Windows 실기기에서 실제 동일 포트 재기동을 확인해야 한다.
