# Phase8 최종 GPT LIVE 사전 점검 결과

검증 시각: 2026-11-17T22:55:30.484340+09:00

대상은 동결된 Candidate B ZIP이며 MAIN 개발 소스가 아니다. 원본 수정·새 ZIP 생성·유료 API 호출·기존 승인 원장 열람은 수행하지 않았다. 최초 패키지 설치의 PyPI 접속과 공식 문서 열람은 수행했으나 OpenAI API 요청은 0회다.

## 최종 판정

|항목|판정|
|---|---|
|LIVE_PREFLIGHT|PASS (Mac 무과금 준비 범위)|
|LIVE_PRODUCT_END_TO_END|NOT_RUN_PENDING_APPROVAL|
|EVALUATION_KEY|PREPARATION_READY (실제 키·계정 권한 미확인)|
|SUBMISSION_READINESS|NOT_READY|
|Phase8 독립 검증|PENDING_REVIEW|
|기존 보안 Major1/2|RESOLVED / RESOLVED|
|기존 보안 전체|PASS_WITH_RISK 유지|

## 실제 수행

동결 ZIP의 외부 신뢰 해시와 8개 배포 파일/114개 payload를 확인하고 원본 검증기 경로로 새 HOME·venv에 설치했다. macOS arm64 Python3.14에서 의존성36종 설치/pip check 성공. 최초 설치는 PyPI를 사용했다.

제품 배포본 회귀 일반66 PASS / -O66 PASS, FAIL0/ERROR0. Chrome1440·375에서 36개 기록 PASS, 다운로드 170개 검증. 기존66개를 두 번 실행한 결과이며132개 고유 테스트라고 합산하지 않는다. 정상 종료·재실행과 새 브라우저 질문·5종 다운로드도 확인했다. 재실행 포함 총175개 파일을 확인했다. 콘솔 error0, warning4141회(13종)는 원문·분류를 보존하고 원본을 수정하지 않았다.

이번7문항 Mock Provider 요청은 Q1/Q2/Q3/Q6 각3회, 나머지0회다. 실제 유료 호출은0회다. 시점 혼용·환경관리 우열·미지원 운영시간 거절을 실제 GPT 성공으로 표시하지 않는다. Q5의 검증된 관련 사실과 Q6 맥락은 출처·실제 Provider를 구분한다.

Candidate B 및 Baseline A의 1108개 기존 파일이 작업 전후 동일하다. MAIN/QA/DATA/Windows remediation/기존 서버를 수정하지 않았다. 기존 승인 원장과 .env.local 열람0회. 새 제출 ZIP0개. 격리8688 서버만 종료했다.

## 실제 LIVE 시작 전 필요한 새 승인

제안은 모델gpt-5.6-luna / 위7문항 / 총 API16회(실패 포함) / 문항당4회 / 출력600 / 예약대리토큰346000 / 로컬예약USD0.20 / 활성화 후120분이다. 아직 승인·적용하지 않았다. 요청당 최대 예약0.0098496, 16회0.1575936으로 계산했다. 별도 인증 GET 없이 첫 승인된 모델 POST로 접근을 확인하고 오류 시 즉시 중단한다. 실제 청구액은 로컬 예약과 다를 수 있다.

사용자가 별도 평가 키를 서버에 직접 설정하고 새 범위를 명시적으로 승인해야 한다. 기존 Live Batch1/2와 8600 체험 승인은 사용하지 않는다. 가격·접근 조건이 달라지거나 검증 불일치가 발견되면 중단한다.

Windows 네이티브는 별도 담당이며 이번 검증에 포함하지 않았다. 기존 보안 잔여 위험, 최신 제품 실제 GPT E2E 미실행, 키 제공/계정 권한, 최종 제출 승인은 남아 있다. 상세 근거는 각 보고서와 `ANTIGRAVITY_REVIEW_REQUEST.md`를 따른다.
