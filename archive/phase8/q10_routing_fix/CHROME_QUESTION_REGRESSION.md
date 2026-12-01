# ECOJEJU-AGENT Phase 8.16 — 실제 Chrome 브라우저 질문 회귀 검증 보고서 (CHROME QUESTION REGRESSION)

## 1. 개요 및 검증 환경

Phase 8.16에서는 실제 Chrome 브라우저(Playwright 구동, Chrome v157.0.8103.79) 환경에서 수정된 비진단 후보 패키지를 기동하고, 사용자 요구사항에 명시된 10개 핵심 케이스(A~J)를 OFFLINE, MOCK_LIVE, LOCAL_SYNTHETIC_LIVE 모드에 걸쳐 전수 검증하였다.

- **실행 서버**: Streamlit 네이티브 UI (로컬 포트 격리 구동)
- **보안 감사 훅**: 네트워크 외부 접속 차단(`socket.connect` 로컬 제한), `.env.local` 접근 차단
- **실제 유료 OpenAI API 호출**: **0건** (`actual_paid_openai_api_requests: 0`)
- **실행 결과 요약 증거**: `phase8/q10_routing_fix/evidence/chrome_q10_question_regression.json`
- **다운로드 증거**: `phase8/q10_routing_fix/evidence/downloads/{OFFLINE,MOCK_LIVE,LOCAL_SYNTHETIC_LIVE}/Q10_A/`

---

## 2. 케이스별 실제 Chrome 브라우저 실행 결과 (Cases A ~ J)

### Case A: 원래 실패했던 Q10 문장 그대로 제출
- **질문 원문**: `"한림읍 재활용 수거함 수량 합계는 몇 개인가?"`
- **OFFLINE**:
  - 상태: `COMPLETED`, 등록 행 수: `70`, 수량 기록 합계: `188`
  - 5종 표준 다운로드(`analysis.csv`, `maintenance.csv`, `plan.json`, `trace.json`, `summary.md`) 생성 및 내용 검증 완료
  - KPI 카드: `188` 정상 표시
- **MOCK_LIVE**:
  - 상태: `COMPLETED`, 등록 행 수: `70`, 수량 기록 합계: `188`
  - Mock Provider 요청: `0건` (단일 소스 레거시 수량 엔진 직접 집계)
  - 5종 다운로드 일치 확인
- **LOCAL_SYNTHETIC_LIVE**:
  - 상태: `COMPLETED`, 수량 합계: `188`
  - 원장 예약: `calls_delta = 3` (catalogue -> aggregate -> finish), `duplicate_reservations = 0`
  - 실제 API 요청: `0건`, 5종 다운로드 검증 완료
- **판정**: **PASS**

### Case B: 대화체 질문 ("한림읍 재활용 수거함이 몇 개야?")
- **OFFLINE / MOCK_LIVE / LOCAL_SYNTHETIC_LIVE**: 전 모드 `COMPLETED`
- **수량 합계**: `188`개, 등록 행 수: `70`행 완벽 일치
- **판정**: **PASS**

### Case C: 총합 요구 질문 ("한림읍 재활용 수거함 총합 알려줘")
- **OFFLINE / MOCK_LIVE / LOCAL_SYNTHETIC_LIVE**: 전 모드 `COMPLETED`
- **수량 합계**: `188`개, 등록 행 수: `70`행 완벽 일치
- **판정**: **PASS**

### Case D: 이전 DIAG에서 실제 성공한 Q10 명사구 ("한림읍 클린하우스 재활용 수거함 수량 합계")
- **OFFLINE / MOCK_LIVE / LOCAL_SYNTHETIC_LIVE**: 전 모드 `COMPLETED`
- **수량 합계**: `188`개, 등록 행 수: `70`행 완벽 일치 (하위 호환성 100% 유지)
- **판정**: **PASS**

