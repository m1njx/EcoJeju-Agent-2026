# 청정 추출·설치·실행

`tools/clean_install.py`로 새 임시폴더와 별도 venv를 생성하고 pinned requirements36개를 binary wheel로 설치·pip check·검증 실행했다. 초기 설치와 최종 코드 동결은 구분한다. 최종 Manifest `a660a1716c96b4f0f28522bc6e5dd8d5738faf279d8f3982c6b03c2e96f48d77`를 새 경로에 다시 추출하여 같은 청정 venv에서 배포54개 검사와 Chrome을 수행했다. 또 외부 사용자ZIP .command가 독립 HOME/venv_rc6_1에서 최초 설치한 앱을 실제 접속·분석·5다운로드했다. 이전 RC6 venv를 덮어쓰지 않는다.

최종 배포 검사: 54/54, failures=0, errors=0. 무결성검사 후 프로젝트 import·staging을 수행한다. final_environment.json/one_click_environment.json은 실제 새경로·PID·포트·Manifest를 연결한다. 최종 변경은 의존성 목록을 변경하지 않았으며 초기 설치 뒤 최종코드로 재검증했다.

Mac 실제 Python3.14.5 arm64 환경의 정보는 clean_install.json에 보존한다. 권장 Windows Python3.12 x64는 wheel/런처 정적검토만 했다. PyPI HTTPS를 쓰는 최초설치와 이후 API없는 OFFLINE을 구분한다. wheelhouse 미동봉이며 완전오프라인 최초설치 PASS를 주장하지 않는다. 사용자 프로젝트·Playbook·키·운영원장을 설치에 참조하지 않는다.
