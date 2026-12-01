# 다운로드 무결성

기존5종을 모두 보존했다: analysis.csv(text/csv,UTF-8 BOM), maintenance.csv(text/csv,UTF-8 BOM), plan.json(application/json), trace.json(application/json), summary.md(text/markdown). 파일명은 고정 안전 목록이다. 기존 service.safe_cell의 =,+,-,@ 및 선행 공백 수식 방어를 신규 회귀로 확인했다.

실제 Chromium에서 각5해상도마다 한림읍 품질 실행의5파일을 저장해25개 검사. trace.json을 복원한 동일 실행 객체에 service.exports를 적용하여5개 파일 bytes 전부 동일함을 확인했다. plan 이벤트와 실제 Trace·source/hash·분모70·빈칸1·원본 행 참조·지역을 대조했다. 실제 파일은 evidence/downloads/각폭/에 있다. MIME은 서비스 반환 계약 및 st.download_button의 mime 전달을 확인했으며 HTTP 헤더 전용 독립 검사는 따로 수행하지 않았다.

다른 실행의 nonce/result ID가 포함된 JSON끼리는 bytes가 같아야 할 이유가 없다. 과거 디자인 테스트의 독립 실행 bytes 동등성1FAIL은 보존하고 현재 실행 무결성 검사와 혼동하지 않았다. 운영 nonce를 고정하거나 Trace를 변경하지 않았다. 다운로드 클릭은 on_click='ignore'로 분석 재실행을 일으키지 않는다. UNSUPPORTED CSV는 기존 계약대로 헤더만 있고 거절 근거는 JSON/설명에 남는다.
