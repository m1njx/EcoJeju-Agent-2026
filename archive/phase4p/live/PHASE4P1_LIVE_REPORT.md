# Phase4-P1 실제 Live Smoke 결과

작성 2026-11-12T16:38:22.480226+09:00. **최종 판정 BLOCKED — BLOCKED_NETWORK_DNS**다. 승인된 단일 세션에서 첫 질문의 요청1회를 시도했으나 HTTP 응답 전에 PROVIDER_TRANSPORT_ERROR로 중단했다. 후속4개 질문은 UNVERIFIED다. 재시도·모델 변경·추가 과금 호출을 하지 않았다.

OPENAI_API_KEY는 현재 실행 프로세스에 존재하고 비어 있지 않음을 값 없이 확인했다. 키 미상속이 아니다. 공식 모델/가격 문서와 기존 Phase4-P0 외부 PASS·준비 체크리스트·이슈를 읽고 무과금 DRY_RUN, config/endpoint/manifest/원본 해시/마스킹/한도 검증을 완료했다. 운영진 공식 데이터 GO는 제주시20251224 고정 CSV1종만 유지한다.

## 실제 실행

승인 ID ECOJEJU-LIVE-20261112-01, 모델 gpt-5.6-luna, endpoint https://api.openai.com/v1/responses. 실제 명령은 LIVE_EXECUTION_MANIFEST에 있다. session_runner는 기존 live_smoke.main을 동일한 --live/--approve-metadata-export/--approval-id 인자로 호출하고, 원래 실제 HTTP transport를 사용하는 계측 subclass만 연결했다. Fake/Mock 경로를 Live로 표시하지 않았다. one_shot_guard는 세션 재실행을 막으며 삭제하지 않았다.

첫 질문: “제주시 지역별 클린하우스 등록 현황”. 요청5,283bytes, 출력상한600, 예약토큰6,907, 예약USD0.0039628. 응답 HTTP status 없음, API error code 없음, 실제 Tool 호출0회·최종 숫자 없음이다. Agent의 내부 FAIL/PROVIDER_TRANSPORT_ERROR 원문은 보존하고 최종 인프라 판정은 BLOCKED로 분류했다.

인증정보 없는 socket.getaddrinfo(api.openai.com,443) 진단에서도 gaierror errno8 이름 해석 실패를 확인했다. HTTP 응답 미수신과 함께 DNS/네트워크 환경 차단을 원인으로 판단한다. 원래 요청의 내부 URLError 문자열은 비밀보호 때문에 저장하지 않아 그 문자열까지 재현했다고 주장하지 않는다. 키 유효성·모델 접근성·모델 오류 여부는 UNVERIFIED이며 401/404로 오인하지 않는다.

## 수정과 자체 검증

Provider에서 검사 JSON(ensure_ascii=False)과 실제 전송 JSON(기존 기본 ASCII escape)의 불일치를 사전 발견했다. 실제 요청도 UTF-8 ensure_ascii=False로 통일하고 wire bytes 상한을 재검사했다. HTTP status/허용된 API error code만 안전하게 기록하도록 했다. 세션 계측은 usage 누락/불일치·예산/모델/질문/로컬 경로 경계를 검사하고 즉시 중단한다. 원문 body·headers·암호화 추론은 저장하지 않는다.

수정 뒤 기존 회귀271 PASS·외부 UI19 PASS·준비32 PASS, 외부 Provider35+신규6=41 PASS다. Legacy24 PASS/1 FAIL은 역사적 오답 기대값 불일치로 원문/FAIL을 유지했다. 총 고유388개 중387 PASS·1 FAIL·0 ERROR·0 SKIP다. python -O의 명시4검사도 PASS다. 이 결과는 Mock/로컬 회귀이며 Live 성공이 아니다.

## 수치·사용량·한계

별도 표준 csv/Counter 검산에서1294행·26지역·한림읍70행·이름 빈칸1행(전체4행)을 확인했다. 그러나 실제 모델 응답과 도구 반환이 없어 Live 수치 대조는 전부 미검증이다. API usage 보고0건이며 내부0 카운터를 실제0토큰/청구0으로 해석하지 않는다. 실제 사용량·청구액은 확인 불가다. 로컬 예약USD0.0039628를 유지했고 남은 예약 한도를 추가 사용하지 않았다.

기존 면적 질문은 원래 Agent의 로컬 Metric 가드가 모델 전에 거절하는 경로다. 이번에는 그 질문도 실행되지 않았다. 향후 그 로컬 경로를 통과해도 “5문항 전부 Live 모델 해석” PASS로 바꿀 수 없으며 별도 검증 범위를 명확히 해야 한다. 보안 가드를 우회하지 않았다.

## 보존·다음 조치

UI·디자인·CSV·기존 감사·Playbook은 쓰지 않았다. 허용된 수정은 providers.py와 신규 Phase4-P1 코드/증거다. 보존 비교는 evidence/preservation.json이다. UI·기존 디자인 파일·Phase0·Playbook 기존 파일의 SHA-256 변화는 없다. 디자인 영역에는 동시 작업으로 보이는 신규 파일115개를 관찰했다. 생성 주체를 단정하지 않으며 전체 디자인 트리가 전후 동일하다고 주장하지 않는다. Playbook의 기존 PARTIAL은 유지한다. 이전 외부 PASS는 유지하지만 새 Provider 변경은 PENDING_REVIEW다.

네트워크가 허용되는 실행 환경에서 계정 인증·모델 접근을 확인하는 후속 실행이 필요하다. 이미 사용한 단일 세션의 guard를 삭제하거나 자동으로 재실행하지 않는다. 키 재입력/대화창 전달·history/Keychain 검색은 필요하지 않으며 수행하지 않았다. Git push·원격 배포·대회 제출·자동 충전·Antigravity CLI 호출은 없다. 요청된 문서11종과 실제 비밀 제거 Trace/단계 기록을 보존했다.
