# Phase 7.3 제품 경험·분석 답변 품질 개선

자체 판정 **PASS_WITH_MINOR**. 실제 MAIN `phase3p/product_app.py`의 제품 표시 계층을 개선했다. 검증된 계산 엔진·Query Intent·7개 Metric·Source Registry·Finish·승인/비용 로직은 변경하지 않았다. 기존 RC6.1 ZIP과8616 서버는 그대로이며 새 검증용 미리보기는 **http://127.0.0.1:8636**이다. 이 서버는 OFFLINE/Mock 전용 가드가 적용돼 실제 유료 활성화·외부API를 차단한다.

Q1은 원래 **UNSUPPORTED**를 유지한다. 별도 OFFLINE 질문으로 계산한 등록 자료를 참고로만1294/388행·날짜·정의와 함께 제시한다. 원래 질문 CSV는 수치행 없이 유지하고 참고 실행은 Trace/요약에서 분리한다. Q2는 **LIMITED/SOURCE_PARALLEL**이며 두 도시의 기록·날짜·컬럼·비교 범위를 구조화했다. 우열/효율/부족도/미검증비율은 계산하지 않는다.

핵심 숫자 카드→요약·그래프/표→출처·한계→후속 질문 순으로 배치했다. 일반 결과에는 개발용 진단/식별자를 노출하지 않고 기술 탭과 JSON 원문에 보존한다. 선택 Provider·실제 결과 Provider·로컬 사전검증·모의 토큰/실제 비용을 구분하며 현재 LIVE 아래에서 예전 OFFLINE 결과를 복원해도 실행 방식이 바뀌지 않는다.

| 범위 | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|
| 신규 답변/바인딩 단위 | 50 | 0 | 0 | 0 |
| python -O 반복 | 50 | 0 | 0 | 0 |
| 기존 RC6.1 원본 테스트 | 99 | 0 | 0 | 0 |
| 기존 활성 회귀 | 248 | 0 | 0 | 0 |

실제 Chrome 5개 해상도의 주검사 92기록과 최종 표시 보완 검사 16기록을 남겼다. 원본 수치·Source/Metric·5종 다운로드 103세트/515파일을 대조했다. 주검사는 evidence/full_matrix_source_revision.json의 버전이며, 마지막 카드 분모/지역수와 스크롤 iframe 비초점 보완은 별도 최종 지문으로 재검증했다. 상세 범위·마지막 표시 보완의 재검증은 BROWSER_VISUAL_AUDIT 및 증거 JSON에 있다. 초기 자체 테스트/드라이버 실패도 보존했다. 역사적 전체 테스트의 모든 실패가 해소됐다고 합산하지 않는다.

실제 OpenAI/공공데이터 API **0회**, 실제 비용0. .env.local 내용/키 조회0, 원장 변경0, 새 제출ZIP0, push/배포/제출0. 구현/자체검증/독립검증/데이터게이트를 분리한다. 기존 제주시 고정원본GO와 기존 보조3종의 승인·QA 범위를 유지하며 거버넌스 원본은 수정하지 않았다.

새 Gemini QA **PENDING_REVIEW**, 별도 보안 QA **PENDING**, Windows 실실행 **NOT_VERIFIED**, 제출 **NOT_READY**. 기존 대표7문항 실제Live PASS는 역사적 증거다. 이번 UI의 일반Live/모든 한국어 표현을 실제GPT로 확인했다고 주장하지 않는다. Streamlit 테마/공개 HTML컴포넌트 기본정책 경고·Popper 경고, 실기기IME/접근성 전수 미검증·제한 문법은 남는다. 콘솔/컴포넌트 경계는 CONSOLE_AND_COMPONENT_NOTES에 보존했다.

변경파일:
- `phase3p/product_app.py`
- `phase3p/design/view.py`
- `phase3p/product_experience.py`
- `phase3p/design/product_results.py`
- `phase3p/design/product_results.css`

구체 diff·SHA는 evidence/changes.diff·changes.json, 보호 원본 대조는 originals_before/after.json을 참조한다. 별도 검증 포트는 유지하고 기존8616은 종료·덮어쓰기하지 않았다.
