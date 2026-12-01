# 최종 독립 교차 QA

**판정: CROSS_QA_PASS_WINDOWS_RETEST_PENDING**. Mac에서 실행한 범위에서 이전 BLOCKER는 재발하지 않았다. Windows 실기기 재검증으로 전달할 수 있으나, Windows 통과나 제출 승인이 아니다.

- 대상: `phase8/windows_shutdown_reentrancy_fix/release/EcoJeju_Agent_Shutdown_Robust_PRIVATE.zip`
- 실측 크기: 80,175,768 bytes. 실측 SHA-256: `377c749cab75069dd7b0a164a263a404c24cb05917823e3ba95588a93c37e2d6`. 제시 기준과 일치하며 시험 후에도 동일하다.
- 시험 환경: macOS 27.2.1 arm64, Python 3.14.5. 실제 제품 런처는 ZIP에서 추출한 사본이다. 실제 Streamlit 시험은 격리 HOME에 기존 시스템 Python을 연결한 것으로 청정 설치 검증이 아니다. 테스트 하위 프로세스는 최소 환경변수로 시작했다. API 호출 0회.

| 항목 | 판정 | 독립 근거와 한계 |
|---|---|---|
| ZIP·Anchor·Manifest | PASS | 외부 54개 항목 중 비밀 항목 제외 53개 CRC, 내부 payload와 wheel 38개 CRC; delivery 8개, anchor, wheel·lock 해시 일치. 제공된 외부 SHA 기준과 ZIP 일치. 키 항목 CRC는 NOT_VERIFIED. |
| 변경 범위 | PASS | 해시로 식별한 이전 Ctrl-C ZIP과 비밀 항목 외 비교 시 런처·Anchor·delivery Manifest 세 파일만 다름. 추가·삭제 0. 키 내용 비교는 하지 않음. |
| 이전 중복 SIGINT BLOCKER | PASS | 기존 독립 재현 스크립트 조건 20/20: 부모 130, 자식 PID와 LISTEN 미잔존, 수동 정리 0, 각 포트에서 실제 제품 재기동 20/20. 시험 전체 소요 2.359~2.393초. |
| 빠른 중복 신호 | PASS | SIGINT 간격 0, 0.1, 0.5, 1, 5ms 각 5회, 총 25/25에서 자식·포트 미잔존. 해당 조건에 한정된 실험이다. |
| 단일·삼중 SIGINT와 후손 | PASS | 실제 `run_wait`에 신호 지연 자식과 SIGTERM 무시 후손을 붙인 2건 모두 부모 130, 자식과 후손 PID 부재, LISTEN 부재, 핸들러 복원 확인. |
| 예외·이미 종료된 자식 | PASS | 실제 자식에 첫 SIGTERM 전송 실패를 주입하자 SIGKILL 경로 후 자식·포트 부재, 핸들러 복원. 종료 코드 7인 이미 종료된 자식 처리 확인. 가짜 프로세스 정리 예외에도 핸들러 복원. 모든 OS 오류 조합을 검증한 것은 아님. |
| 실제 앱 신호·재기동 | PASS | 제품 HTTP health 확인 후 SIGINT 10회, SIGTERM 10회: 각각 종료 130/143, 해당 포트 LISTEN 0, 동일 제품 동일 포트 재기동 20/20. 각 10회 전체에서 모든 후손 PID를 추적한 것은 아니며 별도 4회 트리 추적에서 기존 자식·후손 PID 잔존 0. |
| 시작 중·포트 점유 | PASS | 준비 중 SIGINT 3회와 시작 직후 1회에서 130, LISTEN 부재. 다른 시험용 프로세스가 점유한 포트에서 런처는 2로 종료했고 기존 점유자는 유지됨. |
| 제품·보안 회귀 | PASS | 배포물 정식 검증 일반 66/66, `-O` 66/66; OFFLINE·MOCK_LIVE, 수치·문맥·5종 다운로드·999 위조·모의 예약 및 파일 무결성 검사 통과. 실제 외부 API 호출 없음. |
| Windows 코드 | NOT_VERIFIED | 정적 분석과 mock만 수행. Windows 콘솔 Ctrl+C, 실제 Job Object, PID·포트, CMD, CP949, 오프라인 wheel 설치·복구, Edge·ACL 및 Python 3.12 x64 실제 동작은 Windows에서 확인 필요. |
| 비밀 항목 CRC | NOT_VERIFIED | 키 항목은 열거나 복사하지 않았다. 외부 ZIP의 전체 SHA 일치와 해당 항목 CRC 검증은 다른 주장이다. |

## 결함 및 미해결 위험

재현된 BLOCKER·MAJOR 0건. **UNRESOLVED_RISK**: Windows에서 Job 생성·할당 실패와 `taskkill` 실패가 겹칠 때의 후손 정리는 실증하지 못했다. `launch_product.py`의 `_stop_owned_tree`는 `taskkill`의 비정상 반환을 검사하지 않으며, Job 할당 전후의 부분 실패는 Windows 정책과 실제 프로세스 동작으로 재시험해야 한다. Windows 콘솔이 Ctrl+C를 전달하는 방식은 POSIX SIGINT 시험으로 대체되지 않는다. 이 위험은 Mac에서 실제 결함으로 재현된 것은 아니다.

과거 Mac `EADDRINUSE`는 이번 실제 제품 20/20 재기동에서 발생하지 않았다. 별도 원시 바인더는 `SO_REUSEADDR` 없이 20/20에서 오류 48, 사용 시 성공했고 같은 시점 `TIME_WAIT`가 관찰됐다. 이는 소켓 조건이 오류에 기여할 수 있음을 보여주지만 과거 실패의 원인을 확정하지 않는다. 실제 제품 재기동을 원시 바인더 성공으로 대체하지 않았다.

Windows에 키 포함 ZIP을 이동하려면 사용자에게 승인된 비공개 경로를 사용하고 키 원문은 열지 않는다. Windows 실기기 인수는 `WINDOWS_RELEASE_GATE.md`의 CMD·Edge·종료 5회 이상과 10초 내 같은 포트 재기동을 충족해야 한다. 운영 원장·기존 ZIP·PDF·USB를 수정하지 않았다.
