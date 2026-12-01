# 제품 회귀

| 실행 | 결과 |
|---|---|
| 정식 배포 검증기 | 일반 66/66 · python -O 66/66. 실제 요청 0회. |
| 기존 MAIN 활성 회귀 | 248 통과 / 0 실패 / 0 오류 / 0 건너뜀. |
| 기존 Phase 7.3~7.4 질문 회귀를 B.2.3에 적용 | 128 통과 / 2 실패 / 0 오류 / 0 건너뜀. 맥락 없이 묻는 ‘두 도시 자료의 차이점은?’의 과거 기대는 OFFLINE과 MOCK_LIVE에서 각각 LIMITED였다. 현재 계약은 도시를 임의로 정하지 않아 UNSUPPORTED로 처리하며, B.2.1에서도 같은 두 기대가 실패했다. 원본 테스트는 수정하지 않았다. |
| 배포 제품 서비스 핵심 질문 | OFFLINE 7/7, MOCK_LIVE 7/7. Q03·Q06 병렬 분석, 기준일, 앞선 비교 reference와 지원되지 않는 연도·우열·거리 요청을 검증했다. |
| 독립 원본 CSV 검산 | Q08 재활용 3,753개·26지역, Q09 종량제 2,603개·26지역, Q10 한림읍 재활용 188개·70행. 구분별 원본 행 수·Source hash·필터·기준일과 Tool 3개 영수증을 대조했다. |
| 제주시 지역별 수거함 전송 | 재활용 최대 16,811B, 종량제 16,807B, 한림읍 11,275B. 실제 20,000B 초과 입력은 호출 전 차단했다. |
| 1,440×900 OFFLINE Chrome | 제품 시나리오 20개와 다운로드 100개. Q11 인구 전환, Q12 빈 입력 후 재실행, 제한 및 편집 취소 포함. |
| MOCK_LIVE Chrome | 통과. 정식 Chrome 1,280×800 MOCK_LIVE에서 19개, 편집·빈 입력 뒤 복구 및 다운로드를 검증했다. Q12 파일은 분리 재실행에서 확인했다. 기본 동작에 도달하기까지 재시도 기록 3건이 있다. |
| KPI와 전환 보강 | 두 모드 6개 결과 및 파일 30개. 제주시 두 카드 3,753·2,603과 한림읍 188을 표·CSV·Trace와 대조했다. 375px MOCK_LIVE와 1,440px OFFLINE에서 수량에서 인구로 전환하는 Chrome 흐름도 별도 통과했다. |
| 시간 초과 브라우저 모의 전송 | 실제 상품 UI에서 진행 → 시간 초과 안내 → 이전 결과 미표시 → OFFLINE 복구와 파일 5종을 확인했다. |
| Mac 청정 실행 | 분리한 새 Python 3.14 가상환경에서 고정 의존성 설치와 pip check 통과. 시작 전 payload 114개를 검증했다. 재시작 시 health 200과 포트 반환을 확인했다. |

Q11 인구 표 43행과 제주시 483,966명·서귀포시 178,151명을 원본 기준에 대조했다. Q12 반복은 질문에 따라 오프라인 재현 지문이 같을 수 있어, 직전과 다른 질문·자료·도구 결과를 섞지 않는지를 검증했다. 파일은 analysis.csv, maintenance.csv, plan.json, trace.json, summary.md이며 CSV UTF-8 BOM, 질문, 상태, 자료·지표·수치, Tool Call 및 Formula Injection 방어를 검사했다.

Chrome 자동화의 초기 375px 및 1,280px 일부 편집 제출에서 빈 입력 또는 Dialog 유지가 관측됐다. 첫 시도와 부분 결과를 별도 증거로 보존했다. 이 현상의 브라우저·Streamlit 원인은 이번 수정에서 확정하지 않았다.

실제 명령·개별 로그는 evidence/verify_normal.log, evidence/verify_optimized.log, evidence/active_main_baseline.log, evidence/active_b23_language.log, evidence/browser_OFFLINE.json, evidence/browser_MOCK_LIVE.json, evidence/browser_MOCK_LIVE_Q12.json, evidence/kpi_b23.json, evidence/browser_deadline_fixture.json, evidence/pre_live_core.json, evidence/pre_live_provider_oracle.json 및 evidence/restart.json을 참고한다.
