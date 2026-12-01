# 데이터 출처·권리·계보

## 1. 기존 필수 데이터 근거

제주시 클린하우스 허브 등록명/ID: 제주특별자치도 제주시_클린하우스 /1335, https://jejudatahub.net/data/view/data/1335 . 원출처: https://www.data.go.kr/data/15110514/fileData.do . 제공기관: 제주특별자치도 제주시. 버전20251224, CP949 CSV,1294등록행·15컬럼·26지역이다. 등록일시를 현장 관측일·현재 운영일로 단정하지 않는다.

사용자 전달 Dacon 공식 답변은 허브 LINK의 포털 원본과 같은 제공기관의 최신 포털 자료 활용, 공개 CSV의 선택적 ZIP 동봉을 인정했다. 출처·조건·활용을 명시한다. 게시판 URL·문의 ID는 미제공이므로 만들지 않았다. 원문과 전달 한계는 data_governance/dacon_reply_20261112/의 최소 증거에 있다. 공식 GO는 이 고정 CSV1종이다.

사용 컬럼: 읍면동 명, 단지 명, 도로명 주소, 실제 수량 컬럼, 좌표/등록일시의 품질 확인 등 원문15컬럼. 등록행·허용 수량 합계·지역 필터·결측/중복·좌표 품질·원문 행 추적에 사용한다. 원본은 data/raw로 승격하지 않고 기존 provenance 경로에 읽기 전용으로 동봉했다.

## 2. 신규 세 자료

이용 조건은 동봉한 공식 JSON-LD의 ‘이용허락범위 제한 없음’이다. 출처·조건·활용을 고지해 원문과 정제 추적본을 동봉한다. 외부 API 요청·인증키·HTTP 헤더를 동봉하지 않는다. 아래 자료까지 제주데이터허브 필수 인정이라고 주장하지 않는다.

### 제주특별자치도 서귀포시_클린하우스현황

