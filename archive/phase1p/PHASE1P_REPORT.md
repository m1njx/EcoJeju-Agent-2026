# EcoJeju-Agent Phase 1-P 완료 보고

작성 시각: 2026-11-12T10:08:55.562615+09:00

구현 상태는 **승인 전 프로토타입 완료**다. 자체 Pytest **59 PASS / 0 FAIL / 0 ERROR / 0 SKIP**, 별도 SQLite 계산 대조 **50/50 일치**다. 외부 독립 감사는 수행하지 않았으며 **PENDING_REVIEW**를 유지한다. **공식 데이터 승인 NO_GO**, 정식 Phase 1 GO 선언 없음이다.

## 1. 구현한 기능

Data Catalogue, 원문 지역 필터·페이지 조회, 속성별 등록 행 집계, 수량 기록 합계, 결측/자료형/단위/날짜/중복/좌표 품질 진단, 원본 정비 후보, 시점·스키마·행 단위·시설 정의·지역 범위 비교, 재현 가능한 결과 계약을 구현했다.

명시된 count 컬럼의 유효값만 합산하고, 결측·오류가 있는 그룹은 합계를 null로 반환한다. 원본을 삭제·수정하거나 결측을 0으로 대치하지 않는다. 비교는 허용/조건부/불가 사전 판정만 반환한다. 합산 시설 수·격차·증감·물리 시설 정비 판정은 제공하지 않는다.

## 2. 실제 입력과 출처

- 데이터 ID: `portal:15110514:20251224:1ae1ab16de12`
- 출처: https://www.data.go.kr/data/15110514/fileData.do (기존 Phase 0.7 취득·공식 연결 기록을 사용하며 이번에 외부 재조회하지 않음)
- 경로: `phase0/codex/phase07/quarantine/제주특별자치도 제주시_클린하우스_20251224.csv`
- 버전명: `20251224`
- SHA-256: `1ae1ab16de1274580791f6f67c99e614ee0b0291af858172da5617e75ba9693c`
- 실제 바이트: 154,374, CP949 strict, 1,294행 × 15컬럼
- 실제 `등록 일시`: 2025-12-24 전 1,294행. **현장 관측 기준일·현재 운영 보장으로 해석하지 않는다.**
- 출처·취득·파싱·필요 컬럼·분석의 기존 A/B/C/E/F는 PASS, 대회 적용 D는 UNKNOWN이다. 따라서 필수 데이터 승인 NO_GO 유지다.

실제 컬럼: 읍면동 명 / 도로명 주소 / 단지 명 / 위도 좌표 / 경도 좌표 / 종량제 수거함 수 / 재활용 수거함 수 / 유리병 수거함 수 / 스티로폼 수거함 수 / 폐기 건전지 수거함 수 / 폐기 형광등 수거함 수 / 음식물 수거함 수 / 음식물 계량 수거함 수 / CCTV 설치 수 / 등록 일시

`data/raw/`로 복사·승격하지 않았다. 공식 제출 데이터로 표시하거나 외부 업로드하지 않았다. `tests/fixtures/synthetic.csv`는 별도의 가상구역·가상시설이며 실제 데이터나 필수 데이터 수에 포함하지 않는다.

## 3. 생성·수정 파일

모든 이번 산출물은 `phase1p/`에 새로 작성했다. 기존 프로젝트 파일은 수정하지 않았다.

| 구분 | 파일 |
| --- | --- |
| 엔진 | ecojeju/engine.py, jeju.py, __main__.py, __init__.py |
| 테스트 | pytest.ini, tests/conftest.py, tests/test_engine.py, tests/fixtures/synthetic.csv |
| 자체 독립 계산·보고 생성 | verification/oracle.py, run_analysis.py, write_report.py, __init__.py |
| 문서·상태 | README.md, RESULT_CONTRACT.md, PHASE1P_REPORT.md, ANTIGRAVITY_REVIEW_REQUEST.md, status.json |
| 증거 | artifacts/pytest.xml, catalogue.json, region_aggregation.json, hanlim_query.json, count_sums.json, quality.json, comparability.json, oracle.json, oracle_comparison.json, playbook_usage.json, summary.json, preservation_before.json, preservation_after.json, FILE_INDEX.json |

정확한 크기와 SHA-256은 `artifacts/FILE_INDEX.json`을 따른다. 색인 자신은 자기참조를 피하기 위해 해시 목록에서 제외한다.

## 4. 분석 함수별 실행 결과

