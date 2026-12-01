# 중복 제출 원인 분석

Phase 8.9의 원본 Chrome 기록에서 단일 제출은 18/18 결과를 표시했다. 빠른 더블클릭 다섯 번은 각각 제출 프레임 2개를 보냈다. 기본 폼에서 서로 다른 두 시험의 분석 시작 표시가 각각 2번 발생했고 기본 폼의 다른 한 시험은 14초 안에 결과가 게시되지 않았다. [Phase 8.9 보고서](../final_non_diagnostic_chrome_live/CHROME_UI_STABILITY.md) · [기본 폼의 관측 기록](../final_non_diagnostic_chrome_live/evidence/duplicate/chrome_stability.json)

동결 작업 사본은 `st.form_submit_button`의 순간적인 `submitted` 값과 `run_requested` 플래그로 실행을 시작했다. 폼에서 두 번 도착한 신호를 같은 제출로 연결하는 ID가 없었다. 분석은 Streamlit 스크립트에서 실행됐고 Streamlit 1.54의 기본 rerun은 기존 스크립트를 중단할 수 있다. 이벤트·실행 등록·화면 게시 사이에 독립된 작업 소유권이 없었던 것이 중복 시작을 허용한 경계다.

기존 LIVE 원장의 `BEGIN IMMEDIATE`와 `RUNNING` 상태는 실행 중인 승인에 다음 질문을 등록하지 못하게 한다. 완료 후 원장이 `ACTIVE`로 돌아오면 `begin()`은 같은 UI 제출의 재전송을 식별할 수 없다. 요청 지문은 이미 생긴 시도 안에서만 중복 예약을 막는다. 이전 Chrome 기록에는 LIVE 전송·예약 계측이 없으므로 유료 중복 및 이중 청구는 `NOT_VERIFIED`다. 별도 기준선 모의 실행에서는 더블클릭 시도 3건 중 실제 모의 원장 등록이 2건 관측됐다. 그 기록에서 단일 동작이 모의 원장에 두 번 등록된 사례는 관측되지 않았다. [기준선 모의 이벤트](evidence/baseline_server_duplicate.json)

| 판정 대상 | 결과 |
| --- | --- |
| 같은 제출을 구분하지 못한 설계와 복수 분석 시작 | `CONFIRMED` |
| 기존 미게시 1건의 예외 클래스와 정확한 중단 위치 | `UNKNOWN` |
| Q09의 과거 실제 LIVE 완료 실패와의 인과관계 | `UNKNOWN` |
| 기존 유료 중복 청구 | `NOT_VERIFIED` |

격리 사본 개발 중에는 작업 완료 반영 뒤 다시 전체 rerun을 추가했을 때 원장 완료 후 화면 게시가 누락되는 중간 회귀도 관측됐다. 작업 상태를 화면 구성 전에 한 번 반영하도록 바꿨다. 이 관측은 동결 기준선의 과거 미게시 원인을 확정하는 근거로 사용하지 않는다.
