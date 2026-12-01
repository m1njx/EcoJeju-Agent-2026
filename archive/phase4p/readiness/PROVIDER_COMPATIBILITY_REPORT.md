# Responses Provider 공식 API 호환성 검토

작성: 2026-11-12T15:43:26.370453+09:00. 실제 API 요청0회. 문서 대조와 Mock 호환성만 확인했으며 Live 연결은 미검증이다.

## 공식 문서와 모델

[공식 모델 문서](https://developers.openai.com/api/docs/models/gpt-5.6-luna)에서 정확한 ID `gpt-5.6-luna`, Responses 및 function_calling 지원, reasoning.effort=none 지원을 확인했다. 비용 지향 준비 후보이며 최신/최고 성능 모델이라는 주장은 아니다. 계정별 모델 접근성은 미확인이고 크레딧 확보가 접근 권한이나 과금 승인 증거가 아니다. dated snapshot은 해당 문서에 없으므로 임의 ID를 만들지 않았고 자동 대체 모델도 없다. 조사한 [GPT-4.1 Mini](https://developers.openai.com/api/docs/models/gpt-4.1-mini)는 Deprecated 표시로 우선 후보에서 제외했다.

## 대조 결과

| 계약 | 기존 상태 | 이번 처리 |
| --- | --- | --- |
| 요청 URL·모양 | Responses 함수 도구 형식 적합 | /v1/responses 유지·공식 endpoint 고정·리다이렉트 거부 |
| 함수 스키마 | type/function, name, parameters, strict=false | 유지. strict=true로 전환할 경우 nullable/required 전 항목 이행이 필요하므로 이번에 계약 변경 안 함 |
| 도구 호출 | required, parallel=false | 유지. built-in 도구·임의 코드·SQL 없음 |
| 도구 결과 반환 | call_id·직전 tool 연결 | 유지 및 source/region/group/metric 연결 검사 추가; 페이지 복구의 limit/offset은 기존 Runtime 정책 유지 |
| 대화 이력 | 요청 user 문맥을 다음 이력에 미보존 | user→함수 호출→function_call_output→후속 user 순서 보존 |
| 추론 모델·store=false | 별도 설정/암호화 추론 보존 불충분 | reasoning 설정·호환 include 추가·encrypted_content 원문 보존, 공개 로그에는 제외 |
| 키 | ECOJEJU_LLM_API_KEY 기본값 | OPENAI_API_KEY만 허용; 기존 변수·임의 key_env 거절 |
| 오류 | 일반 transport 예외 | HTTP400/401/403/404/429/5xx, timeout 안전 코드·중단·재시도 없음 |
| 응답 | output/function_call 위주 | 실제 HTTP completed 상태 요구·incomplete/failed/기타 중단·error/반환형/중복 call_id 거부 |
| 비용·횟수 | 사전 예산 예약 | 누적 토큰 추정 가드·락·usage 집계·초과 시 후속 중단 추가 |

요청/반환 형식은 [Function calling](https://developers.openai.com/api/docs/guides/function-calling)과 [Responses Reference](https://developers.openai.com/api/reference/python/resources/responses/methods/create)를 대조했다. 서버 strict=false는 명시적 선택이며 로컬 SCHEMAS·Runtime.validate·verify_result·Metric Registry가 계속 최종 허용 경계를 검사한다. free-form 모델 산문은 답변 수치로 사용하지 않고 검증된 도구의 결과만 최종 응답에 들어간다.

[추론 가이드](https://developers.openai.com/api/docs/guides/reasoning)에 따라 stateless 이력의 암호화 추론을 보존한다. include=reasoning.encrypted_content는 현재 가이드에서 호환 옵션으로 허용된다. 이를 Trace/보고서에 공개하지 않는다. Mock은 과거 최소 응답 fixture의 status 누락/합성 call_id만 명시적으로 지원하며 실제 HTTP 응답에 그 완화가 적용되지 않는다. Mock instance는 MOCK_RESPONSES_TRANSPORT로 표시한다.

수정 파일은 phase2p/ecojeju_agent/providers.py 한 개다. Runtime·Metric Registry·Engine·Phase3-P UI·테스트 원문은 수정하지 않았다. SDK 미설치 상태에서 기존 urllib 표준 라이브러리 경로를 유지했다. 실제 서버 수락·모델 정확성·계정 권한·지연/성능은 별도 Live 검증 대상이다.
