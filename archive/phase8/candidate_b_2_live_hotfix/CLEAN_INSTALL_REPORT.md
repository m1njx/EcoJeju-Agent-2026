# Mac 최종 ZIP 청정 설치

정식 검증기와 런처를 새 프로필에서 실행했습니다. 첫 검증 묶음의 브라우저와 단위 작업 이후에는 외부 실행 안내 텍스트를 정정하고 ZIP·배포 Manifest를 다시 만들었습니다. payload SHA-256과 정식 실행 코드 해시는 그대로였으며 최종 ZIP에서도 새 프로필과 가상환경으로 다시 설치했습니다.

- 실행 명령 `python3 -I -S launch_product.py --port 64572 --no-live-api --no-browser`
- 아카이브 CRC 및 SHA-256 확인, macOS 27.2.1 arm64, Python 3.14.5 새 가상환경, 고정 requirements 설치, pip check, 앱 코드 import 전 payload 114개 검사 확인
- 설치 시간 단축을 위해 기존 무키 설치에서 받은 공개 PyPI HTTP 캐시만 새 프로필에 시드했습니다. 최초 인터넷 없는 일반 설치 검증은 별도입니다.
- 최종 앱 브라우저 HTTP 200, 2문항 분석 및 10개 파일 확인
- 최종 앱 추가 검사에서 브라우저 선택자와 한국어 숫자 접미사 매칭을 바로잡았습니다. 최초 검사 로그와 최종 화면 검사를 별도로 보존했습니다.
- 재실행 HTTP 200 `True`, SIGTERM 종료 코드 `143`, 포트 해제 `True`
- 무승인 LIVE 및 테스트 전용 서버의 활성화 차단을 확인했습니다. 이 테스트에서 실제 승인 원장 0개, OpenAI API 0회였습니다.

근거 `evidence/clean_install_final.json`, `evidence/clean_install_final.log`, `evidence/restart_final.json`, `evidence/final_package_smoke.json`, `evidence/ui_gate.json`.
