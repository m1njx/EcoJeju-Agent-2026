# 보안 자체 회귀와 외부 신뢰 기준

B.2 독립 감사의 스레드 권한 판정 PASS와 두 보안 Major RESOLVED를 출처로 보존합니다. B.2의 종합 보안 판정은 PASS_WITH_RISK였습니다. 후보 B.2.1의 제품과 보안 독립 QA는 PENDING_REVIEW입니다.

- 일반·-O에서 스레드/세션 15/15 검사 통과. 미승인·만료·재사용·복사 컨텍스트·취소·지연·예외와 공유 원장 격리를 검사했습니다. 활성 범위 종료 전 열린 소켓에는 시점상 소급 효과가 없습니다.
- 일반·-O 배포 fixture 21/21 통과. 미등록 파일·빈 디렉터리, 링크, 교체, Manifest 누락과 불일치, 해시 검사 전 코드 실행 차단을 검사했습니다. 해시에 맞는 파일 집합이더라도 앵커 크기가 다르면 별도 fixture에서 중단됐습니다.
- 정식 검증기 해시와 검증 정책은 B.2와 같습니다. 기본 실행 전 외부 채널에서 받은 ZIP SHA-256을 대조해야 합니다. 동봉 Manifest는 발행자를 인증하는 서명이 아닙니다.
- 배포 ZIP에는 서버 키·비공개 키 파일·승인 원장·권리 미확정 PNG가 없습니다. 아카이브와 텍스트 증거에 키 형태 검색 0건입니다. 실행자는 별도 환경에서 무과금 모의 응답을 사용했습니다.
- 고정 버전 최초 PyPI 설치는 해시 고정 wheelhouse와 별도입니다. Windows 실환경 정책 및 네이티브 검증은 보류 상태입니다.

`evidence/security_normal.json`, `evidence/security_optimized.json`, `evidence/thread_b2/trace_evidence.json`, `evidence/artifact_audit.json`에 증거를 기록했습니다.
