# 최종 ZIP 청정 설치·재실행

최종 ZIP SHA-256: `a7c92355185e822123c527f56628882ab053690fcb4883c395b98e52a4649716` / 1124967bytes. 새 임시 경로에 이 ZIP을 직접 추출하고 사용자 가이드의 표준 런처를 `--port 8661 --no-browser --no-live-api`로 실행했습니다. 개발 키/PYTHONPATH/가상환경을 전달하지 않았습니다. 코드 import 전에 파일114개의 목록·크기·SHA/NFC/링크를 검사하고 별도 staged 사본을 다시 검사했습니다.

macOS arm64 / Python3.14.5 / 별도 HOME와 독립 venv. 고정36개 의존성을 PyPI에서 설치했고 pip check 정상입니다. 개발 프로젝트·Playbook 절대 경로에 의존하지 않는 runtime_root와 sys.prefix를 evidence에 기록했습니다. Playbook import False, 키 전달 False. 완전 오프라인 최초 설치는 wheelhouse가 없어 미검증이며 인터넷이 필요합니다. 설치 이후 Offline/Mock 런타임은 외부 API0회로 확인했습니다.

최종 추출본66PASS / -O66PASS. 데이터4종·7개 지표·기존5문항·LIMITED/UNSUPPORTED·승인/호출/비용 가드를 실제 실행했습니다. 최종 추출 앱 Chrome1440/375와 동일 코드의5개 해상도 매트릭스도 수행했습니다. 런처 SIGTERM→자신의 자식 프로세스 종료·포트닫힘→같은 전용venv 재실행→HTTP200을 확인했습니다. 재실행 시 PyPI 재설치 없음. 종료 후 해당 포트닫힘을 확인했습니다. evidence/launcher_restart.json 참조.

현재 모델 접속이나 최신 요금을 확인한 것이 아니며 실제 API0회입니다. Windows 설치/런처는 정적 분석만 수행하여 NOT_VERIFIED입니다. 기존8599/8600 등 사용자 서버와 Baseline A를 변경하지 않았습니다.
