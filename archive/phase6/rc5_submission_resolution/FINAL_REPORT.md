# RC5 제출 차단 사유 재검증 최종 보고

**공식 근거 조사는 완료했다. 불필요한 보조자료별 사전승인 요구는 해제하되, 전체 제출 준비는 NOT_READY로 유지한다.** 기존 RC5·Gemini 감사 판정 원문은 변경하지 않았고 이번 결과의 독립 검토는 PENDING_REVIEW다.

## 최종 재판정

| 항목 | 판정 | 의미 |
|---|---|---|
| BLK-01 보조3종 사전승인 | RESOLVED | 공식 공개자료 조항·4종의 제한 없는 이용조건 확인. 신규3종의 필수 허브 인정이나 운영 GO 자동 확대 아님 |
| BLK-02 보안 독립 검증 | INTERNAL_QUALITY_GATE | SECURITY_QA_PENDING 그대로 |
| BLK-03 Playbook | RESOLVED (RC5 비동봉·무의존 범위) | 외부 원본의 역사적 무결성·권리 미확정은 그대로 |
| BLK-04 Live | INTERNAL_QUALITY_GATE | 과거 Live08 실제 검증은 존재. RC5·다중자료 Live/심사용 실행 경로는 미검증 |
| BLK-05 Windows 센터 실행 | REQUIRES_EVIDENCE | 새 공식 모듈 허용 등록 조건까지 반영. macOS 검증으로 대체 불가 |
| BLK-06 과거 답변 원문 | REQUIRES_EVIDENCE | 사용자 전달 회신과 직접 원문 인증을 구분. 현재 관련 새 문의에는 답변 없음 |

공식 조항 위치와 항목별 남은 증거는 [BLK 재판정](BLK_01_06_REASSESSMENT.md), [공식 규정](OFFICIAL_CONTEST_RULES.md), [데이터 이용조건](DATA_LICENSE_EVIDENCE.md)에 있다. 출처·이용조건·버전·활용의 공개 의무를 유지한다. 별도 자료별 사전승인 의무를 공식 규정인 것처럼 추가하지 않는다.

## 이번에 실제 확인한 사실

- [공식 대회 안내](https://daker.ai/public/hackathons/jeju-ai-bigdata-agent-challenge)의 개정 표시와 필수/보조자료 구분을 직접 열람했다.
- [15110514](https://www.data.go.kr/data/15110514/fileData.do), [15056472](https://www.data.go.kr/data/15056472/fileData.do), [15109194](https://www.data.go.kr/data/15109194/openapi.do), [3033254](https://www.data.go.kr/data/3033254/fileData.do)의 현재 이용허락 표시를 확인했다. 원본·정제본 포함의 판단은 공개 조건의 해석과 실제 파일 계보에 근거하며 포괄적인 제3자 권리 보증이 아니다.
- 공개 게시판에서 새 센터 정책 답변을 확인했다. 서명 없는 확장 모듈은 제한되며 운영자 허용 등록이 가능하다. [심사 실행 계획](JUDGE_EXECUTION_PLAN.md)에 설치 의존성·신뢰 검사기·OFF/ON·키 없는 시연·실제 LLM 시연의 차이를 정리했다.
- 기존 회신 원문은 사용자 전달 텍스트로 보존돼 있다. 같은5항목의 직접 원문은 확인하지 못했다. 새 관련 문의(11월15일19:23)는 관찰 시 답변0이었다. 게시·로그인·개별 URL/ID 생성은 하지 않았다.

## 실행한 로컬 검사

읽기 전용 감사 도구 실행 결과: RC5 ZIP104파일, Manifest자체 제외103파일의 크기·SHA 일치, 원본5파일 보존 일치, 정제4파일의 SHA 및 명시적 경로 재배치 동등성 일치. ZIP·Manifest·외부 검사기는 기존 anchor와 일치했다. 같은 anchor 자체가 독립 배포자 인증은 아니다.

처음 원본/패키지 정제본을 바이트 동일 대상으로 잘못 묶어 감사 FAIL이 발생했다. 원본 경로 표기를 재배치한 기존 처리였음을 전 행의 JSON 차이로 확인했고, 별도 초기 결과와 해시를 보존한 후 변환 범위를 명시해 재검사했다. 수치·행·품질 상태가 바뀐 패키지 결함은 관찰되지 않았다. 기능 코드·QA 기대값을 수정해 통과시킨 것이 아니다.

이번에 전체 pytest·브라우저 E2E·Windows 설치·보안 독립감사·Live API를 재실행하지 않았다. 기존 Gemini 기능·데이터 PASS와 과거 Live08 독립 PASS_WITH_MINOR를 참조하되 이번 신규 테스트 성공 수로 합산하지 않는다. 최종 원본 보존 검사는 `evidence/originals_after.json`, 산출물 검사 결과는 `evidence/deliverable_validation.json`에 기록한다.

## 남은 실행 준비와 사용자 조치

단순 추가 데이터 사전승인을 받기 위한 반복 문의는 요구하지 않는다. 대신 보안 Major2 독립 종결, 센터 의존성 허용 등록·Windows 재현, 심사용 LLM 실행을 포함할 경우 별도 재현/인증/비용 계획이 남는다. 과거 회신 URL/문의ID는 확보 가능한 경우 보완한다. 질문 초안은 [ORGANIZER_QUESTION_DRAFT](ORGANIZER_QUESTION_DRAFT.md)에 있으며 이미 관련 새 글이 있어 중복 게시를 권하지 않는다.

RC5는 현재 오프라인 전용이다. Provider 클래스 존재나 과거 Live08 성공을 현재 ZIP의 즉시 Live 실행 가능성으로 해석하지 않는다. 평가 키 제공은 별도 사용자 승인 사항이며 이번에는 열람·생성·복사·포함하지 않았다. 과거 사용 승인08은 재사용하지 않는다.

자료 사용 금지가 공식 확인된 경우가 없어 **PLAN A 유지**, B/C 및 RC5.1 생성은 미발동이다. [대체안 발동 조건](SUBMISSION_FALLBACK_PLAN.md)을 따르며 RC5를 덮어쓰지 않았다.

## 보존·상태

실제 LLM 호출0 / 공공데이터 API 호출0 / 계정 게시0 / Git push0 / 대회 제출0. 공식 웹 문서 열람은 수행했다. 운영 승인 원장·.env.local·공식 DATA·Playbook·RC1~RC5는 수정하지 않았다. 기존 제주시 한정 GO는 유지하고 신규3종의 운영 승인 JSON은 변경하지 않았다. 이 조사 완료는 최종 제출 허가·보안 독립 PASS·신규 다중 Live PASS가 아니다.

결과 경로: `phase6/rc5_submission_resolution/`. Gemini 수동 재검토는 [GEMINI_REVIEW_HANDOFF](GEMINI_REVIEW_HANDOFF.md) 및 [ANTIGRAVITY_REVIEW_REQUEST](ANTIGRAVITY_REVIEW_REQUEST.md)를 사용한다.
