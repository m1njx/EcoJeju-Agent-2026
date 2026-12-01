# 오프라인 의존성
기존 검증 wheel 38개, 잠금 requirements, 해시 manifest를 ZIP에 포함한다. 고정 manifest의 해시와 wheel 38개 파일 집합·크기·SHA-256을 사전 검사하고 Windows pip에 `--no-index --find-links --only-binary=:all: --require-hashes` 및 pip check를 적용한다. 실제 새 패키지의 Windows 오프라인 설치/import는 미검증이다. ZIP은 약 76.46 MiB이며 공식 대회 업로드 최대 크기는 확인하지 못했다.
