# Phase 5 데이터 확보 보고

구현: 격리 데이터 준비 구현 완료 / 최종 판정: PARTIAL / 자체 테스트: 14개 PASS / 독립 검증: PENDING_REVIEW / 신규 공식 데이터 승인: CANDIDATE_DATA. 기존 15110514의 제한된 GO는 변경 없음.

| 자료 | 실제 확보 상태 | 원본 행/컬럼 | 정제 행 | 기준·제공판 |
| --- | --- | --- | --- | --- |
| A 서귀포시 클린하우스 | DOWNLOADED_VALIDATED | 388 / 4 | 388 | 2024-08-23 |
| B 제주시 재활용도움센터 | BLOCKED_AUTH | 미확보 / 문서상 9필드 | 미생성 | 스냅샷 없음 |
| C 주민등록 인구증감 | DOWNLOADED_VALIDATED | 전국 3,621 / 14 | 전국 3,621 + 제주 부분집합 43 | 2026-10-31 |

## 공유 원본 경로 결정과 보존

AGENTS.md를 첫 명령으로 읽었다. 승인 manifest `data_governance/dacon_reply_20261112/DATA_PROVENANCE_MANIFEST_APPROVED.json#/core_candidate/download/local_path`와 실제 CSV 해시를 대조했다. 실제 사용 경로는 다음과 같다. NFD 파일명을 보존했고 다른 원본 폴더를 만들지 않았다.

`~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase0/codex/phase07/quarantine/제주특별자치도 제주시_클린하우스_20251224.csv`

SHARED_RAW_DIR: `~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase0/codex/phase07/quarantine`

기존 CSV: 154,374 bytes, 1,294행·15컬럼·26지역·한림읍70행·단지명 공란4행/한림읍1행. 기존 SHA-256 `1ae1ab16de1274580791f6f67c99e614ee0b0291af858172da5617e75ba9693c`는 추가 전후 일치한다. 기존 .DS_Store도 바이트 해시가 일치한다. 이 경로의 신규 원본 추가는 이번 사용자 지시의 명시적 예외이며 과거 Phase0 파일의 수정 권한을 의미하지 않는다.

## 확보 원본

- 15056472: `~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase0/codex/phase07/quarantine/seogwipo_cleanhouse_15056472_20240823.csv`
  - 29,760 bytes / SHA-256 `31b42179370085d517eba0f7d69073f71293b46ddfe77e5214b09d919c59d17a` / cp949
  - 취득 UTC `2026-11-13T00:59:24.644336+00:00` / 제공기관 제주특별자치도 서귀포시 / 수정일 2025-07-29 16:38:02.000

- 3033254: `~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase0/codex/phase07/quarantine/jeju_admin_population_3033254_20261031.csv`
  - 328,837 bytes / SHA-256 `2131990dc79b09dc4281f6d64564f9b4825f1d55982728adaf30209e899bdd1f` / cp949
  - 취득 UTC `2026-11-13T00:59:24.958571+00:00` / 제공기관 행정안전부 / 수정일 2026-11-02 17:23:06.000

C 파일명은 제주 분석 목적을 표시하지만 바이트는 전국 원본 전체다. 지역 추출본이나 인코딩 변환본으로 대체하지 않았다. B 원본 파일은 없으며 오류 응답은 evidence/에만 있다.

## 정상 획득 절차

공식 상세 HTML → 공식 공개 JS의 fn_fileDataDown → selectFileDataDownload.do의 식별자·첨부 ID → check-limit.json의 needCaptcha=false 확인 → fileDownload.do → 격리 staging/ → strict CP949 파싱·헤더·행폭·해시 확인 → os.link의 덮어쓰기 없는 원자적 추가. 기존 파일과 충돌하면 해시가 같을 때만 재사용하며 다른 내용이면 중단한다. 격리 임시 원본은 추가·검산 후 제거했다. 현재 staging/에는 원본이 없다.

페이지·메타데이터·JS·CAPTCHA 여부는 evidence/에 보존했다. 공급자 서명/checksum은 관찰되지 않았으며 로컬 SHA 검증과 구분한다. payload URL은 manifest에 공개 파라미터만 기록했다. 최초 취득 후 A·C를 각1회 재취득해 SHA가 기존 취득값과 같은지 확인하고 최종 URL·HTTP상태·Content-Type·리디렉션 수를 보완했다. 두 파일 모두 HTTP200, 리디렉션0이며 manifest의 http_observation에 실제 관측을 기록했다. 서버 Content-Type은 application/octet-stream; charset=UTF-8이지만 실제 바이트는 strict CP949로 읽혔으므로 서버 charset 표기를 원본 인코딩으로 오인하지 않았다. 전체 HTTP 헤더는 별도 보존하지 않았다.

## B 인증 차단

환경의 DATA_GO_KR_API_KEY 존재만 확인했고 .env.local을 열지 않았다. 공식 Swagger의 HTTPS /getRecycleCenterList에 serviceKey, pageNo=1, numOfRows=100을 사용했다. 첫 HTTP 실패 후 원인을 확인하기 위한 1회 재시도, 총2회 호출했다. 첫 요청은 HTTP 실패였고 재시도에서 HTTP403과 SERVICE_KEY_IS_NOT_REGISTERED_ERROR / returnReasonCode30을 확인했다. 증거: evidence/15109194_http_error.json 및 .txt. 유효 공공데이터 키와 해당 API 활용신청·승인/등록 상태 확인이 필요하다. 키 형식 문제인지 활용승인 문제인지 응답만으로 세분 확정하지 않는다. 자동 추가 재시도는 하지 않았다. 유료 API·OpenAI 호출은 없다. 페이지네이션·전체건수 검증은 미실행이며 0개 시설이라고 해석하지 않는다.

공식 파일 대체 자료 검색 결과 확인 가능한 자료가 없었다. 비공식 수치나 원제공기관의 별도 인증 경로로 우회하지 않았다. A·C는 차단과 무관하게 완료했다.

## 실제 실행과 제한

`python3 phase5_data_expansion/scripts/acquire.py`를 실행해 A·C 격리 확보와 B 첫 실패를 기록했다. B 원인 확인은 acquire_api()를 한 번 호출해 수행했다. `python3 phase5_data_expansion/scripts/promote.py`를 실행해 신규2개만 배치했다. 최초 sandbox DNS 실패 후 실행 환경의 네트워크 승인을 받았고, Python 기본 CA 구성 오류 후 인증서 검증을 유지하는 시스템 curl을 사용했다. TLS 검증 해제는 하지 않았다. zero-touch 목표와 별개로 실행 환경의 필수 네트워크 승인은 생략하지 않았다.
