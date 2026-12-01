# 제품 로컬 회귀

동결 제품에서 사용하던 4종 공개 고정 자료와 지표·Source Registry를 바탕으로 판단했다. 이번 변경은 제품 제출·상태 반영과 LIVE 원장 진입을 다룬다. 분석 엔진, 데이터 파일과 승인 정책 문서는 매니페스트 대조에서 바이트가 일치했다.

| 확인값 | 기대 증거 |
| --- | --- |
| 제주시 및 한림읍 | 전체 1,294행, 한림읍 70행. 정식 검증기의 자료 품질 사례와 Chrome CSV 비교 |
| Q03 및 Q06 | 제주시 1,294행 및 서귀포시 388행, `SOURCE_PARALLEL`, Q06은 이전 Q03의 실제 실행 ID 참조 |
| Q04, Q05, Q07 | 시점·우열·위치 요구를 안전하게 제한하고 가공한 수치 행을 생성하지 않음 |
| Q08, Q09, Q10 | 재활용 전체 3,753개 및 26지역, 종량제 전체 2,603개 및 26지역, 한림읍 재활용 188개. 해당 수량 열과 2025-12-24 기준을 Trace로 대조 |
| Q11 | 인구 43행, 제주시 483,966명, 서귀포시 178,151명. 이전 수량 질문 결과와 혼입 없음 |
| Q12 | 같은 질문의 명시적 재제출, 오류·시간 초과 뒤 복구, 늦게 도착한 결과의 격리 |

정식 검증기를 일반 Python과 `python -O`에서 각각 실행해 66/66 통과했다. 실패·오류·건너뜀 0건이다. B.2.3의 모의 지연 시험 15개를 같은 분석 경로로 재실행했다. 10초 소켓, 12초 응답, 45초 레거시 질문 제한과 20KB 입력 상한을 유지했다. [일반 모드](evidence/release_verifier_normal.log) · [최적화 모드](evidence/release_verifier_optimized.log) · [모의 지연 시험](evidence/delay_regression_fixture.json)

다운로드는 분석 CSV와 정비 CSV의 UTF-8 BOM, 계획 JSON 파싱, Trace의 원문 질문·상태와 Provider, Markdown 원문 질문의 일치성을 확인했다. 수량은 Chrome KPI 및 CSV 합계를 자료 기준일과 함께 대조했다. 5종 파일의 바이트는 보고서에 첨부하지 않고 해시를 남겼다. [Chrome 상세 실행](CHROME_DOUBLE_CLICK_TEST.md)

OFFLINE과 기본 MOCK LIVE를 실제 Chrome에서 각각 Q01~Q12에 적용했다. 24/24 통과했으며 외부 요청은 0회였다. Q03→Q06은 두 모드 모두 실제 이전 실행 ID와 자료 두 종에 연결됐다. 자료 전환과 시간 초과 뒤 복구는 같은 결과 파일 생성 경로를 밟는 별도의 모의 LIVE 경계 시험에서도 확인했다. [OFFLINE·MOCK LIVE 문항별 증거](evidence/chrome_regression.json) · [모의 LIVE 경계 시험](evidence/chrome_faults.json)