- 제공기관: 제주특별자치도 서귀포시
- 원출처: https://www.data.go.kr/data/15056472/fileData.do
- Source ID: `portal:15056472:20240823:31b421793700`
- 이용허락: 이용허락범위 제한 없음 (https://www.data.go.kr/ugs/selectPortalPolicyView.do)
- 시점/관측 단위: 2024기준/17행정지역
- 허브 관련성: 추가 활용 자료. 기존1335의 필수 인정 범위를 자동 승계하지 않음.
- 원본: `phase0/codex/phase07/quarantine/seogwipo_cleanhouse_15056472_20240823.csv` / SHA-256 `31b42179370085d517eba0f7d69073f71293b46ddfe77e5214b09d919c59d17a` / 29760 bytes
- 정제본: `phase5_data_expansion/quality_remediation/processed/v2/A_seogwipo.json`
- 기존 정제 SHA-256: `6b0acf9d8e4dc80894de6aca45f056d38e8c43644c589c619d08899d6a9419be`
- 패키지 정제 SHA-256: `4b8c98c162eafc5bb9ea8a23289158dff14e9ce7d932861b429bfe592121562e` (원문·순번·품질 플래그 불변, 절대경로를 상대경로로 이식)

사용 컬럼은 읍면동·시설 원문·주소·데이터기준일자이며388등록행/17지역을 계산한다. 좌표 부재/설치일 의미 미확정을 보존하고2024기준일을 다른 자료의 등록일과 같은 관측일로 취급하지 않는다.

### 제주특별자치도 제주시_재활용도움센터 조회 서비스

- 제공기관: 제주특별자치도 제주시
- 원출처: https://www.data.go.kr/data/15109194/openapi.do
- Source ID: `portal:15109194:20261113T012257Z:b5055d970bce-f8363c636d72`
- 이용허락: 이용허락범위 제한 없음 (https://www.data.go.kr/ugs/selectPortalPolicyView.do)
- 시점/관측 단위: API취득/등록/설치 분리;현재명칭108/미확정8
- 허브 관련성: 추가 활용 자료. 기존1335의 필수 인정 범위를 자동 승계하지 않음.
- 원본: `phase0/codex/phase07/quarantine/jejusi_recycling_center_15109194_20261113T012257Z_page0001.json` / SHA-256 `b5055d970bceb6dc4e3a199ae980e0674a3522da5d9e1e647405fddfb1d7fc12` / 23904 bytes
- 원본: `phase0/codex/phase07/quarantine/jejusi_recycling_center_15109194_20261113T012257Z_page0002.json` / SHA-256 `f8363c636d723c6711eaa354a31d8c7360946072922de9af31d42bc81d05578c` / 3655 bytes
- 정제본: `phase5_data_expansion/quality_remediation/processed/v2/B_recycling.json`
- 기존 정제 SHA-256: `5e369497727cc63bc6c3d13c429fe0e5454d81800462e3ed9bd4361cf97a73c3`
- 패키지 정제 SHA-256: `b8c72b10d4a66877af397048bac5c0b2b814de33d9ccf332a6bb48420c55f302` (원문·순번·품질 플래그 불변, 절대경로를 상대경로로 이식)

고정 공개 API 응답2페이지100+16행, 취득2026-11-13T01:22:57Z,고유 dataCd116이다. dataCd/emdNm/operTimeInfo/주소/좌표/설치일·등록일 원문을 사용한다. 현재 지역명 일치108과 REVIEW_REQUIRED8을 분리하고 좌표검토2·날짜관계검토1을 전달한다. 전체 CRS·날짜 의미 미확정이며 실제 운영시간 안내가 아니다.

### 행정안전부_지역별(행정동) 성별 주민등록 인구증감

- 제공기관: 행정안전부
- 원출처: https://www.data.go.kr/data/3033254/fileData.do
- Source ID: `portal:3033254:20261031:2131990dc79b`
- 이용허락: 이용허락범위 제한 없음 (https://www.data.go.kr/ugs/selectPortalPolicyView.do)
- 시점/관측 단위: 2026-10-31행정기관별재고인구43;과거경계UNVERIFIED
- 허브 관련성: 추가 활용 자료. 기존1335의 필수 인정 범위를 자동 승계하지 않음.
- 원본: `phase0/codex/phase07/quarantine/jeju_admin_population_3033254_20261031.csv` / SHA-256 `2131990dc79b09dc4281f6d64564f9b4825f1d55982728adaf30209e899bdd1f` / 328837 bytes
- 정제본: `phase5_data_expansion/quality_remediation/processed/v2/C_jeju.json`
- 기존 정제 SHA-256: `f399a274e066189ec8dee7fc7bba7c9c7d5d92112a4e351729b1597061df543f`
- 패키지 정제 SHA-256: `ed28ec5f50bebb767604a4675a7cd72fd6fc37c96dc81d8ad3951908ebf06143` (원문·순번·품질 플래그 불변, 절대경로를 상대경로로 이식)

제공기관 행정안전부의2026-10-31 월말 주민등록인구 원본이다. 전국3621행 중 제주43행만 활용한다. 시도명/시군구명/읍면동명/행정기관코드/기준연월/전체·남·여 당월인구수만 현황 표시·시별 합계에 사용한다. 대한민국 국민/외국인 제외이며 생활·관광인구 수요로 해석하지 않는다. C_national은 검증 참조로만 있고 전국 분석 도구는 없다.

## 3. 해시 및 제출 범위

제주시 원본 SHA-256 `1ae1ab16de1274580791f6f67c99e614ee0b0291af858172da5617e75ba9693c` (154374 bytes). 모든 raw 파일은 원본 바이트와 같다. 가공 경로가 달라진 파생 파일은 source_sha256/packaged SHA를 packaging_manifest.json에 함께 기록한다. Source ID는 고정 원본 ID/버전/해시이며 이식으로 새 관측 버전을 만들지 않는다.

공개 원본을 ZIP에 넣을 수 있다는 주최 답변과 파일 이용조건은 별도 근거다. 신규3종은 후보 지표로 검증됐지만 대회 필수 데이터 인정·운영 활성화·Live 성공의 자동 승인이 아니다. 최종 제출자의 권리 진술/대회 형식 확인은 남는다.
