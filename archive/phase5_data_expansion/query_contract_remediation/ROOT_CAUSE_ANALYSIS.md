# M5-QA-001 근본 원인과 수정 범위

## 수정 전 실제 재현

독립 QA 원본87개를 코드 수정 전에 그대로 재실행해83 PASS / 4 FAIL을 재현했다. 원본 `tests/test_independent.py::test_requested_dimension_must_not_be_dropped`의4개 파라미터다. 입력·기대값·원본 테스트는 변경하지 않았다. before/candidate.py와 evidence/qa-before.xml, four_before.json, four_before/ 각 실행·다운로드를 보존했다.

| 사례 | 원문 질문 | 수정 전 | 수정 후 | 재실행 |
| --- | --- | --- | --- | --- |
| 1 | 서귀포시 클린하우스 운영시간 | A_TOTAL / COMPLETED | UNSUPPORTED / 결과 없음 | PASS |
| 2 | 서귀포시 지역별 클린하우스 운영시간 | A_BY_REGION / COMPLETED | UNSUPPORTED / 결과 없음 | PASS |
| 3 | 재활용도움센터 지역별 운영시간 현황 | B_HOURS / COMPLETED | UNSUPPORTED / 결과 없음 | PASS |
| 4 | 제주 읍면동별 주민등록인구 운영시간 현황 | C_POPULATION / COMPLETED | UNSUPPORTED / 결과 없음 | PASS |

## 공통 근본 원인

하나의 Major가4개 입력에서 나타났다. 종전 interpret는 Whitelist 전체 어휘를 공통으로 소거한 뒤 Source/분기 우선순위로 지표를 선택했다. A의 운영시간은 등록 건수 또는 지역별 건수로, B의 지역별 운영시간은 전체 시간 빈도로, C의 인구+시간은 인구만으로 축소됐다. 지표·차원·연산·조건이 별도 요청 계약에 남지 않았다.

도구 결과와 Source/해시/receipt는 진짜였다. 따라서 숫자 자체388 또는116 등이 맞아도 원래 질문의 답은 아니었다. `plan == interpret(question)` 재검사는 같은 누락을 반복하고, Runtime/Validator/Smoke의 일치가 잘못된 완료를 함께 승인했다. Source 무결성을 약화하거나 데이터를 수정해서 생긴 문제가 아니다.

## 변경

격리 후보의 candidate.py만 수정하고 query_contract.py를 추가했다. Query Intent를 계획과 별도로 기록하고, 각 지표의 시설 종류/Source/Schema/연산/차원/지역/필터/시간 범위 능력을 전부 대조한다. 미지원 조합은 Source가 유효해도 선택할 수 없다. 실행된 Tool 인자·출처·단위·정의·실제 필터/분모/원본 행도 다시 검증한다. 결정론적 answer와 다운로드까지 같은 계약을 소비한다.

운영시간을 단어 블랙리스트로 추가한 패치가 아니다. B_HOURS는 정상 작동하고 명시적 제외 또는 Source Schema의 컬럼 부재 조건을 가진 유효한 건수 질의도 계산한다. 복합 요구의 일부만 지원되면 지원 필드와 미지원 요구를 분리 설명하고 전체 UNSUPPORTED로 종료한다. 부분 수치를 자동 계산하지 않는다.

기존 운영 MAIN/Agent/Registry, RC1, 공식 CSV와 신규 원본, DATA 정제본, DESIGN, QA·Antigravity 원문, Playbook, 운영 승인 원장은 수정하지 않았다. 공식 운영 GO는 기존 제주시20251224 CSV 1종만 유지한다. 신규3종은 CANDIDATE_DATA다. 이번 수정의 독립 QA는 PENDING_REVIEW, 운영 통합은 PRODUCTION_INTEGRATION_PENDING / MAIN_INTEGRATION_READY=false다. 실제 OpenAI·공공데이터 API 호출, Git push, 원격 배포, 대회 제출은 모두0회다.
