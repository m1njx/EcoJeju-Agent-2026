# RC3 구현 변경

기존 RC1·RC2·MAIN·DATA·DESIGN·QA는 읽기 전용이다. 변경은 이 신규 RC3 폴더에만 있다.

- submission/verify_release.py: 외부 독립 검사·ZIP 검사·엄격한 Manifest·정확한 파일/디렉터리 집합·크기/SHA·파일 종류·읽기 안정성 검사를 제공한다.
- snapshot/run_offline.py: 프로젝트를 import하지 않는 종료 코드2의 안내 진입점이다. 예전 직접 실행 명령을 자동 호환하거나 우회하지 않는다.
- 통과한 바이트만 비공개 임시 실행 사본에 만들고 재검사한 후 읽기 전용으로 실행한다. 출력과 신뢰한 venv는 payload 밖에 둔다. 실제 프로젝트 모듈은 새 자식에서 그때 처음 import한다. SIGTERM/중단 시 자신의 자식과 임시 사본을 정리한다.
- 실제 키 값을 조회하지 않는 환경 허용목록을 사용한다. HOME/TMPDIR도 임시 런타임으로 분리한다. --multi-source 또는 기존 환경 Flag의 정확한 true만 선택하며 기본 false를 유지한다.
- Manifest 자기 해시는 내부 목록에 넣지 않고 외부의 신뢰한 SHA로 그 전체 바이트를 검증한다. 내부 Manifest는 자기 인증서가 아니다.

RC2 복사본에서 90개 파일은 바이트가 같고 9개는 런처·Manifest·안내 문서다. 변경된 Python은 run_offline.py 1개뿐이다. Agent/Engine/UI/Source Registry/Metric/Completion/CSV·폰트·SVG·공식 원본과 정제본의 바이트는 유지했다. 오래된 RC2 복사 감사 목록 packaging_manifest.json은 새 사본에서 제거하고 외부 역사 증거로 보존했다. 이는 실행에 필요한 입력20개나 데이터 검증 항목을 제거한 것이 아니다. 실제 ZIP은 99개 파일이며 부록 final_copy_changes.json에 모든 차이가 있다.

별도의 가상환경 신규 설치나 전체1818개 재실행은 이번에 하지 않았다. 외부 호출 금지에 따라 설치가 끝난 기존 RC2 venv를 읽기 전용으로 사용했다. 새 독립 QA 전 MAIN 통합/최종 제출 승인은 없다.
