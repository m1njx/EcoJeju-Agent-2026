# 도구·Trace 대조

1. 대상 ZIP과 정식 검증기·런처·내부 payload·Manifest의 SHA-256을 연결했다. 일반 및 python -O에서 114개 파일을 대조하고, 프로젝트 사전 import가 없음을 확인했다.
2. 실제 Chrome 무과금 분석의 Trace에서 Q08과 Q09의 Source, 두 수량 Metric, 기준일과 질문, 인구 Metric 및 43행 결과를 각각 확인했다. OFFLINE 결과의 식별자와 API 요청 0 표기는 해당 모드의 증거다.
3. 별도 Port·HOME의 실제 Chrome에서 제출 DOM 클릭과 Streamlit 제출 프레임을 대조했다. 원시 프레임, 위젯 ID, 사용자 입력 원문, API 키, 인증 정보는 프레임 증거에 저장하지 않았다. 검증용 질문과 재실행 여부는 Trace에서 확인했다.
4. 실제 GPT Tool 호출의 call_id, 모델·Provider, Source·Metric, finish 참조, Trace/run_id와 실제 브라우저 다운로드 간의 교차 검증은 신규 승인 후 실행한다. 과거 AppTest 호출을 이번 Chrome 호출로 집계하지 않는다.

[검증 대상 파일 집합과 해시](evidence/identity.json) · [독립 DIAG 검증 범위](../../phase0/antigravity/reviews/phase8_8_controlled_live_external/status.json)
