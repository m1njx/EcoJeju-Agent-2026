# 모델·API·의존성 설명

기본 OFFLINE: 키와 외부 LLM 통신 없이 RuleProvider + 결정적 공개자료 도구로 계산합니다. MOCK_LIVE: Responses Tool Calling 모의 전송이며 실제 HTTP 모델 요청은 0입니다. GPT LIVE: 명시적 사용자 활성화 후 OpenAI Responses API의 gpt-5.6-luna를 사용하도록 고정된 검증 코드입니다. 실제 서버 주소는 https://api.openai.com/v1/responses 이며 SSL 검증을 유지합니다.

이 후보 제작에서는 실제 모델 접근·요금을 새로 조회하거나 유료 API를 호출하지 않았습니다. 코드의 로컬 예약 계산은 입력 $0.40/백만 토큰, 출력 $2.40/백만 토큰의 이전 계획 값을 사용합니다. 현재 공식 요금 확정 또는 모델 접근 성공의 증거가 아닙니다. 실제 평가 전에 참가자가 공식 요금/접근권한을 확인하고 다를 경우 별도 승인·설정 변경 전 호출하지 않습니다. 청구액은 계정 사용 내역 확인 전 NOT_VERIFIED입니다.

제품 사용량 화면의 초기 유한 한도: 총 요청120회, 질문당8회, 출력600토큰/요청, 예약토큰1000000, 로컬 예산USD1.00. 질문수와 기간의 0은 해당 추가 제한 미사용이며 요청·토큰·비용 가드는 유지됩니다. 이 초기값은 실행 권한이 아닙니다. 사용자가 화면에서 값을 검토하고 명시적으로 활성화해야 새 승인과 독립 원장이 생깁니다. Batch1/2·운영 승인 재사용 금지.

Python: 3.12~3.14 / Windows 권장3.12 x64. requirements.txt 36개 고정 의존성, 직접 의존성 Streamlit1.54.0 / pandas2.3.3. OpenAI SDK 추가 설치 없이 기존 표준 라이브러리 HTTPS Provider를 사용합니다. 최초 설치는 PyPI 인터넷이 필요합니다. wheelhouse를 제공하지 않아 완전 오프라인 최초 설치는 미검증입니다. 설치 이후 OFFLINE 런타임은 로컬 자료·자산만 사용합니다.

키 설정은 EVALUATION_API_KEY_GUIDE.md / USER_GUIDE.md, 외부 확장 모듈은 WINDOWS_DEPENDENCIES.md / WINDOWS_EXTENSION_INVENTORY.json 참조. Playbook 절대 경로·개발 가상환경·개발 키 파일에 의존하지 않습니다. 과거 대표7문항 실제 Live PASS와 현재 후보의 미실행 Live를 구분합니다.
