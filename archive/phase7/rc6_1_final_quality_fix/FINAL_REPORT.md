# Phase 7.4 최종 자연어·사용자 경험 안정화

자체 판정: **PASS_WITH_LIMITATIONS**. 구현과 자체 검증은 이 문서의 실제 기록 범위이며, Gemini 독립 검증은 **PENDING_REVIEW**다. 제출은 **NOT_READY**, 새 ZIP은 만들지 않았다.

## 실제 수정

- 연도만 있는 표현, 날짜·상대 기간·변화 요구를 Query Intent의 시점 슬롯으로 보존한다. 고정 자료는 요청 기간의 운영 현황을 증명하지 못하므로 계산 및 부가 수치 대체를 차단한다. 기준일 설명만 묻는 질문은 시점 필터와 구별한다.
- ‘두 도시’ 등 지시 표현은 **직전 발급·검증된 SOURCE_PARALLEL 분석**으로만 해석한다. 맥락이 없으면 도시와 시설을 확인한다. 원본 질문·맥락 실행 ID·Source 및 계산 근거는 Trace에 보존한다.
- 질문 편집 취소를 제출 폼 밖 일반 버튼으로 분리했다. 1440/390/375px 실제 클릭 후 닫힘·원문 유지·동일 Result ID·재열기·다음 질문을 확인했다.
- 실제 출처가 없으면 빈 제목을 렌더링하지 않는다. 참고 분석 출처도 원래 질문과 구분한다.
- Q1 plan.json에서 중복 참고 Trace를 제거하고 trace.json 내부 위치와 canonical SHA-256으로 연결한다. 전체 진단 증거는 trace.json에 보존한다.

## 실제 검증

| 스위트 | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|
| unit | 80 | 0 | 0 | 0 |
| optimized | 80 | 0 | 0 | 0 |
| phase73 | 48 | 2 | 0 | 0 |
| baseline99 | 92 | 7 | 0 | 0 |
| regression | 248 | 0 | 0 | 0 |

현재 활성 회귀 248개는 원본 그대로 실행했다. Phase 7.3 2 FAIL과 RC6.1 7 FAIL은 모두 **맥락 없는 ‘두 도시’를 자동으로 제주시·서귀포시에 대응시키는 과거 기대값**이다. 이번 사용자의 명시적 안전 요구와 충돌한다. 원본 테스트와 기대값을 수정·삭제·skip·xfail 처리하지 않았다. 이 9건을 통과로 합산하지 않는다. 새 테스트에서 맥락 유무와 지표/지역/기간 변조를 각각 검증했으며 독립 QA에 계약 변경 승인을 요청한다.

Chrome 5개 해상도·OFFLINE/Mock 주검증 상태: **PASS**, 기록 95개. 최종 월 단독·단축 연도·상대 기간 가드 보강 후 별도 최종 지문에서 5개 해상도/10기록으로 월 단독 거절과 Q2 병렬 결과를 재검증했다. 최종 버전의 Q1/Q2/연도 화면15기록과 Provider 선택LIVE·실제결과OFFLINE/미승인 차단을 추가 확인했다. 주검사와 최종 보강 지문은 matrix_source_revision.json/final_source_revision.json으로 구별한다. 다운로드 112세트/560파일 검사. 편집 전용 실제 브라우저 검사 3개 해상도는 별도 기록이다. 최초 드라이버의 비동기 화면 전환 대기 실패도 보존했다. 결과와 전환 조건을 기다리도록 드라이버를 보완했으며 앱 동작을 강제로 통과시키지 않았다.

원본 Oracle: **PASS**. 제주시1294/26, 한림70/빈칸1, 서귀포388/17, 도움센터116=108+8, 인구43, 종량제2603·재활용3753을 재계산했다. 병렬 화면의 ‘원문 지역’은 원문 명칭 수이며 정제 지역 지표와 구별한다.

## 개별 게이트

- A. YEAR_AND_TIME_SAFETY: PASS
- B. NATURAL_LANGUAGE_COVERAGE: PASS_WITH_LIMITATIONS
- C. CITY_COMPARISON: PASS
- D. EDITOR_CANCEL: PASS
- E. SOURCE_DISPLAY: PASS
- F. DOWNLOAD_INTEGRITY: PASS
- G. ACTIVE_REGRESSION: PASS
- H. USER_EXPERIENCE_READINESS: READY_FOR_USER_TESTING_WITH_LIMITATIONS
- I. NEXT_PACKAGE_READINESS: PENDING_REVIEW_NO_ZIP

## 범위·제한

새 지원 지표/데이터는 없다. A–J 원문 중 수치/병렬 분석은 맥락 없는 경우 1/10→1/10, 유효한 직전 병렬 맥락이 있는 경우 1/10→5/10이다. 우열 A는 UNSUPPORTED를 유지하면서 별도 참고 수치를 추가한다. E/H는 근거 없는 판단/비율 차단을 유지하고, F의 미구현 서귀포 품질 지표와 G의 모호한 ‘시설’은 임의 계산으로 대체하지 않는다. 모든 한국어 문장을 지원한다는 의미가 아니다.

기존 RC1~RC6.1·DATA·QA·Playbook·기존 원장은 보호 대조 **PASS**. .env.local 내용·키 조회0, 실제 유료/공공데이터 API0, 과금0, 새 ZIP0, push·배포·제출0. 기존 8599/8600/8610/8616/8636은 종료·재시작하지 않았다. 현재 MAIN 소스 검증 미리보기는 **http://127.0.0.1:8646**이며 OFFLINE/Mock 가드가 적용된다.

보안 독립 QA PENDING, Windows 실환경 NOT_VERIFIED, 신규 제품 Live 미실행 상태를 유지한다. 기존 7문항 Live는 역사적 증거다. 모바일 실기기·한글 IME·접근성 전수 인증은 미수행이다. Streamlit 테마/iframe/Popper 경고는 숨기지 않고 별도 분류한다. 미지원 안내의 ‘가능한 분석’ 문장이 요약과 펼친 안내에 반복되는 작은 가독성 제한도 남아 있다. 이 자체 결과는 최종 제출 승인이나 Gemini PASS가 아니다.

변경 10개 파일과 원문 diff: evidence/changes.json·changes.diff. 실행 명령·원시 XML·질문별 다운로드·실제 화면·보존 지문을 함께 인계한다.
