# Phase 5-B 최종 보고

**판정: PASS — 공식 API 전체 수집·정제·자체 검사 범위.** B의 기존 BLOCKED_AUTH는 정상 인증과 데이터 수신으로 복구됐다. 독립 검증은 PENDING_REVIEW이며 신규 데이터는 CANDIDATE_DATA다. MAIN에는 연결하지 않았다.

| 상태 축 | 결과 |
| --- | --- |
| 구현 | B 격리 수집·정제·프로파일·인수인계 COMPLETE |
| 실제 수집 | 116/116건, JSON 2페이지(100+16) |
| API 호출 | 자체 한도 100회 중 2회, 재시도 0회, HTTP 200/API 00 |
| 자체 검사 | 20개 PASS, 정제 2회 SHA 동일, 키 노출 0건 |
| 독립 검증 | PENDING_REVIEW; 실제 감사 미수행 |
| 신규 데이터 게이트 | CANDIDATE_DATA / SUPPLEMENTARY_OFFICIAL_DATA 후보 |
| 기존 공식 GO | 기존 제주시 고정 CSV 1종의 제한된 GO 유지 |
| MAIN 통합 | 미실행; 실제 Registry 미등록, 별도 승인 필요 |

| 원본 파일 | 형식 | 레코드 | 크기(bytes) | SHA-256 |
| --- | --- | --- | --- | --- |
| jejusi_recycling_center_15109194_20261113T012257Z_page0001.json | json | 100 | 23904 | b5055d970bceb6dc4e3a199ae980e0674a3522da5d9e1e647405fddfb1d7fc12 |
| jejusi_recycling_center_15109194_20261113T012257Z_page0002.json | json | 16 | 3655 | f8363c636d723c6711eaa354a31d8c7360946072922de9af31d42bc81d05578c |

원본의 절대 경로:

- `~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase0/codex/phase07/quarantine/jejusi_recycling_center_15109194_20261113T012257Z_page0001.json`
- `~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase0/codex/phase07/quarantine/jejusi_recycling_center_15109194_20261113T012257Z_page0002.json`

신규 가공본은 `phase5_data_expansion/processed/recycling_center_15109194_normalized.csv`와 `.json`이다. 원문 9개 필드를 유지하고 출처 파일·SHA·페이지·레코드 순번·지역 후보·품질 플래그를 추가했다. 116행을 모두 보존했고 완전 동일 레코드, dataCd, 원문 주소, 좌표쌍의 중복은 각각 0건이다. 구조적 결측은 없지만 etcCn의 정보없음 116건은 의미상 정보 부재로 표시했다. 센터명과 독립 데이터기준일 필드는 없다.

## 남은 품질 제한

- 연 동 8건은 각 주소의 (연동) 표기와 인구자료에 근거한 별칭 후보다. 원문 27표기를 26개 지역 후보에 연결했으며 미매칭은 0건이다. 별칭 최종 승인과 경계 이력 확인은 남아 있다.
- dataCd 782와 802의 좌표는 제주 선별 사각형 밖이다. 원문을 보존하고 검토 플래그를 남겼다. 공식 CRS가 미확인이라 지도·좌표 변환은 BLOCKED_CRS다.
- dataCd 838은 설치일이 등록일보다 늦다. 예약 등록 등 의미를 확인하지 못해 검토 플래그를 유지했다. 운영시간 8종은 파싱했지만 실제 현재 개방 여부와 요일·휴일 정보는 알 수 없다.
- 기존 클린하우스와 주소 문자열이 일치하는 후보 1건이 있다. 서로 다른 시설 유형을 합산하거나 고유시설 합계를 만들지 않았다. 인구당 비율·부족도·접근성·최적 위치도 산출하지 않았다.

PASS는 공식 전체 응답 확보와 재현 가능한 자체 검사의 완료를 뜻한다. 공간 정확도, 현장 운영, 대회 적격성, 독립 감사는 별도 검증 대상이다.

## 보존과 재현

기존 제주시 CSV, A/C 원본·기존 가공본, 상위 보고서 등 24개 파일의 해시는 전후 일치했다. A/C 재다운로드와 기존 파일 쓰기는 수행하지 않았다. MAIN·QA·디자인·실제 Registry·Live 원장·Playbook·정책·키 파일을 수정하지 않았고 Git 작업, 외부 업로드, 제출, OpenAI 호출도 없다.

실제 실행은 collect.py(라이브 요청 2회), prepare_b.py(오프라인 정제), `python3 -m unittest discover -s phase5_data_expansion/recycling_api_recovery/tests -v`(20개 통과)다. 명령과 결과는 evidence/에 있다. 재현에는 prepare_b.py와 오프라인 테스트만 사용한다. 완료된 수집기는 재실행하면 현재 스냅샷 해시 확인 후 API 호출을 생략한다.

인수 문서는 REGISTRY_CANDIDATE.json, INDEPENDENT_QA_HANDOFF.md, ANTIGRAVITY_REVIEW_REQUEST.md다. 현재 B는 READY_FOR_REVIEW이며 독립 QA, 별칭·좌표 검토, 신규 데이터 적격성 검토와 MAIN 통합 승인을 후속 단계로 남긴다. 상위 기존 보고서는 과거 기록으로 보존하고 이번 복구 산출물로 현재 상태를 연결했다.
