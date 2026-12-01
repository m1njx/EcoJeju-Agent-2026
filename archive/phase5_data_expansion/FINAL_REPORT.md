# Phase 5 Data Preparation 최종 보고

**최종 판정: PARTIAL.** A·C의 공식 원본2종을 기존 승인 CSV와 정확히 같은 폴더에 추가했고, 독립 데이터 분석과 재현 가능한 정제를 완료했다. B는 인증 차단으로 미확보다. MAIN 통합은 수행하지 않았다.

| 자료 | 실제 확보 상태 | 원본 행/컬럼 | 정제 행 | 기준·제공판 |
| --- | --- | --- | --- | --- |
| A 서귀포시 클린하우스 | DOWNLOADED_VALIDATED | 388 / 4 | 388 | 2024-08-23 |
| B 제주시 재활용도움센터 | BLOCKED_AUTH | 미확보 / 문서상 9필드 | 미생성 | 스냅샷 없음 |
| C 주민등록 인구증감 | DOWNLOADED_VALIDATED | 전국 3,621 / 14 | 전국 3,621 + 제주 부분집합 43 | 2026-10-31 |

- 15056472: `~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase0/codex/phase07/quarantine/seogwipo_cleanhouse_15056472_20240823.csv`
  - 29,760 bytes / SHA-256 `31b42179370085d517eba0f7d69073f71293b46ddfe77e5214b09d919c59d17a` / cp949
  - 취득 UTC `2026-11-13T00:59:24.644336+00:00` / 제공기관 제주특별자치도 서귀포시 / 수정일 2025-07-29 16:38:02.000

- 3033254: `~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase0/codex/phase07/quarantine/jeju_admin_population_3033254_20261031.csv`
  - 328,837 bytes / SHA-256 `2131990dc79b09dc4281f6d64564f9b4825f1d55982728adaf30209e899bdd1f` / cp949
  - 취득 UTC `2026-11-13T00:59:24.958571+00:00` / 제공기관 행정안전부 / 수정일 2026-11-02 17:23:06.000

## 상태 분리

| 상태 축 | 결과 |
| --- | --- |
| 구현 | 격리 획득·정제·프로파일·인수인계 문서 COMPLETE |
| 자체 테스트 | 14개 PASS / 정제2회 동일 SHA-256 |
| 독립 검증 | PENDING_REVIEW; 파일 요청 준비, 실제 감사 미수행 |
| 기존 공식 데이터 게이트 | 기존15110514 고정 원본의 제한된 GO 유지 |
| 신규 데이터 게이트 | CANDIDATE_DATA; SUPPLEMENTARY_OFFICIAL_DATA 후보 |
| MAIN 통합 | 미실행·별도 승인 필요 |
| 전체 준비도 | PARTIAL; A/C READY_FOR_REVIEW, B BLOCKED_AUTH |

기존 제주시 원본 SHA-256 `1ae1ab16de1274580791f6f67c99e614ee0b0291af858172da5617e75ba9693c`는 추가 전후 일치했다. 원본 기존 파일·메타데이터를 수정/이동/삭제하지 않았다. 소유권 범위 밖 앱·Registry·QA·DESIGN·Playbook·정책·Live 원장을 수정하지 않았고 Git 작업·외부 업로드·제출·유료 API·OpenAI 호출도 없다.

## 주요 품질 결과

A388행/17지역/4컬럼은 결측·완전중복·후보키중복0이며 실제 좌표가 없다. C전국3621행 중 제주43행(제주시26/서귀포17)을 별도 추출했다. 제주시 당월인구합483,966명, 서귀포시178,151명이며 외국인 제외 주민등록인구다. 전국 시군구명 공란25셀·당월0행1개·큰 월증감3행은 삭제하지 않고 플래그를 남겼다. 남녀합·증감 산식 오류는 없다.

기존 제주시26지역과 A17지역 모두 C와 이름·시군구가 정확 일치하지만 과거 경계 이력은 미확인이다. 인구1000명당 비율은 산출하지 않았다. 시설 운영 여부·부족도·이용 편의성·최적 설치 위치는 판단하지 않는다. A/C의 시차는799일, 기존/C는311일이며 기존 등록일은 관측일이 아니다. 기존 좌표는 BLOCKED_CRS를 유지한다.

B는 제공된 별도 공공데이터 키의 존재를 확인해 공식 문서대로 호출했으나, 총2회 호출 중 재시도에서 HTTP403/등록되지 않은 서비스키(code30)를 확인했다. 유효 키와 해당 서비스 활용신청·등록 상태 확인이 필요하다. 비밀키나 인증 URL을 저장하지 않았고 .env.local을 열지 않았다. 실제 목록이 없으므로 페이지네이션·중복·운영시간·좌표 품질은 미실행이다.

## 실제 재현과 남은 일

오프라인: `python3 phase5_data_expansion/scripts/prepare.py`, `python3 -m unittest discover -s phase5_data_expansion/tests -v`. evidence/self_test_output.txt와 determinism.json에 최종 명령·결과·출력별 해시를 보존했다. 획득 코드는 scripts/acquire.py, 덮어쓰기 없는 배치는 scripts/promote.py이며 검증용으로 불필요하게 네트워크를 재호출하지 않는다.

최초 수치 테스트는 전국0인구 행이 없다는 가정으로 실패했고, 실제 원본의0행을 품질 플래그로 보존하고 산식 오류와 구분한 뒤14개 테스트를 재통과했다. 실제 독립 감사 결과는 아직 없다. 공급자 checksum과 전체 HTTP 헤더는 미확인이다. 최종 URL·HTTP200·Content-Type·리디렉션0은 재취득에서 확인했고 기존 취득 SHA와 일치했다. 공급자 검증값과 로컬 바이트 무결성을 구분했다.

후속 단계는 독립 QA, B 인증 해결 후 확보·검증, 과거 경계/CRS 확인, 신규 데이터 적격성·통합 승인이다. 검토자는 INDEPENDENT_QA_REQUEST.md 및 ANTIGRAVITY_REVIEW_REQUEST.md를 사용한다. MAIN은 REGISTRY_CANDIDATES.json과 MAIN_INTEGRATION_PROPOSAL.md를 검토하되 승인 전 실제 등록하지 않는다. 파일 목록과 해시는 FILE_INDEX.json에 있다.
