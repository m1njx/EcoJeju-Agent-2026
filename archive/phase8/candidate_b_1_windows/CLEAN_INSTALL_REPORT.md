# Mac 청정 설치와 정식 실행

macOS arm64, Python 3.14의 새 프로필과 새 venv에서 최종 B.1 ZIP을 외부 SHA-256으로 대조하고 추출했습니다. 정식 런처에 `-I -S --no-live-api --no-browser`를 전달했습니다. 검사기가 114개 내부 파일과 staging을 앱 import 전에 검증했습니다. 고정 의존성 36개 최초 설치와 pip check가 통과했습니다. 의존성 다운로드에 PyPI를 사용했습니다.

Chrome에서 제품 질문·출처·다운로드를 검증하고, 작업에서 생성한 프로세스만 정상 종료했습니다. 같은 설치본을 다시 실행해 localhost health HTTP 200을 확인하고 포트를 반환했습니다. 실제 키 및 이전 승인 기록을 로드하지 않았습니다.

재현 명령은 evidence/clean_install.json, 종료·재실행은 evidence/restart.json에 있습니다. ZIP과 내부 파일의 금지 이름 및 키 형태 문자열 검사 121개에서 발견 0건입니다. 원본 공개 자료와 런타임 지표 파일의 매니페스트 항목은 동일합니다. 이 설치 기록은 Windows 실기기 판정을 제공하지 않습니다.