| 함수 | 실제 실행 결과 | 근거 파일 |
| --- | --- | --- |
| catalogue | 1,294행·15컬럼, 26개 지역 원문 라벨, 유형 컬럼 없음 | artifacts/catalogue.json |
| query | 한림읍 70행, 반환 원문과 원본 순번 전체 일치 | artifacts/hanlim_query.json |
| aggregate | 지역 합계 1,294행; 상위5개: 조천읍 117행, 이도2동 100행, 구좌읍 98행, 애월읍 82행, 한경면 80행 | artifacts/region_aggregation.json |
| aggregate 합계 | 9개 count 컬럼의 전체·26개 지역별 합계 모두 별도 SQL과 일치 | artifacts/count_sums.json |
| quality | 이름 빈칸4행, 완전중복 초과3행, 원문 이름·주소 기반 의심18그룹, 공백 차이 후보11그룹, 동일좌표39그룹 | artifacts/quality.json |
| compare | 실제 단일 파일 자기 비교 CONDITIONAL; 등록일·정의 미검증 제약. 다른 실제 자료와 결합 계산 없음 | artifacts/comparability.json |

아래는 **중복 행을 보존한 원본 수치 기록의 합**이며 실제 고유 장비 수·현재 운영 장비 수를 뜻하지 않는다. 분모는 전체 1,294개 원본 등록 행이다.

| 컬럼 | 기록값 합계 |
| --- | ---: |
| 종량제 수거함 수 | 2,603 |
| 재활용 수거함 수 | 3,753 |
| 유리병 수거함 수 | 1,385 |
| 스티로폼 수거함 수 | 1,017 |
| 폐기 건전지 수거함 수 | 909 |
| 폐기 형광등 수거함 수 | 915 |
| 음식물 수거함 수 | 2,430 |
| 음식물 계량 수거함 수 | 1,077 |
| CCTV 설치 수 | 2,208 |

## 5. 자동 테스트

환경: Python 3.14.5, pytest 9.1.1. 최종 실행: 59 PASS / 0 FAIL / 0 ERROR / 0 SKIP. 실행 증거는 `artifacts/pytest.xml`이다.

정상 입력, 헤더만 있는 빈 자료, 헤더 없는 입력, 중복 헤더·행 폭·인코딩 오류, 결측 컬럼, 잘못된 지역·필터 자료형·페이지 값, 완전중복/의심 중복 구분, 이상/결측/비유한 좌표, CCTV 0·미상·빈칸·열 부재·음수·소수·문자·비유한값, 날짜·단위 오류, 비교 불가와 조건부/허용, 지역 합계와 원본 행 분할, 전체 결과 참조·지문, 실제 데이터 회귀, manifest 변경·임의 경로 거절, CLI 정상/오류를 검증했다.

반복 실행 결과 지문 일치와 메모리 원문 불변성도 확인했다. 기능 테스트 실패는 발생하지 않았다. 첫 36건 통과 후 날짜·단위·변경 감지·원본 참조·비교 결과 계약을 보강해 최종 59건으로 회귀 검증했다.

## 6. 독립 계산 대조

`verification/oracle.py`는 엔진을 import하지 않고 CSV를 별도로 파싱한다. 메모리 SQLite의 고정 SELECT/집계·별도 비음수 정수·좌표 파서로 정답을 만든다. 실제 헤더·해시·행수, 지역별 수·지역 합계·전체 원본 순번, 한림읍 필터, 15컬럼 빈칸 행, 9개 수치 전체 및 지역별 합, 완전중복, 원문 키 중복·공백 차이 후보, CCTV 상태, 좌표 범위 후보, 등록일 집계와 Playbook 보조 대조를 합쳐 50개 항목이 일치했다.

`artifacts/oracle_comparison.json`의 실제/기대값을 확인할 수 있다. 이 결과는 **Codex 자체 테스트에서 계산 경로를 분리한 검산**이며 Antigravity 독립 감사 PASS가 아니다.

## 7. Playbook v4 활용

`~/local-user/Datasets/Competition_Playbook_v4`의 PLAYBOOK.md·README·패키지 구조와 관련 구현을 먼저 읽었다. `DataContract`, `profile_frame`, `validate_contract`, `finite_report`를 원래 경로에서 읽기 전용 import해 실제 실행했다. 기존 pandas 2.3.3·numpy 2.4.2를 사용했으며 신규 설치·전체 복사·공통 코드 수정은 없었다.

원문 빈 문자열을 보조 검산용 메모리 DataFrame에서만 None으로 변환했다. Playbook 계약 검사 `passed=false`는 이름 결측4행·완전중복3행을 검출한 결과다. 오류를 숨기지 않았으며 이 **데이터 품질 진단 결과**를 Pytest 실패나 데이터 게이트 GO로 혼동하지 않는다. 좌표 finite_report는 NaN=0, inf=0이다.

