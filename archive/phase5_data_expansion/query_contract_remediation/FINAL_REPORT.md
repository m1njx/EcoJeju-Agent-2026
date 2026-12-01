# Phase 5-M.1 최종 보고

**MAIN 자체 수정 판정: PASS.** M5-QA-001 요청 지표·차원·연산 누락의 공통 원인을 수정했다. 독립 QA의 원래 실패4개를 수정 전에 재현한 뒤 같은 입력/기대값으로 모두 통과했다. 기존 외부 FAIL 원문은 보존하며 새 코드의 독립 QA는 PENDING_REVIEW다.

## 실제 수정

격리 후보 candidate.py와 새 query_contract.py만 변경했다. 원문 Query Intent를 보존하고 요청 Metric→시설/Source→실제 Schema→허용 연산/차원/지역/필터→실행 Tool→검증 Result→answer를 연결했다. Source가 유효하거나 계산값이 맞는 것만으로 완료하지 않는다. Runtime·Validator·Smoke·export가 동일한 의미 계약을 사용한다.

서귀포시 운영시간은 무수치 UNSUPPORTED다. 서귀포388 등록/지역17 분포, B116/108+8/원문시간 빈도, C43 인구는 정상 보존했다. 지역별 시간·인구+시간은 조합을 거절하고 지원 필드와 미지원 요구를 설명한다. 시간 제외/Schema 부재 조건의 정상 count는 계산해 단어 블랙리스트 패치와 구분했다. 기존 제주시1294/26·한림70/이름빈칸1과 실제 지역/분모/원본행도 검증했다.

## 실제 검증 결과

| 집합 | 결과 |
| --- | --- |
| QA 원본 수정 전 | 83 PASS / 4 FAIL |
| 같은 QA 원본 수정 후 | 87 PASS / 0 FAIL |
| 기존 후보 | 100 PASS |
| 신규 계약 | 93 PASS |
| DATA / 기존 DATA QA | 68 PASS / script79 PASS |
| 기존 전체 MAIN | 1170 PASS / 기존4 FAIL / 0 SKIP |
| RC1 새 추출본 | 22 PASS, Rule/Mock 각각5문항 |
| 기존15시나리오·75파일·7지표 검산 | 모두 통과 |
| python -O | 기존6경로/후보7/QA17/신규10 명시 검사 통과 |

고유 시험 집합·반복 실행·script 조건·산출물 수를 중복 합산하지 않았다. 실제 명령/exit code/XML/실패4개는 REGRESSION_TEST_REPORT.md와 evidence/에 있다. 기존4 FAIL은 과거 면적 오답 기대, 승인 원장7→8, 승인08 미등록→소비, 다른 실행 nonce bytes 동일성 기대다. QA 자기참조는 별도 출력 배치 문제로 보존하고 보호 대상을 줄여 PASS를 만들지 않았다.

## 자산·보안·제한

보호 내용 37107파일 및 메타데이터 500항목 변경0. RC1 ZIP/PDF/Manifest는 이전 QA SHA와 동일하고 운영 승인DB는 시작/종료 SHA도 같다. 기존 Main·DATA·QA·DESIGN·Playbook·원본/정제·과거 Live 기록은 수정하지 않았다. 실제 API 호출·키 내용 조회·운영 원장 쓰기·push·배포·제출0회다.

해석은 제한된 문법이며 불명확한 질문을 안전 거절한다. 신규 개별 지역/날짜/임의 행 필터는 추가하지 않았다. bytes 다운로드만 제공하며 실제 UI/HTTP MIME/신규 Source Live 검증을 수행하지 않았다. Receipt는 현재 Runtime의 실행 증거로, 저장 Trace의 프로세스 간 전자서명은 아니다. B좌표/날짜/별칭8/인구경계 제한을 유지한다.

## 다음 단계

M5-QA-001은 MAIN의 RESOLVED_PENDING_REVIEW 제안 상태다. CODEX_QA_HANDOFF.md와 ANTIGRAVITY_REVIEW_REQUEST.md로 실제 독립 재감사를 요청한다. 새로운 독립 검증이 끝나기 전 MAIN_INTEGRATION_READY=false와 PRODUCTION_INTEGRATION_PENDING을 유지한다. 공식 GO는 기존 제주시1종만이며 신규3종의 운영 승인이나 RC1 갱신·제출 완료를 선언하지 않는다.

## 파일

요청된12개 한국어 보고서와 FILE_INDEX.json, 수동 Antigravity 요청서, 신규93개 테스트, -O/CLI/RC1/회귀 재현 도구, 수정 전 코드·네 질문의 전후 Trace/CSV·전체 실행 증거를 본 폴더에 작성했다. 현재 수정 코드2개와 모든 공유 산출물의 SHA는 FILE_INDEX.json에서 확인한다. 과거 후보 문서/증거는 변경하지 않았다.
