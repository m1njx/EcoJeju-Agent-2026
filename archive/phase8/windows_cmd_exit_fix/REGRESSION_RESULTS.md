# Mac 회귀 및 정적 조사

기존 ZIP과 바이트 동일한 작업 사본에서 공식 검증기 일반 66/66, `python -O` 66/66 PASS (`evidence/verify_normal/verification.json`, `verify_optimized/verification.json`). 실제 `run_wait`의 지연 자식·반복 SIGINT 20/20, 자식 및 LISTEN 잔존 0, 최대 2.297초 (`evidence/green_repeat.json`). 실제 Mac Streamlit 런처 11/11, 동일 포트 재기동 10/10, 후손 PID·LISTEN 잔존 0, 최대 0.580초 (`evidence/actual_repeat.json`). 실제 런처 SIGTERM은 종료 143·재사용 옵션 바인딩 성공 (`actual_launcher_sigterm.json`); venv는 시스템 Python 링크를 사용한 시험이다.

두 정식 CMD의 공통 호출, 조건부 pause, 공통 런처의 `exit /b`를 실제 ZIP에서 정적 조사했다 (`cmd_inspection.json`). Windows의 Ctrl+C 전파, pause 도달 여부, 종료 코드 보존 및 대화형/비대화형 프로세스 생명주기는 Mac에서 실행하지 못해 NOT_VERIFIED다. 실제 유료 API 0회.

OFFLINE·MOCK_LIVE 수량·자료 전환·Q03→Q06·허위 999·다운로드 5종은 `evidence/local_routing_and_completion_regression.json`에서 전체 PASS다. 기존 ZIP의 독립 QA 결과와 별도로 이번 실행 결과다.

## 후속 핫픽스 자체시험

정식 검증 일반 및 `-O` 각각 66/66, Mac 중복 SIGINT 20/20(최대 2.29초), 실제 Streamlit 11회 정상 종료·동일 포트 재기동 10회(최대 0.609초), SIGTERM 143, OFFLINE/MOCK_LIVE 및 다운로드 계약 통과. 실제 Streamlit 검증은 격리 환경에서 시스템 Python 링크를 사용했으며 Windows 설치 시험이 아니다. 배치 0/130/기타 반환과 자동화 비대기는 Mac 정적 검증만 수행했다. 최초 런처 회귀는 변경 배치의 Manifest 갱신 전 무결성 실패로 중단됐고 갱신 후 재실행이 통과했다 (`hotfix_evidence/actual_repeat.log`, `actual_repeat_retry.log`).

시험 스크립트 경로 치환 오류로 이전 자체시험 상세 증거 5개가 덮어써졌다. 독립 QA 증거와 과거 보고서는 변경하지 않았으며 복구 불가능한 기존 상세 기록과 새 결과의 구분은 `EVIDENCE_OVERWRITE_DISCLOSURE.md`에 명시했다.
