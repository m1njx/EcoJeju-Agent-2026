# Windows 런처
두 런처는 스크립트 기준 공통 `windows_launch.cmd`에 위임하며 venv, `py -3.12`, PATH 순서와 64비트/3.12 확인 및 WindowsApps 제외를 적용한다. 공백 인용과 호출 경로는 정적 검사만 했다. CMD 더블클릭, PowerShell 및 설치 상태별 실제 동작은 Windows에서 재검증해야 한다.
