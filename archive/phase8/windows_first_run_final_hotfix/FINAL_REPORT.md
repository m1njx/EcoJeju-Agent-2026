# Windows 최초 실행 수정 보고

새 비공개 ZIP: `release/EcoJeju_Agent_Windows_First_Run_PRIVATE.zip`  
크기 80,175,468바이트  
SHA-256 `63c397eccb2519fe14362a7bf6edbf63253cc64a45f05361239d415fec94e8d4`

기준 ZIP 대비 변경 파일은 `launch_product.py`, `windows_launch.cmd`, `START_HERE.md`, `RELEASE_ANCHOR.json`, `DELIVERY_MANIFEST.json`이다. 공통 Python 3.12 x64 검색·명시 경로, 가상환경 검증 및 보존형 복구, Windows Job Object 기반 자식 정리를 추가했다. 두 외부 CMD 및 분석 payload·38개 wheel은 그대로다. Windows 원본 QA 로그는 Mac에서 확인하지 못해 Python 탐색과 Ctrl+C의 실제 단일 원인은 확정하지 않았다.

Mac에서 가상환경 실패와 성공을 모의해 복구·기존 파일 보존·실패 시 포인터 불변을 확인했다. 주요 import·핀·pip check 호출 정책은 모의 검증했다. 이 시험은 실제 Windows Streamlit 제거·오프라인 설치가 아니다. POSIX 자식 서버의 Ctrl+C 후 포트 해제와 다른 리스너 보존을 확인했다. Windows Job Object·포트 선점·Ctrl+C는 NOT_VERIFIED다.

정식 검증기 일반 66/66, `python -O` 66/66 PASS (`evidence/verify_normal/verification.json`, `verify_optimized/verification.json`). 무과금 Q08~Q11·Q03→Q06, 허위 999·다운로드 5종·중복 예약, 이전 부분 설치 복구 회귀 통과. 비키 53개 CRC와 중첩 39개 CRC 통과, 키 원문을 읽지 않아 키 항목 CRC는 NOT_VERIFIED. Anchor·Manifest·런처 해시 일치, PDF는 ZIP에 없다. 기존 ZIP 및 PDF 해시 재확인 일치. 유료 API 호출 0회.

새 변경에 대한 독립 Codex QA는 PENDING_REVIEW, Windows 실기기는 WINDOWS_RETEST_PENDING, 제출 상태는 NOT_READY다. 특히 기존 환경·설치 완료 표시만 남은 사례, 완전 오프라인 설치, Job 할당 및 Ctrl+C 후 포트, 두 CMD와 평가 키 ACL, Edge·다운로드를 새 ZIP으로 검증해야 한다. Python 3.12 x64는 ZIP에 포함되지 않았으므로 별도 설치가 필요하다. 기존 `FINAL_SUBMISSION_USB/`는 변경하지 않았다.
