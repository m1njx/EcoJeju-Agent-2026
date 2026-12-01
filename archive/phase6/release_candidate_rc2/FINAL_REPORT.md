# Phase 6-RC2 최종 보고

**MAIN 자체 판정은 PASS_WITH_MINOR다. 새 RC2 독립 검증은 PENDING_REVIEW다.** RC1과 기존 MAIN 원본을 보존하고 별도의 제출 후보를 제작했다. 실제 대회 제출, Git push, 원격 배포는 수행하지 않았다.

## 생성한 제출 후보

| 파일 | 실제 결과 |
| --- | --- |
| submission/EcoJeju_Agent_RC2.zip | 100개 파일 / 1,062,596 bytes / SHA-256 `403aae771a832df7f2b7f47f3f5137c4e4b03fdf1bbb897f777b9980052e8933` |
| submission/EcoJeju_Agent_RC2_proposal.pdf | 15페이지 / 363,430 bytes / SHA-256 `c62cd0dffcfda1b4b563a53050bfa0bd623c0e0650b1e94acbdd9c65afec5865` |

ZIP에는 기존 제주시 분석과 제한적 4종 데이터 탐색, 정확한 Whitelist 7개 지표, Offline RuleProvider, Catalogue, Source Registry, Query Intent·Completion Contract, Citrus UI, 로컬 폰트·SVG, 5종 내보내기를 포함했다. Feature Flag 기본값은 false다. `run_offline.py app --multi-source`로 키나 소스 수정 없이 MODE B를 시험할 수 있다.

프로젝트 전체를 복사하지 않았다. 필요한 코드·자산·출처 증거만 선별했다. 원본 복사·이식 84개 레코드의 원본/결과 SHA를 기록했고, 그중 변경 없는 복사는 62개다. 독립 실행을 위해 복사본 코드 4개와 JSON 추적 경로·연결 해시를 이식했다. 원본 코드, 계산식, Source/Metric ID, 원본 행 순서·품질 플래그는 보존했다. 실제 원본 3 CSV와 공개 API 2페이지 body는 바이트가 같다.

## 실제 실행 검증

| 구분 | 결과 |
| --- | --- |
| 깨끗한 설치 | 새 Python 3.14.5 venv, system-site-packages=False, 공식 PyPI wheel 설치 성공 |
| 최종 ZIP 추출본 | 고유 54 PASS / 0 FAIL / 0 ERROR. 동일한 54개를 python -O에서도 통과 |
| 전체 원본 회귀 | 고유 1,818개 중 1,814 PASS / 기존 4 FAIL / 0 ERROR / 0 SKIP. QA 출력 자기참조 이력은 별도 기록 |
| 수치 검산 | 표준 csv/Counter 기반 원본 oracle과 7개 지표 전체 값 일치 |
| 핵심 브라우저 | Flag OFF/ON, 5개 해상도, 95개 화면·85개 분석·425개 실제 다운로드 검증 통과 |
| UI 렌더링 | 핵심 표본에서 콘솔 오류·수평 오버플로·깨진 SVG 0. SUIT/SUITE 로딩 확인 |
| PDF | 15/15페이지 PNG 렌더링. 한글·표·이미지·잘림 직접 검사 완료 |
| 비밀정보 | ZIP 100멤버의 파일명·내용·메타데이터 검사에서 비밀 패턴 검출 0 |
| 자산 보존 | 내용 48,975개 파일·메타데이터 2,396개 항목 변경/삭제 0. RC1 및 운영 승인 원장 SHA 동일 |

전체 1,294행·26지역, 한림읍 70행·단지명 빈칸 1행, 서귀포시 388행, 도움센터 116건·지역 확인 108/대기 8, 제주 인구 43행을 확인했다. 좌표·날짜·동등 시설 비교·인구당 비율·부족도 제한을 유지한다.

일반 실행/최적화 실행의 반복, 다운로드 수, 기존 Mock 실행을 고유 테스트 수에 중복 가산하지 않았다. 최초 설치에는 PyPI 연결이 필요하다. 설치 후에는 키 없이 오프라인 실행한다. 원래 프로젝트·Playbook·개발 site-packages 읽기를 차단하는 3개 probe를 별도로 통과했다. 다른 OS 설치까지 검증했다고 주장하지 않는다.

초기 새 검증 하네스의 50 PASS/4 FAIL과 중단된 브라우저 기록도 남겼다. 하네스의 원문 보존 필드와 조건부 패널 선택을 실제 계약에 맞춰 정리했으며, 원본 제품 코드·기존 테스트 기대값은 변경하지 않았다. 자세한 실패 분류와 실제 명령은 REGRESSION_REPORT.md와 evidence에 있다.

## 잔여 이슈

375px 연속 질문의 고정 6세션 중 4세션은 통과했고 2세션은 ‘질문 수정’ 텍스트 locator 중복으로 중단됐다. 이 표본에서는 30개 예정 질문 중 26개만 실행했다. 별도 가시성 진단 3회도 2 PASS/1 중단이었다. 후속 hit-test 2회에서는 화면 안에서 포인터를 받는 제어 1개와 화면 밖 제어 1개를 구분해 다음 분석을 완료했다. 이는 앞의 실패를 PASS로 바꾸거나 과거 timeout을 해결한 증거가 아니다. RC2-UI-OBS-001을 Minor·OPEN으로 인계한다.

네이티브 Toolbar 터치 영역, popover·Esc 포커스, 일부 아이콘 설명, 탐색 Source와 실제 결과 Source 안내의 기존 경미한 제한도 보존한다. 새 Critical/Major는 이번 범위에서 재현되지 않았으나 전체 접근성 인증이나 모든 모바일 환경의 안정성을 보증하지 않는다. 사용자 승인 참조 이미지가 없어 직접 픽셀 비교는 NOT_VERIFIED다.

## 승인 및 다음 단계

기존 Live-08은 제주시 단일 데이터 5문항의 과거 실제 성공이다. 신규 다중 데이터 Live는 PENDING이다. 이번 실제 OpenAI/공공데이터 API 호출, 키 조회, 운영 승인 원장 쓰기, Git push, 배포, 제출은 모두 0회다.

제주시 원본 1종의 공식 데이터 GO와 신규 3종의 제한적 추가 활용을 구분했다. 신규 자료를 필수 데이터 GO로 자동 승격하지 않는다. 출처·이용조건·OFL·설치 의존성의 라이선스 근거는 별도 문서에 있다.

새 RC2 독립 Codex QA는 PENDING_REVIEW, Antigravity 교차 검증은 PENDING이다. PRODUCTION_INTEGRATION_PENDING과 MAIN_INTEGRATION_READY=false를 유지한다. 다음 단계는 실제 ZIP/PDF를 대상으로 한 독립 재검증이며, 이 자체 판정은 최종 제출 승인이 아니다. 전체 파일 목록과 SHA는 FILE_INDEX.json, 핵심 기준선은 RC2_MANIFEST.json에 기록한다.

최신 원본 추가 집합 644개는 후보100·질의93·MAIN 통합/UI·Citrus·독립 QA·DATA를 포함한다. 초기 기준 그룹 1174개와 합쳐 위 전체 회귀 수로 기록했고 중복 노드는 없다. 실제 실행 목록은 REGRESSION_REPORT.md에 있다.
