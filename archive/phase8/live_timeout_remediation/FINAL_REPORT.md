# Phase 8.4 최종 보고

**Q08 앱 측 시간 제한 확인 · Candidate B.2.3 패키징 완료**

B.2.2는 레거시 LIVE 수량 분석의 HTTP 소켓 대기와 작업 스레드 대기 양쪽에 3초를 적용했다. 로컬 응답을 3.20초 늦추면 B.2.2에서 중단됐고 B.2.3에서 실제 공개자료를 계산해 3,753개를 반환했다. 실제 Q08은 13번째로 예약됐으나 HTTP 응답 상태와 사용량이 기록되지 않았다. 원격 서버 도달 여부 및 원격 병목은 미확인이다.

| 항목 | 판정 |
|---|---|
| Q08_ROOT_CAUSE | CONFIRMED · 앱 내부 병목의 적용과 로컬 재현. 실제 전송 단계 UNKNOWN. |
| TIMEOUT_FIX | PASS · 레거시 승인 LIVE 소켓 최대 10초, 요청 대기 최대 12초, 전체 작업 루프 45초. |
| LOCAL_E2E | PASS_WITH_MINOR · 배포·도구·수치·시간 초과·권한·다운로드 검증 완료. Chrome 편집 재시도 관측과 과거 자연어 테스트 기대 차이 보존. |
| REAL_GPT_LIVE | NOT_RUN_PENDING_APPROVAL · 이번 실제 OpenAI 요청 0회. |
| INDEPENDENT_QA | PENDING_REVIEW · B.2.3 수동 독립 검토 파일 준비. |
| WINDOWS_RUNTIME | DEFERRED_BY_USER. |
| SUBMISSION_READINESS | NOT_READY. |

- B.2.3에서 늦은 응답은 결과와 원장에 반영되지 않는다. 만료·취소·중복 요청·타 세션 격리·비용 예약 검사가 모두 로컬 시험에서 통과했다. 원격 서버가 접수한 요청은 과금될 수 있다.
- 일반 및 python -O 배포 검증 각 66/66, 파일 검증 각 21/21, 스레드 검증 각 15/15, 대기 회귀 일반 15/15 및 -O 14/14. MAIN 활성 회귀 248 통과. 배포본 자연어 회귀 128 통과와 이전부터 존재한 2 실패.
- 실제 상품 페이지에서 OFFLINE 20개, MOCK_LIVE 연속 검사 19개, KPI 확인 6개, 지연 전송 UI 1개를 각각 기록했다. 지역별 3,753·2,603개, 한림읍 188개, 인구 전환과 5종 다운로드는 로컬에서 확인했다.
- 신규 ZIP 및 15쪽 PDF는 submission/ 아래 동결했다. PDF 전 페이지를 렌더링했다. Baseline A 및 B~B.2.2 목록의 3,285건 SHA-256은 변함없었다. 기존 검증기와 MAIN은 그대로 보존했다.

근거와 현재 제한은 Q08_ROOT_CAUSE_ANALYSIS.md, PRODUCT_REGRESSION.md, LIVE_SECURITY_REGRESSION.md 및 RELEASE_DECISION.md에 기록했다. 수동 독립 인계는 ANTIGRAVITY_REVIEW_REQUEST.md에 있다.
