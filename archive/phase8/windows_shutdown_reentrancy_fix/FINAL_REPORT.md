# 종료 안정성 최종 보고

판정: **FIX_VERIFIED_MAC_INDEPENDENT_RE_QA_PENDING**. Windows 실기기 및 대회 제출 승인을 의미하지 않는다.

새 ZIP `release/EcoJeju_Agent_Shutdown_Robust_PRIVATE.zip`: 80,175,768바이트, SHA-256 `377c749cab75069dd7b0a164a263a404c24cb05917823e3ba95588a93c37e2d6`.

독립 QA의 실제 ZIP 런처로 두 번째 SIGINT에 정리가 중단돼 부모 종료 후 자식·LISTEN이 남는 RED를 재현했다. 정리 중에만 중복 SIGINT·SIGTERM을 막고, 이전 핸들러를 복구하며 소유 그룹 종료 요청·2초 대기·필요 시 강제 종료·자식 대기, Job finally 정리로 수정했다. Windows Job·콘솔·PID 경합은 실기기 미검증이다.

Mac에서 느린 자식 대상 2~3회 SIGINT 20/20, 실패 0, 자식·LISTEN 잔존 0, 2.236~2.302초(중앙값 2.272초); 실제 Streamlit 11/11, 같은 포트 재기동 10/10, 후손 PID·LISTEN 잔존 0, 0.228~0.459초(중앙값 0.342초). 후자는 시험용 시스템 Python 링크를 사용했다. 실제 ZIP을 비키 항목만 재추출해 런처 해시·메타데이터 및 이중 SIGINT 재시험도 통과했다. 정상 종료·SIGTERM·준비 중 SIGINT·강제 종료·예외 및 Job 할당 실패 mock 범위는 회귀 보고서 참고.

공식 검증 일반·최적화 각 66/66, 분석·다운로드·모의 원장 회귀 통과. 변경 파일은 런처·RELEASE_ANCHOR·DELIVERY_MANIFEST뿐이며 38개 wheel·CMD·분석 payload는 동일하다. 키 원문은 읽지 않았고 키 항목 CRC는 NOT_VERIFIED. 유료 API 호출 0회. 기존 릴리스, PDF, USB 폴더는 보존했다.

새 후보의 독립 Codex 재QA PENDING_REVIEW. Windows 실제 콘솔 SIGINT, Job Object 할당/종료, PID 경합, Edge 분석, 오프라인 설치는 WINDOWS_RETEST_PENDING. OS가 종료 요청을 거부하는 경우나 모든 Windows 정책에서 10초 이내 종료를 보장한다고 주장하지 않는다. `INDEPENDENT_RE_QA_HANDOFF.md` 및 `WINDOWS_RETEST_HANDOFF.md` 참고.
