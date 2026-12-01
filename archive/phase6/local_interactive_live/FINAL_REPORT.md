> **최신 상태(2026-11-16):** 명시적 사용자 승인 후8600 Live를 활성화했고 사용자5회 제출로 질문 한도에 도달해 종료됐습니다. 실제API6회/6820토큰/예약USD0.0206664. 추가 호출은 차단됩니다. 상세는 [활성화·사용 결과](activation/FINAL_REPORT.md)를 참고하세요. 아래 내용은 승인 전 준비 단계의 보존 기록입니다.

# 로컬 GPT 체험 UI 준비 결과

**LIVE_UI=READY_PENDING_APPROVAL**. 127.0.0.1:8600에 별도 서버를 실제 시작했고 설치된 Chrome으로 승인 차단 및 Mock 분석 화면을 검증했다. **지금 실제 GPT 유료 체험은 승인 대기**다. 기존 8599 OFFLINE PID91689는 유지했다. MAIN/기존 RC/원본 DATA/운영 및 기존 Batch 원장 파일을 수정하지 않았다.

새 체험 승인 ID: `ECOJEJU-EVAL-LOCAL-19703ff2cecc413ca84e0e7f7bc66b9d`. 별도 원장: `~/local-user/Library/Application Support/EcoJeju/local_interactive_live/51c811e769fa4491970aced5ea3ad67c/evaluation.sqlite3`. 상태는 `PENDING_APPROVAL`이며 실제 질문0, API요청0, 보고 토큰0, 예약비용0, 질문별 grants0이다. 기존 Live-08·Batch1·Batch2·운영 원장은 재사용하지 않았다.

## 현재 가능한 체험

- 주소: **http://127.0.0.1:8600**
- 초기 화면 Provider LIVE, 모델 gpt-5.6-luna, 다중 데이터 활성화.
- 승인 전 LIVE 질문 제출은 차단된다. 키 파일 열람과 외부 네트워크도 현재 서버에서 차단했다.
- 사이드바에서 `MOCK_LIVE` 또는 `OFFLINE`을 직접 선택하면 무과금으로 UI·로컬 데이터 계산을 체험할 수 있다. Mock은 실제 GPT라고 표시하지 않는다.
- 승인 후에는 8600만 재시작하여 키 로더 및 실제 네트워크 경로를 활성화한다. 초기 대기 서버가 승인 DB 변경만으로 갑자기 유료 요청을 시작하지 않는다.

서버 시작 명령은 프로젝트 루트에서 다음과 같다. 현재 이미 실행 중이므로 중복 시작할 필요는 없다.

```sh
python3 -B phase6/local_interactive_live/launcher.py serve
```

이 실행기가 자식 환경에 `ECOJEJU_MULTI_SOURCE_ENABLED=true`, `ECOJEJU_AGENT_PROVIDER=LIVE`를 고정하고 127.0.0.1:8600에만 바인딩한다. 별도 `prepare`는 이미 완료했다. 같은 설정을 덮어쓰며 새 ID를 자동 발급하지 않는다.

## 제안 승인 범위 — 아직 미승인

| 항목 | 제안 |
| --- | --- |
| 모델 | gpt-5.6-luna |
| 사용자 질문 | 세션 전체 최대5개 |
| API 요청 | 질문당 최대4회, 세션 전체 최대20회 |
| 출력 | 요청당 최대600토큰 |
| 요청 JSON | 최대20000 UTF-8 bytes |
| 누적 예약 토큰 | 최대200000 |
| 로컬 예약 비용 | 최대USD0.20 |
| 유효 시간 | 명시적 승인 등록 후2시간 |
| 중단 | API 오류·잘못된 Tool/Source/Metric/완료 증거·예산 초과 시 중단, 자동 재시도 없음 |

기존 Batch1+2 사용량을5문항으로 단순 비례한 기본단가 추정은 약USD0.00356이다. 임의 질문의 반복·문맥 차이를 고려한 안내 범위는 **약USD0.004~0.01**이며 예측일 뿐이다. 로컬 예약은 더 보수적이고 실제 청구액의 절대 상한을 증명하지 않는다. 최악 크기의 요청이 계속되면 200000 예약 토큰 한도에 먼저 도달하여5문항을 다 채우지 못할 수 있다.

공식 OpenAI Docs 모델 페이지의 기본 텍스트 요금은 입력100만 토큰당 USD0.20, 출력100만당 USD1.20이다. [GPT-5.6 Luna 공식 문서](https://developers.openai.com/api/docs/models/gpt-5.6-luna). 2026-11-16에 페이지를 실제 열어 확인했다. Provider는 `service_tier=default`, `reasoning.effort=none`이며 기존 안전 예약 단가는 입력0.40/출력2.40을 유지한다. 실제 계정 요금·접근 권한·청구액은 이번에 조회하지 않았다.

## 실제 자체 검증

신규 단위 34 PASS, 동일 `python -O` 반복 34 PASS, 기존 선택 활성 회귀 248 PASS. 각 최종 실행 FAIL/ERROR/SKIP0이다. Chrome1440×900/375×812에서 승인 거절2건+Mock5질문×2화면=12개 검사와 실제5종 다운로드50개를 확인했다. Mock 및 HTTP 경계를 모의한 단위 테스트를 실제 Live 성공 증거로 분류하지 않는다.

기존 대표7문항 Live는 RC5.6/RC5.7와 Gemini Batch2 독립 감사에서7/7 확인했다. 이번 새 interactive 어댑터의 실제 GPT 호출·인증·임의 질문 Live는 미실행이다. 독립 검증은 PENDING_REVIEW, 기존 보안 독립 QA PENDING, Windows NOT_VERIFIED, 제출 NOT_READY를 유지한다.

## 한계

Safari 자체 DOM 자동화·실기기 검증은 수행하지 않았다. 실제 브라우저 검증은 Chrome이다. `제주 읍면동 주민등록인구`, `제주시·서귀포시 자료별 비교 가능성`의 축약 문구는 현재 원본 질문 계약상 UNSUPPORTED다. 질문을 몰래 바꾸지 않고, `제주 읍면동별 주민등록인구`, `제주시와 서귀포시 클린하우스 비교 가능성`을 예시로 제공한다. Source/Metric 안전 검사를 완화하지 않았다.

초기 자체 테스트·드라이버 실패 및 환경 전제 오류도 TEST_REPORT에 보존했다. 실제 API 호출0회, .env.local AI 직접 열람0회, 기존 승인 소비0회, 새ZIP·push·배포·제출0회다.