기존 Phase 0 검증 코드·SQL 검산과 설계 계약을 확인했고 기존 결과를 회귀 기준으로 참조했다. 기존 코드에는 재사용 라이브러리·지역/속성 API·공통 행 참조 계약·비교 실행기가 없어 그 범위만 새로 구현했다. 엔진 자체는 Playbook을 import하지 않는 표준 라이브러리 구현이다. Playbook 로컬 검산 활용은 공통 자산의 대회 제출 허용 확정이 아니다.

## 8. 발견한 데이터 품질 문제와 한계

- 단지 명 빈칸: 4행. 추정 이름을 채우지 않았다.
- 완전중복 초과: 3행. 원본 보존하며 자동 삭제하지 않았다.
- 지역·이름·주소가 같고 서로 다른 전체 행이 있는 의심 그룹: 18개. 완전중복만 있는 그룹과 구분한다. 실물 중복으로 확정하지 않는다.
- 원문 지역·이름·주소 동일 그룹은 완전중복 포함21개다. 앞뒤 공백만 제거할 때 다른 원문 키가 합쳐지는 정비 후보는11개다. Phase 0의32그룹은 strip() 적용 키 기준이며 이번18그룹과 정의가 다르다. 기존32그룹 기록은 보존하고 원문 키와 공백 차이를 분리했다. 원본 문자열은 수정하지 않았다.
- 수치상 동일 좌표 그룹: 39개. 여러 시설·설비·등록 행일 수 있다.
- 좌표 전 1,294행이 검토 범위를 통과했지만 공식 CRS·측량 정확도·현장 일치 여부는 미검증이다.
- CCTV 수치 0기록 247행, 양수기록 1,047행. 이 컬럼의 실제 빈칸·미상·자료형 오류는 0행이며 원문을 미설치·사각지대로 확장하지 않는다.
- 9개 count 컬럼의 유효 수치 기록은 모두 비음수 정수다. 유형 컬럼은 실제로 없으므로 유형별 비교는 UNSUPPORTED다.
- 지역 원문 라벨은 26개이나 공인 코드·행정경계 일치를 보증하지 않는다. 등록일이 단일 날짜라는 사실만으로 현장 동시 관측으로 판단하지 않는다.

## 9. 미완료·BLOCKED 및 보존

외부 독립 검증 미실행으로 PENDING_REVIEW, Antigravity 자동 CLI는 BLOCKED이며 호출0회다. 대회 필수 데이터 적용은 기존 공식 답변 대기 NO_GO다. 서귀포시 최신 검증 입력이 없어 두 실제 자료 비교·합산은 미실행이다. 지도·LLM·최종 UI·예측·부족 판정·경로 최적화·실시간 안내·임의 SQL/Python·런타임 Multi-Agent는 구현 범위 밖이다.

현재 보조 검산은 로컬 Playbook 경로와 설치된 pandas/numpy에 의존한다. 다른 OS·Python 버전·분리 설치 환경 검증, 성능·메모리 보장은 하지 않았다. 재사용 엔진은 표준 라이브러리지만 대회 배포 패키지는 아직 만들지 않았다.

Phase 0 일반 파일 175개와 Playbook 일반 파일 262개의 전후 경로·SHA-256이 모두 일치한다. 심볼릭 링크 대상 파일은 일반 파일 해시 목록에서 제외한다. 원본 CSV 바이트·이름·위치는 유지됐다. Git push·대회 제출·외부 업로드·유료 API 호출·인증 변경은 수행하지 않았다.

## 10. Antigravity 검증 요청서

`phase1p/ANTIGRAVITY_REVIEW_REQUEST.md`에 요청 ID, 검증 버전·파일 색인, 재현 명령, 테스트 명세, 자체 결과와 금지사항을 작성했다. 자동 전달·실행하지 않았다. 실제 응답 수신 후 지적 사항 수정과 회귀 검증을 수행한다.

## 11. 다음 Phase 진입 권고

우선 이 프로토타입에 대한 수동 독립 검증과 지적 사항 반영을 권고한다. 승인 대기 중의 추가 개발은 이 엔진의 재현성·계약 검증 범위에서만 별도 범위를 정해 진행한다. 정식 데이터 기반 서비스·제출 단계는 운영진 적용 근거와 기존 게이트 재평가를 기다린다. **정식 Phase 1 GO를 선언하지 않으며 대회 필수 데이터 승인은 계속 NO_GO다.**
