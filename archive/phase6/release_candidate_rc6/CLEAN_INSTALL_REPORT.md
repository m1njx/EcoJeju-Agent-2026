# 사용자용 ZIP 청정 설치

최초 새 임시 디렉터리·새 venv에서 requirements36개를 실제 설치하고 pip check를 수행했다. 이후 최종 payload `cac74fb8c16be058168b39faa9945ab4e5b9e0a8c1bcb580e1def882e1622529`를 같은 독립 venv에서 별도로 검증했다. 최종 사용자 outer ZIP도 새 폴더에 해제해 안내된 launch_product를 실행했고, 개인 HOME을 임시 디렉터리로 분리한 별도 사용자 venv가 생성됐다. 설치 로그는 evidence/pip_install.log, pip_check.log, one_click_install.log, one_click_final.log에 있다.

최종 사용자 경로 검사 상태: PASS. 8613 실제 앱에서 서귀포388·5개 다운로드를 대조한다. 실제 라이브 인증/키/유료 요청 없이 `--no-live-api`로 검사했다. 최종 코드의 native 배포 검사: {'tests': 54, 'passed': 54, 'failures': 0, 'errors': 0, 'mock_cases': 5, 'mock_tool_calls': 13, 'actual_api_calls': 0, 'runtime_root': '/private/var/folders/pc/1hfjv8gs17vc4qcl1h6phjs40000gn/T/ecojeju-rc6-rrui48zt/package', 'python_prefix': '/private/var/folders/pc/1hfjv8gs17vc4qcl1h6phjs40000gn/T/ecojeju-rc6-clean-02hwka76/venv', 'playbook_loaded': False, 'cases': {'normal': {'status': 'COMPLETED', 'denominator': 1294}, 'unsupported': {'status': 'UNSUPPORTED', 'denominator': None}, 'comparison': {'status': 'LIMITED', 'denominator': 1294}, 'quality': {'status': 'COMPLETED', 'denominator': 70}, 'multistep': {'status': 'COMPLETED', 'denominator': 70}}, 'status': 'PASS', 'manifest_sha256': 'cac74fb8c16be058168b39faa9945ab4e5b9e0a8c1bcb580e1def882e1622529'}. 별도 기준으로 파일목록/해시를 확인하고 코드를 import했다.

최초 설치는 PyPI HTTPS가 필요하다. wheelhouse가 없어 완전 오프라인 최초 설치PASS라고 주장하지 않는다. 설치 이후 오프라인 분석만 외부 API 없이 검증했다. Mac Python3.14 실측이며 Windows3.12는 wheel·정적 검토, 실제 Windows는 미검증이다. 개발 프로젝트 절대 경로/Playbook/기존 venv에는 의존하지 않는다.


## 현재 로컬 실행

제품 URL: http://127.0.0.1:8610 . 최종 payload Manifest `cac74fb8c16be058168b39faa9945ab4e5b9e0a8c1bcb580e1def882e1622529`의 독립 venv/검증 단계로 실행했다. 기본 OFFLINE,4종 자료, 유료 세션 미활성화 상태를 실제 Chrome에서 확인했다. 이번 Codex 유료/API 호출0회. 기존8599/8600은 유지한다. 시작 명령은 `python3 -I -S run_product.py`(개발 루트) 또는 배포본 Start_EcoJeju 스크립트다. 기존 프로젝트 키는 서버 로더가 지정 디렉터리에서만 나중에 읽으며 AI는 열람하지 않았다. 실제Live는 화면에서 새 한도·전송 동의 후 질문을 실행할 때만 가능하다.

최종 바깥 ZIP의 START_HERE 격리 실행 설명을 보완했다. 실행파일6종·내부payload는 청정E2E본과 바이트 동일함을 확인했고, 최종ZIP을 새폴더해제하여 실제 .command(755)로8615시작/health200도 확인했다. HTTP200은 시작 검증이며 Agent E2E는 별도의54개검사/Chrome101흐름/415다운로드로 판단했다. evidence/final_outer_launcher.json 참조.
