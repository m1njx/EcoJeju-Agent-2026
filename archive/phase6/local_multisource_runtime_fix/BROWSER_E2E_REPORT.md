# 실제 Chrome E2E

설치된 **Google Chrome 157.0.8103.51**을 Playwright `channel='chrome'` headless로 실행했다. 정적 HTML/Mock 숫자 화면이 아니라 실제 MAIN Streamlit·실제 데이터 도구를 사용했다. Safari 자체 재검증·모바일 실기기 터치는 수행하지 않았다.

## 수정 전후 사용자 포트

8599의 새 Chrome 컨텍스트에서 원문 질문 DATA_UNAVAILABLE 재현 → 코드 수정 후에도 이전 PID UI 유지 관측 → 해당 PID 재기동 → 동일 원문 COMPLETED/A_TOTAL/388. Source 패널은 서귀포 20240823, 출처 ID는 서귀포 Registry ID와 일치한다. 탐색 기본 제주시와 실제 서귀포 결과의 차이 안내도 보존됐다. 8599에서 실제 다운로드 5개를 추가 검사했다.

## 별도 포트 31개 실행

| # | 설정 | 화면 | 질문 | 실제 Agent 상태 | Metric | 검사 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | OFFLINE_OFF | [1440, 900] | 서귀포시 등록 클린하우스 건수 알려줘 | DATA_UNAVAILABLE | 기존 단일 계약 | PASS |
| 2 | OFFLINE_OFF | [1440, 900] | 제주시 재활용도움센터 전체 건수 | UNSUPPORTED | 기존 단일 계약 | PASS |
| 3 | OFFLINE_OFF | [1440, 900] | 제주 읍면동별 주민등록인구 | UNSUPPORTED | 기존 단일 계약 | PASS |
| 4 | OFFLINE_OFF | [1440, 900] | 제주시 전체 클린하우스 등록 현황 | UNSUPPORTED | 기존 단일 계약 | PASS |
| 5 | OFFLINE_OFF | [1440, 900] | 한림읍 자료 품질 | COMPLETED | 기존 단일 계약 | PASS |
| 6 | OFFLINE_OFF | [1440, 900] | 제주시와 서귀포시 비교해줘 | LIMITED | 기존 단일 계약 | PASS |
| 7 | OFFLINE_OFF | [1440, 900] | 제주시 지역별 클린하우스 등록 현황 | COMPLETED | 기존 단일 계약 | PASS |
| 8 | OFFLINE_CANONICAL | [1440, 900] | 서귀포시 등록 클린하우스 건수 알려줘 | COMPLETED | A_TOTAL | PASS |
| 9 | OFFLINE_CANONICAL | [1440, 900] | 제주시 재활용도움센터 전체 건수 | COMPLETED | B_TOTAL | PASS |
| 10 | OFFLINE_CANONICAL | [1440, 900] | 제주 읍면동별 주민등록인구 | COMPLETED | C_POPULATION | PASS |
| 11 | OFFLINE_CANONICAL | [1440, 900] | 제주시 전체 클린하우스 등록 현황 | COMPLETED | 기존 단일 계약 | PASS |
| 12 | OFFLINE_CANONICAL | [1440, 900] | 한림읍 자료 품질 | COMPLETED | 기존 단일 계약 | PASS |
| 13 | OFFLINE_CANONICAL | [1440, 900] | 제주시와 서귀포시 비교해줘 | LIMITED | SOURCE_PARALLEL | PASS |
| 14 | OFFLINE_ALIAS | [1440, 900] | 서귀포시 등록 클린하우스 건수 알려줘 | COMPLETED | A_TOTAL | PASS |
| 15 | OFFLINE_ALIAS | [1440, 900] | 제주시 재활용도움센터 전체 건수 | COMPLETED | B_TOTAL | PASS |
| 16 | OFFLINE_ALIAS | [1440, 900] | 제주 읍면동별 주민등록인구 | COMPLETED | C_POPULATION | PASS |
| 17 | OFFLINE_ALIAS | [1440, 900] | 제주시 전체 클린하우스 등록 현황 | COMPLETED | 기존 단일 계약 | PASS |
| 18 | OFFLINE_ALIAS | [1440, 900] | 한림읍 자료 품질 | COMPLETED | 기존 단일 계약 | PASS |
| 19 | OFFLINE_ALIAS | [1440, 900] | 제주시와 서귀포시 비교해줘 | LIMITED | SOURCE_PARALLEL | PASS |
| 20 | OFFLINE_ALIAS | [375, 812] | 서귀포시 등록 클린하우스 건수 알려줘 | COMPLETED | A_TOTAL | PASS |
| 21 | OFFLINE_ALIAS | [375, 812] | 제주시 재활용도움센터 전체 건수 | COMPLETED | B_TOTAL | PASS |
| 22 | OFFLINE_ALIAS | [375, 812] | 제주 읍면동별 주민등록인구 | COMPLETED | C_POPULATION | PASS |
| 23 | OFFLINE_ALIAS | [375, 812] | 제주시 전체 클린하우스 등록 현황 | COMPLETED | 기존 단일 계약 | PASS |
| 24 | OFFLINE_ALIAS | [375, 812] | 한림읍 자료 품질 | COMPLETED | 기존 단일 계약 | PASS |
| 25 | OFFLINE_ALIAS | [375, 812] | 제주시와 서귀포시 비교해줘 | LIMITED | SOURCE_PARALLEL | PASS |
| 26 | MOCK_ALIAS | [1440, 900] | 서귀포시 등록 클린하우스 건수 알려줘 | COMPLETED | A_TOTAL | PASS |
| 27 | MOCK_ALIAS | [1440, 900] | 제주시 재활용도움센터 전체 건수 | COMPLETED | B_TOTAL | PASS |
| 28 | MOCK_ALIAS | [1440, 900] | 제주 읍면동별 주민등록인구 | COMPLETED | C_POPULATION | PASS |
| 29 | MOCK_ALIAS | [1440, 900] | 제주시 전체 클린하우스 등록 현황 | COMPLETED | 기존 단일 계약 | PASS |
| 30 | MOCK_ALIAS | [1440, 900] | 한림읍 자료 품질 | COMPLETED | 기존 단일 계약 | PASS |
| 31 | MOCK_ALIAS | [1440, 900] | 제주시와 서귀포시 비교해줘 | LIMITED | SOURCE_PARALLEL | PASS |

