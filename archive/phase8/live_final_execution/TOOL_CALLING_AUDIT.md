# 실제 Tool Calling 감사

작성 2026-11-18T00:14:35.681546+09:00. 실제 대상은 동결 Candidate B 원본 ZIP이다. 기존 Baseline A/B·RC·DATA·QA·Windows 작업은 수정하지 않았다. 실제 유료6요청 외 추가 API 호출 없음. 기존 키는 승인된 서버 로더만 사용했고 키값을 직접 읽거나 복사하지 않았다. 증거 루트 `runs/P81-20261117T234126-76ce06cbc1/`.

TOOL_CALLING=PARTIAL. Q01/Q02의 실제6개 도구 선택은 검증됐지만 다중 Source 핵심 Q03/Q06은 Provider 전에 거절되어 전체 Multi-Source Live 성공을 선언할 수 없다.

6회 전부 POST /v1/responses HTTP200, 설정모델 gpt-5.6-luna, max_output_tokens600, reasoning none, tool_choice required, 병렬 false다. 응답 모델은 제품의 허용모델 검사에 통과했지만 응답 모델 버전 문자열 자체를 별도 원시 HTTP 기록으로 저장한 것은 아니다. 구성모델/HTTP상태/usage/서버 function call_id/Finish/원장 기록을 대조했다.

Q01 Source portal:15110514:20251224:1ae1ab16de12, requested/executed registered_records/count, 필터없음. Q02 같은 Source, region=한림읍 eq 필터와70행 일치. 레거시 production의 metric_id=null을 새 지표로 위조하지 않는다.

원장 requests6건과 두 trace의 calls 각3건이 일치하고6개 서버 call_id는 서로 다르며 mock prefix가 아니다. Finish는 실제 발급 result_id를 참조한다. 실제 ID 목록은 evidence/paid_usage_final.json과 Q01/Q02 trace에 있다. HTTP x-request-id 헤더·인증 헤더·원시 요청/응답 전체는 수집하지 않았다.