### Case E: Q08 → Q09 → Q10 연속 실행
1. `Q08` (제주시 재활용 수거함 수량 합계): `COMPLETED`, 26개 읍면동, 총 `3,753`개
2. `Q09` (제주시 종량제 수거함 수량 합계): `COMPLETED`, 26개 읍면동, 총 `2,603`개
3. `Q10` (한림읍 재활용 수거함 수량 합계): `COMPLETED`, 1개 읍면동, 총 `188`개
- 연속 질의 간 이전 상태 누수나 오염 없이 각각 정확한 모집단과 수치를 반환함.
- **판정**: **PASS**

### Case F: Q10 → Q11 (주민등록인구 43행) 데이터 소스 전환
1. `Q10` (클린하우스 수량 엔진): `COMPLETED`, `portal:15110514:20251224:1ae1ab16de12`, `188`개
2. `Q11` (`제주 읍면동별 주민등록인구`): `COMPLETED`, `C_POPULATION`, 43행 (제주시 `483,966`명, 서귀포시 `178,151`명)
- 소스 식별자 전환(`portal:15110514` -> 인구 데이터) 및 테이블 구조 전환 완벽 수행.
- **판정**: **PASS**

### Case G: Q03 → Q06 검증된 대화 맥락 유지
1. `Q03` (`제주시와 서귀포시 클린하우스 자료를 비교해서 설명해 줘.`): `LIMITED`, `SOURCE_PARALLEL` (제주시 1,294행, 서귀포시 388행)
2. `Q06` (`앞에서 비교한 두 도시의 데이터 기준일은 각각 언제야?`): `LIMITED`, `SOURCE_PARALLEL`, `conversation_context.run_id`가 Q03의 실행 ID와 일치
- 대화 맥락이 없는 두 도시 질문은 차단하되, 직전 Q03 완료 결과가 있을 때만 안전하게 후속 질의를 해결함.
- **판정**: **PASS**

### Case H: 정상 질문과 유사하지만 미지원 조건을 포함하는 질문 차단
검증 질문 4종:
1. `"한림읍 재활용 수거함 면적 합계는 몇 개인가?"` -> `UNSUPPORTED` (면적 지표 미지원)
2. `"한림읍 일반쓰레기 수거함 수량 합계는 몇 개인가?"` -> `UNSUPPORTED` (일반쓰레기 미지원)
3. `"한림읍 등록 건수와 재활용 수거함 수량 합계는 몇 개인가?"` -> `UNSUPPORTED` (복수 지표 혼합 차단)
4. `"한림읍 재활용 수거함 평균 수량은 몇 개인가?"` -> `UNSUPPORTED` (평균 연산 미지원)
- **실제 API 호출**: **0건** (비용 예약 발생 0건)
- **판정**: **PASS**

### Case I: 잘못된 기간·Metric·지역 요구 차단
검증 질문 3종:
1. `"2024년 한림읍 재활용 수거함 수량 합계는 몇 개인가?"` -> `UNSUPPORTED` (미지원 시점 조건)
2. `"서귀포시 재활용 수거함 수량 합계는 몇 개인가?"` -> `UNSUPPORTED` (미지원 지역 수량 컬럼)
3. `"인구 대비 한림읍 재활용 수거함 수량 합계는 몇 개인가?"` -> `UNSUPPORTED` (비율 분석 불가)
- **실제 API 호출**: **0건**
- **판정**: **PASS**

### Case J: Q10 자연어 질문의 더블클릭 및 비용 멱등성
- **테스트**: `"한림읍 재활용 수거함 수량 합계는 몇 개인가?"` 질문에 대해 실제 Chrome 브라우저에서 빠른 더블클릭(20ms 간격) 및 3회 연속 클릭 수행.
- **결과**:
  - `trusted_clicks_observed`: 2회 / 3회 감지
  - `logical_executions`: 정확히 **1건**
  - `questions_delta`: 정확히 **1**
  - `calls_delta`: 정확히 **3** (catalogue, aggregate, finish)
  - `duplicate_reservations`: **0건**
- **판정**: **PASS**

---

## 3. Chrome 회귀 검증 결론

모든 10개 핵심 케이스(A~J)가 실제 브라우저 환경에서 기대 결과와 정확히 일치하였으며, 미지원 질문 차단과 중복 실행 방지가 무결하게 유지되었다.

- **`NATURAL_LANGUAGE_REGRESSION` 판정**: **`PASS`**
