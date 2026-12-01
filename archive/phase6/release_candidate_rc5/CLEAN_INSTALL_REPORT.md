# ZIP 추출본 새 환경 설치

판정 PASS(검증한 macOS/arm64 범위). Python `3.14.5`, OS `macOS-27.2.1-arm64-arm-64bit-Mach-O`, 아키텍처 `arm64`. 기존 dev 환경이나 RC2 venv를 재사용하지 않고 새 venv를 만들었다. venv prefix와 base_prefix가 다르고 include-system-site-packages=false다. 설치36개+pip 총37개를 확인했다.

`check-zip`→새 경로 추출→`python -m venv`→`pip install --only-binary=:all: -r requirements.txt`→`pip check`→`check`→`verify`→`-O verify` 모두 종료0이다. 기본54/54 및 최적화54/54, Mock5문항/실제 Mock 도구13개, 7지표 원본 오라클,5종 다운로드·위조 거절·임시 승인 재사용 검사 통과다. 반복54개를 별도 고유54개로 합산하지 않는다.

최초 설치는 PyPI에서 wheel을 실제 HTTPS 다운로드했다. TLS 검증 해제나 trusted-host 우회를 쓰지 않았다. wheelhouse는 없으므로 완전 오프라인 최초 설치 PASS가 아니다. 설치 후 런타임은 키 없는 offline_policy로 외부 네트워크를 차단하고 동작했다. 각 실행 root는 외부 검사기의 비공개 검증 사본이며 원래 개발 프로젝트의 데이터/Playbook 경로를 사용하지 않는다.

실제 단계별 명령·소요·종료코드: evidence/clean_install.json. 설치 로그 clean_install.log와 pip_check/freeze/verify/verify_optimized 로그를 보존한다. 결과는 scratch/clean/verification*/에 있다. 다른 OS/센터 Windows11·CPU/GPU 동등 환경·오프라인 wheel 배포는 미검증이다.
