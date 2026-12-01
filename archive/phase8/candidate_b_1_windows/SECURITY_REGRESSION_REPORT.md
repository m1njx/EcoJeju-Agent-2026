# 배포 보안 회귀

정상 패키지 검증과 거절 결과를 일반 실행 및 Python -O에서 각각 19개씩 확인했습니다. 파일 및 Manifest 누락, 추가 파일·미등록 모듈 이름, 해시 변경, 심볼릭 링크, 읽기 중 같은 내용의 파일 교체를 확인했습니다. 거절한 payload에서는 분석 출력 폴더가 생성되지 않았습니다. 테스트 입력은 평문과 주석만 포함한 무해한 fixture입니다. 실행용 공격 코드 또는 취약점 우회 재현은 범위에서 제외했습니다.

Candidate B의 기존 독립 보안 Major 1과 2는 RESOLVED입니다. B.1은 import 전에 정확한 파일·디렉터리 집합과 SHA-256을 확인하며 바깥 Manifest 누락을 추가로 차단합니다. 이 변경의 독립 보안 판정은 PENDING_REVIEW입니다. 외부 신뢰 채널로 ZIP 해시를 받아 대조해야 하며, 온라인 최초 설치의 의존성 다운로드와 venv 신뢰 경계는 기존 감사의 잔여 사항입니다.

Windows 변경 분기는 macOS에서 교차 API 메타데이터 fixture로 검증했습니다. Win32 실제 파일 잠금 및 링크 동작은 Galaxy Book 검증에서 확인합니다. 일반·최적화 명세와 실제 반환값은 evidence/security_normal.json 및 evidence/security_optimized.json에서 확인할 수 있습니다.