각 시나리오에서 analysis.csv, maintenance.csv, plan.json, trace.json, summary.md를 브라우저 다운로드 이벤트로 저장해 155개 파일을 검증했다. 8599의 추가 5개를 포함해 160개다. 상태·Source·Metric·원문·Finish Result 연결·CSV BOM·대표 계산값·일반적인 수식 시작문자 방어를 검사했다. 이는 모든 임의 입력에 대한 보안 증명은 아니다.

31개 모두 DOM 측정 수평 오버플로 0, Streamlit 화면 예외 0, page error 0, 깨진 이미지 0이었다. 데스크톱은 1440×900, 모바일은 375×812다. 이번 범위에서 1280/768/390px 전체 매트릭스와 Safari·실기기는 미실행이다. 375px 6연속 질문에서 편집 Dialog 제출·닫힘, 원문 교체와 이전 결과 혼입 방지도 검증했다. 복구한 8599 자체도 두 해상도에서 COMPLETED와 실제 차트를 확인했다.

## 경고와 테스트 절차 한계

Chrome context별 경고 누계 최댓값은 OFF 1011, 표준 ON 774, 별칭 ON desktop 696/mobile 711, Mock ON 672다. 각 질문 기록은 같은 context의 누적값이므로 이를 질문별로 합산하지 않는다. 별도 8599 최초 화면 표본에서는 `theme.sidebar`의 빈 `widgetBackgroundColor`, `widgetBorderColor`, `skeletonBackgroundColor` 경고 각 17회가 확인됐다. 경고를 숨기거나 색상 시스템을 이번에 광범위하게 변경하지 않았다. `evidence/console_warning_sample.json`을 참고한다.

첫 자체 브라우저 시도는 OFF의 `전체` 문구도 지원한다고 잘못 가정해 중단됐다. 로그를 `browser_attempt1.log`에 보존했다. MAIN/기존 QA 테스트를 변경하지 않고 신규 드라이버에서 기존 거절을 확인하며, 별도 실제 지원 질문으로 1294/26 검증을 추가한 후 31개를 완료했다. 이를 앱의 신규 성공으로 위장하지 않는다.

스크린샷은 `screenshots/`에 수정 전 8599, 수정 후 8599, 별칭 ON Desktop/Mobile 초기·분석·품질·제한·인구 화면을 보존했다. Streamlit 내부 스크롤 특성 때문에 `full_page` 한 장에 전체 콘텐츠가 모두 담기지는 않는다. 추가 `repaired_8599_*_result_top.png`는 실제 메인 스크롤을 맨 위로 이동한 화면이다. 일부 핵심 Desktop/Mobile 결과는 직접 이미지로 열어 확인했다.
