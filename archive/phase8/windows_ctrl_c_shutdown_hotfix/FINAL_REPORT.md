# Windows Ctrl+C 최소 수정 보고

신규 ZIP: `release/EcoJeju_Agent_Windows_Ctrl_C_PRIVATE.zip`  
크기 80,175,560바이트  
SHA-256 `c11bca57195295d83a22f1d6b5c367b21bec6ad5692d7d8c4251d2c44f4c1344`

기준 런처의 무제한 `Popen.wait()`를 0.25초 제한 대기 반복으로 바꿨다. 기존 SIGINT·Job Object·자식 소유 종료 경로를 유지했다. 변경된 배포 항목은 `launch_product.py`, `RELEASE_ANCHOR.json`, `DELIVERY_MANIFEST.json` 세 개다. 두 CMD, Python 탐색, venv 복구, wheel, 검증기 및 분석 payload는 동일하다. Windows 원본 QA 파일은 Mac에서 확보하지 못했다.

Windows mock에서 대기 반복과 Ctrl+C·Job 할당 실패·종료 예외 시 정리를 확인했다. Mac의 실제 런처/Streamlit에서 SIGINT 종료 코드 130과 포트 해제를 확인했고, 별도 Mac 프로세스 시험에서 동일 포트 재사용 3회와 무관 리스너 보존을 확인했다. 추가 SIGTERM 시험의 첫 포트 바인딩은 EADDRINUSE로 실패했으나 해당 포트 LISTEN 프로세스는 보이지 않았고 원인은 미확정이다. 재사용 옵션이 적용된 별도 회차는 성공했다. Windows 실제 Ctrl+C·Job·배치 프롬프트 및 동일 포트 재기동은 NOT_VERIFIED다.

공식 검증기 일반 및 `python -O` 각각 66/66 PASS. Q08~Q11·Q03→Q06, 허위 999, 5종 다운로드, 모의 승인·중복 원장 및 이전 부분 설치 복구 회귀 PASS. 패키징된 실제 런처·Anchor·Manifest 해시는 일치하며 비키 53개 및 중첩 압축 39개 CRC, wheel 38개, PDF 미포함을 확인했다. 키 원문은 읽지 않았으므로 키 항목 CRC는 NOT_VERIFIED. 실제 유료 API 호출 0회.

독립 Codex QA는 PENDING_REVIEW, Windows 실기기는 WINDOWS_RETEST_PENDING, 제출은 NOT_READY. 새 ZIP에서 두 CMD의 실제 Ctrl+C 및 Edge OFFLINE·MOCK_LIVE 분석과 다운로드를 재검증한다. 기존 ZIP, PDF, USB 폴더는 변경하지 않았다. `CODEX_CROSS_QA_HANDOFF.md`, `WINDOWS_RETEST_HANDOFF.md` 참조.
