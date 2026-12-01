# B 확보 보고

수집·정제·자체 검증 판정: PASS. 독립 검증: PENDING_REVIEW. 신규 데이터 승인: CANDIDATE_DATA. 기존15110514 고정 CSV의 제한된 GO와 MAIN 미통합 상태를 유지한다.

공식 상세 → 공식 내장 Swagger의 getRecycleCenterList → 지정 키로 HTTPS 호출 → JSON 형태/결과코드/건수/중복페이지/해시 확인 → 전용 staging 격리 → os.link 원자적 신규추가 순서로 수행했다. API 요청2회, 전송 재시도0회, 결과 HTTP200/API00 각각2회다. totalCount116이 두 페이지에서 일정했고100+16=116으로 일치한다. 수신 건수와 총 건수가 같고 마지막 페이지가 요청크기100보다 작아 종료했다. 빈 추가 페이지를 요청하지 않았다. canonical item 목록의 페이지 해시가 달라 반복페이지가 아님을 확인했고 dataCd도 전체116개에서 고유했다.

| 원본 파일 | 형식 | 레코드 | 크기(bytes) | SHA-256 |
| --- | --- | --- | --- | --- |
| jejusi_recycling_center_15109194_20261113T012257Z_page0001.json | json | 100 | 23904 | b5055d970bceb6dc4e3a199ae980e0674a3522da5d9e1e647405fddfb1d7fc12 |
| jejusi_recycling_center_15109194_20261113T012257Z_page0002.json | json | 16 | 3655 | f8363c636d723c6711eaa354a31d8c7360946072922de9af31d42bc81d05578c |

절대 저장 경로:

- `~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase0/codex/phase07/quarantine/jejusi_recycling_center_15109194_20261113T012257Z_page0001.json`
- `~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase0/codex/phase07/quarantine/jejusi_recycling_center_15109194_20261113T012257Z_page0002.json`

취득 구간 UTC: `2026-11-13T01:22:57.428029+00:00`~`2026-11-13T01:22:58.677442+00:00`. final endpoint는 공식 HTTPS 경로이며 인증 URL은 보존하지 않았다. 리디렉션 추적을 사용하지 않아 키가 다른 호스트로 전달되지 않도록 했다. 응답 MIME은 application/json;charset=UTF-8이고 strict UTF-8로 파싱했다. 공급자 서명/checksum은 확인되지 않아 로컬 SHA-256 검증과 구분한다.

원본 응답에는 키/민감 요청 메타데이터가 없음을 검사한 후 바이트 그대로 페이지별 JSON으로 저장했다. 원본의 컬럼명·값·공백·인코딩은 변경하지 않았다. 원본 병합 JSON을 공식 원본으로 표시하지 않았다. 이름 충돌 시 다른 내용이면 중단하며 기존 파일은 덮어쓰지 않는다. 현재 staging/는 비어 있다.

A/C는 이번에 재다운로드하지 않았다. 기존 제주시 CSV와 A/C 원본·기존 가공본·상위 보고서24개는 preservation_before.json 기준 최종 해시가 일치한다. 이전 상위 RAW_FILE_MANIFEST.json과 FINAL_REPORT.md의 BLOCKED_AUTH/PARTIAL은 과거 시점 기록으로 보존했다. 현재 B의 복구 근거는 이 디렉터리의 RAW_MANIFEST.json과 FINAL_REPORT.md다.

제공기관: 제주특별자치도 제주시. 공식 이용조건: 이용허락범위 제한 없음, 무료. 원문 근거는 evidence/official_catalog.json과 공식 상세 HTML이다. 이 조건을 임의 CC 라이선스로 바꾸지 않았다. 외부 업로드·재배포·대회 제출은 수행하지 않았다. 허브 연계·신규 대회 적격성·MAIN 통합 승인은 별도다.

실제 실행: python3 phase5_data_expansion/recycling_api_recovery/scripts/collect.py. 실행환경의 네트워크 승인을 준수했으며 시스템 curl의 TLS 인증서 검증을 유지했다. A/C를 취급하는 기존 acquire.py는 실행하지 않았다.
