# 배포 결정

Candidate B.2.3을 별도 제출 후보로 생성했다. 동결 B.2.2의 레거시 LIVE 시간 제한이 상품 내 결함으로 재현됐고, 제한을 넘긴 작업도 즉시 폐기할 수 있도록 기존 경로의 실행과 계상을 분리했다. Q08의 원격 연결 세부 원인은 확인되지 않았다.

- 실행 ZIP은 submission/EcoJeju_Agent_Candidate_B_2_3.zip이다.
- 새 SHA-256, ZIP 내부 Manifest, 외부 신뢰 파일과 PDF 해시를 PACKAGE_MANIFEST.json, RELEASE_ANCHOR.json, EXTERNAL_TRUST_B23.json, SHA256SUMS.txt에 기록했다. 독립 검증 시 배포 채널과 분리된 신뢰 경로에서 해시를 대조해야 한다.
- 배포 ZIP 항목은 8개이며 내부 payload는 Manifest를 포함해 114개다. Windows 파일 검증기 바이트를 B.2.2와 비교했다. Windows 실환경은 DEFERRED_BY_USER다.
- ZIP 밖의 기획서는 B.2.3 버전으로 15쪽 전부를 렌더링했다. 한국어 폰트와 글자 범위, 비교표·제품 차트·페이지 번호·버전·검증 범위를 확인했다. 13쪽의 이전 B.2.2 HTTP 200 12건과 이번 B.2.3 실제 요청 0회는 다른 실행이다.
- Baseline A와 B~B.2.2의 기록된 파일 SHA-256 총 3,285건을 수정 전후 대조했다. B.2.2 감사 대상 ZIP·PDF·증거와 기존 서버는 별도로 보존했다. 수정 코드와 문서는 B.2.3용 작업 사본 및 이 폴더에만 있다.
- 독립 검증 PENDING_REVIEW · 실제 GPT 종단 NOT_RUN_PENDING_APPROVAL · 현재 제출 NOT_READY. 업로드와 실제 Windows 검증은 수행하지 않았다.
