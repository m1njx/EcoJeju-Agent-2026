# Phase8.1 실제 GPT LIVE E2E 및 제품 품질 점검

작성 2026-11-18T00:14:35.681546+09:00. 실제 대상은 동결 Candidate B 원본 ZIP이다. 기존 Baseline A/B·RC·DATA·QA·Windows 작업은 수정하지 않았다. 실제 유료6요청 외 추가 API 호출 없음. 기존 키는 승인된 서버 로더만 사용했고 키값을 직접 읽거나 복사하지 않았다. 증거 루트 `runs/P81-20261117T234126-76ce06cbc1/`.

## 최종 판정

|항목|판정|
|---|---|
|REAL_LIVE_E2E|FAIL: 핵심5 PASS/2 FAIL|
|TOOL_CALLING|PARTIAL: 실제2문항/6call 검증, 다중 자료 핵심은 과다거절|
|DATA_ACCURACY|PASS: 관측된 수치·원본 Oracle 일치|
|LIVE_COST_CONTROL|PASS|
|BROWSER_LIVE_UX|PARTIAL:Desktop실제LIVE,Mobile은OFFLINE검증|
|DOWNLOAD_LIVE|PASS:실제GPT2문항10파일;전체선택7문항35파일 별도|
|EVALUATION_KEY_RUNTIME|PARTIAL:현재인증성공/평가기간만료일NOT_VERIFIED|
|AI_TUTORIAL|NOT_RECOMMENDED(이번 반영)|
|SUBMISSION_READINESS|NOT_READY|
|Gemini 독립 재검증|PENDING_REVIEW|

## 실제 실행과 실패

새 HOME·venv에서 정식 검증기와 외부 SHA 대조 후 원본 제품 Chrome UI로 새 승인을 활성화했다. Q01 제주시1294/Q02 한림읍70은 실제 GPT catalogue→production→finish와 원본 계산을 통과했다. Q03의 '비교해서 설명'과 Q06의 과거 비교 참조는 모델 전에 과다 거절됐다. 과거 시점·환경관리 우열·가장 가까운 시설 요구는 안전하게 거절했다. 이를 GPT7문항 PASS로 포장하지 않는다.

추가 무과금 조사에서 수량 분석→다른 Source 질문 전환 오류를 발견해 총 기능Major3건을 기록했다. 새 대화로 복구된다. 핵심 실패 때문에 유료확장은 하지 않았다.20개 추가 질문은 OFFLINE으로 실행했고,20개 독립질의 PASS와 연속흐름 결함을 구분한다.375px 편집취소·원문유지/다운로드를 확인했다. 동결본 회귀 -O66 PASS, 별도 실험27+3 PASS지만 제품에 통합하지 않았으므로 원본 결함 해결로 선언하지 않는다.

## 사용량과 한도

실제 API6회 모두HTTP200, 입력5518/출력154/합5672토큰. 로컬예약USD0.0194352, 표준사용량추정USD0.0012884. Provider상향추정은0.0025768이며 확정청구액이 아니다. 실제 계정 청구내역은NOT_VERIFIED다. 사용자 승인15USD/100회/180분 이내에서 중단했으며 새 전용 원장만 HALTED로 종료했다. 기존 Batch/운영원장은 읽거나 수정하지 않았다.

## 보존과 후속 인수

Candidate B·Baseline A 기존1108파일 해시 일치. 원본 Manifest/검증기/QA/DATA/Windows 작업을 수정하지 않았고 새 제출ZIP/유료추가호출/원격배포/대회제출은 하지 않았다. 격리8691 서버만 종료·무과금재실행 후 정리했다. 기존 보안Major2건RESOLVED/전체PASS_WITH_RISK를 그대로 유지한다.

평가기간2026-11-23~27 키 유효성 및 실제Windows 실행은 여전히 미확인이다. 기능Major3건의 통합수정·제품UI/실제Live재검증·Gemini독립QA가 완료되기 전에는 최종 제출을 권고하지 않는다. 사용자 승인 예산 잔여를 이유로 테스트를 계속하거나 튜토리얼을 추가하지 않았다.
