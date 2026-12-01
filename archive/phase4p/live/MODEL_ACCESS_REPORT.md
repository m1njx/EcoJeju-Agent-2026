# 모델 접근성 결과

요청 모델은 승인된 gpt-5.6-luna 한 종이다. 공식 문서에서 Responses/함수호출 지원을 재확인했으며 모델을 바꾸지 않았다. 모델에 대한 실제 계정 접근 가능 여부는 **UNVERIFIED_NO_API_RESPONSE**다.

첫 요청에 HTTP 응답이 없고, 별도 DNS 이름 해석도 실패했다. 따라서 모델 존재 오류404, 계정 모델 권한, API 인증401, 권한403, 크레딧/429를 확인했다고 주장하지 않는다. PROVIDER_TRANSPORT_ERROR를 모델 접근 거부로 바꿔 쓰지 않는다. 현재 최종 차단 분류는 BLOCKED_NETWORK_DNS다.

키 존재·비어있지 않음은 PASS지만 인증 유효성 검증은 미수행이다. 환경변수 미상속이 아니므로 다른 프로세스·파일·Keychain·history에서 키를 찾거나 키 재입력을 요구하지 않는다.

공식 참고: https://developers.openai.com/api/docs/models/gpt-5.6-luna 및 https://developers.openai.com/api/docs/guides/function-calling . 공개 문서 열람은 계정 접근 검증과 별개다.
