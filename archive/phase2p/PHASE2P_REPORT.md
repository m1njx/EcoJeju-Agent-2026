# EcoJeju-Agent Phase 2-P 완료 보고서

작성 시각: 2026-11-12T12:05:48.029978+09:00

**중앙 Agent 핵심 실행 구조의 프로토타입 구현·자체 테스트 완료. 공식 데이터 게이트 NO_GO, 새 코드 독립 검증 PENDING_REVIEW. 실제 LLM 검증은 LIVE_SMOKE_TEST_PENDING이다.** 기존 Phase 1-P 감사 PASS_WITH_MINOR를 새 버전 감사 PASS로 확대하지 않았다.

## 1. Phase 1-P.1 보완 결과

기존 API에 page_empty, structural_identity, semantic_comparability, 표준 용어 사전을 추가하고 Playbook 보조 검산을 선택적으로 처리했다. 엔진은0.1.1이다. 기존59개 회귀를 포함해 64 PASS / 0 FAIL / 0 SKIP다. 초기63개 통과 후 Phase 2-P에 진입했고 추가 import 실패 테스트를 포함한 최종64개도 통과했다.

이슈별 처리 근거·호환성·재현 명령은 `../phase1p1/PHASE1P1_REPORT.md`, 기계 상태는 `ISSUE_RESOLUTION.json`이다. 단지명 빈칸4행, 완전 중복 초과3행, 원문 식별키 중복 의심18그룹, 공백 정규화 후보11그룹을 표준 용어로 유지했다. 과거 감사 문서는 수정하지 않았다.

## 2. Phase 2-P 구현 기능

- Question Interpreter: 제한된 한국어 분석 의도·실제 지역 라벨·지표·제공판 조건 추출, 모호·미지원·명령/키 전송 요구 식별.
- Data Selection: 등록 데이터 ID만 사용, 실제 컬럼·등록일·관측 단위·파일 유무 확인. 없는 제공판을 현재판으로 조용히 치환하지 않음.
- Planning Engine: 단계별 Provider 제안을 검사하고 실제 catalogue/compare/capability_check 결과로 계획 변경. 실패 시 이유를 기록하고 지원되는 등록 현황 집계로 제한.
- Tool Calling: 기존 Dataset catalogue/query/aggregate/quality/compare 재사용. capability_check와 finish를 포함한 허용 함수7개, 매개변수 스키마·데이터 선택·필터·지표 제한.
- Validation Engine: 반환 지문·데이터 해시·원본 순번·조건·분모·단위 검사, 조회/집계/수량 합계·품질 후보의 원문 직접 계산 대조, 제한된 결과 경로로 주장 검증.
- Execution Trace: 질문, 해석, 계획, 선택 자료, 실제 도구 상태, 변경 이유, 최종 수치, 행 참조·출처·제약·재현 지문 기록. 원문 주소·시설명·지시문을 Provider 문맥이나 Trace에 복사하지 않음.

핵심 코드는 `ecojeju_agent/`에 있다. 엔진을 다른 프레임워크로 재작성하지 않았다. 새 LLM SDK나 프레임워크·의존 패키지를 설치하지 않았고, 런타임 Multi-Agent를 사용하지 않는다.

## 3. 테스트 실행 결과

| 구분 | PASS | FAIL | SKIP | BLOCKED/미검증 |
| --- | ---: | ---: | ---: | --- |
| 기존 엔진59개 + Phase 1-P.1 회귀5개 | 64 | 0 | 0 | 없음 |
| Agent·Fake/Stub Provider·안전 제한 | 48 | 0 | 0 | 실제 LLM 호출 제외 |
| 실제 CSV 독립 계산 + Playbook 보조 대조 | 50 | 0 | 0 | 외부 독립 감사 아님 |
| Playbook 없는 실제 실행의 핵심 검산 | 46 | 0 | 보조 검사4개 | 선택적 Playbook 부재 |
| 실제 LLM API 스모크 | 0 | 0 | 별도 테스트 미실행 | LIVE_SMOKE_TEST_PENDING / 유료·전송 승인 없음 |

Pytest 합계는 **112 PASS / 0 FAIL / 0 ERROR / 0 SKIP**다. 서로 다른 검산 항목 수를 Pytest 수에 더하지 않는다. 증거는 두 Phase의 artifacts/pytest.xml 및 검산 JSON이다.

추가 검증은 자연어 의도·지역 선택, 잘못된 데이터/제공판 선택, 실제 중간 결과에 의한 재계획, 없는 컬럼, 결과 숫자 일치, 가짜 주장, 위조된 반환 지문과 지문 재계산 후에도 틀린 숫자, 도구 실패, 페이지 수정 재시도1회/비활성, 호출/전체 시간초과, 반복·단계·도구 예산, 스키마 추가 키·bool 정수, 악성 사용자·데이터 지시문, API키 마스킹, 같은 계획의 재현과 입력 변경 시 숫자 변화를 포함한다.

중간에 전송 모의 테스트1개가 실패했다(44 PASS /1 FAIL). 주소 셀 유출 검사가 컬럼명 `도로명 주소`에도 일치한 테스트 명세 문제였다. 실제 주소 셀과 데이터 지시문이 문맥에 없는지 검사하도록 고쳤고, 추가 설정 검증을 포함해 최종48개가 통과했다. 실패 XML과 원인·해소는 `artifacts/pytest_before_test_fix.xml`, `test_failure_resolution.json`에 보존했다.

## 4. 실제 Agent 구현 범위와 사례

| 사례 | 입력 성격 | 실제 도구 경로 | 결과 |
| --- | --- | --- | --- |
| CASE1_AGGREGATE | ACTUAL_QUARANTINE | catalogue → aggregate | COMPLETED |
| CASE2_INCOMPARABLE | SYNTHETIC_FIXTURE | catalogue → compare → aggregate | LIMITED |
| CASE3_SUFFICIENCY | ACTUAL_QUARANTINE | catalogue → capability_check → aggregate | LIMITED |
| CASE4_MISSING_COLUMN | ACTUAL_QUARANTINE | catalogue → aggregate | LIMITED |
| CASE5_PARAMETER_REPAIR | ACTUAL_QUARANTINE_FAKE_PROVIDER | catalogue → query → query | COMPLETED |
| CASE6_UNSUPPORTED | NO_CALCULATION |  | UNSUPPORTED |
| COMPARISON_DATA_UNAVAILABLE | ACTUAL_WITH_METADATA_ONLY_CANDIDATE | catalogue → compare → aggregate | LIMITED |

CASE1 실제 지역별 등록 행 합계는1294, 지역26개다. 한림읍 필터는70행이며 페이지 반환수와 분모를 구별한다. CASE2는 다른 지역 범위·기준일의 **가상 자료** 비교이며 실제 서귀포시 분석 성공으로 표시하지 않았다. 실제 비교 후보 부재는 별도 마지막 사례다. CASE3는 현황 수량을 수요·처리용량으로 바꾸지 않고 부족 확정을 거절한다. CASE4는 없는 유형 컬럼 분석을 실행하지 않고 사용 가능한 지역 컬럼으로 제한한다. CASE5는 잘못된 페이지 값만 한 번 수정하며 지역·데이터·지표를 임의 수정하지 않는다. CASE6는 계산 없이 미지원 이유·가능한 후속 분석을 안내한다.

실제 엔진을 반복 실행하며 행수·원본 해시·도구 상태를 관찰하는 실행 구조이지 질문마다 저장한 통계를 반환하는 챗봇은 아니다. 다만 현재 오프라인 해석기는 제한 어휘 기반이고 일반 자연어 이해 능력은 검증하지 않았다. 허용 도구·계약·정책 경계는 Provider와 별도로 서버 코드가 적용한다.

## 5. Fake Provider 검증

FakeProvider는 스크립트로 도구 제안·오류·반복·시간초과를 재현한다. RuleProvider는 별도의 오프라인 기준 계획기다. ResponsesProvider의 실제 wire 형식은 메모리 transport stub으로 function_call1개 파싱과 catalogue→aggregate→finish 전체3회 루프를 확인했다. 이3회는 HTTP/유료 호출이 아니다.

모든 모델 설명·임의 숫자를 신뢰하지 않는다. finish의 주장은 검증된 반환 객체의 허용 경로와 값에 정확히 일치해야 한다. 최종 답변 수치는 도구에서 추출한 사실만 사용한다. 동일 오프라인 질문·계획을 재실행한 수치 및 Trace SHA-256은 일치했다(`artifacts/replay.json`). 실제 LLM의 동일 계획·숫자 재현이나 자연어 성능을 보장하는 결과가 아니다.

## 6. 실제 LLM 미완료 사항과 제한

표준 urllib로 OpenAI Responses function_call 형식을 사용하는 최소 Provider Adapter를 설계·구현했다. 구조 형식은 [OpenAI 공식 Function calling 문서](https://developers.openai.com/api/docs/guides/function-calling)를 참고했다. 실제 모델·계정·인증·공급자 서버와의 호환성·성능·청구는 확인하지 않았다.

기본 live_approved/export_approved=false, 총 예산0이다. 별도 유료 호출 및 질문·메타데이터 외부 전송 승인 없이 실제 transport를 호출하지 않는다. 키는 승인된 실행에서 환경변수로만 읽고 로그·본문에 기록하지 않는다. 호출수·입력 바이트·출력 토큰·단가 확인·예산 예약·호출 시간·리다이렉트·응답 크기 제한을 적용한다. 예약 비용은 바이트 기반 보수적 추정이며 실제 청구액의 정확한 증명은 아니다. 스모크 전 공급자 측 계정 예산도 별도 확인해야 한다.

기본 실행 제한은8단계·도구6시도·재시도1회·호출3초·전체15초다. 페이지 오류 외 자동 재시도는 하지 않는다. 시간 제한은 호출자 대기를 제한하는 daemon thread 방식이며 이미 시작된 Python 작업의 강제 종료·CPU/메모리 격리는 미구현이다. 실제 모델 스모크, 자유로운 한국어 질문 범위 확대, 다른 환경 검증도 후속 과제다. 비전문가용 최종 UI·배포·예측·부족/위험/사각지대·최적 경로·실시간 기능은 이번 범위가 아니다.

## 7. Playbook 활용과 보존

Playbook DataContract·profile_frame·validate_contract·finite_report는 Phase 1-P.1 보조 검산에만 읽기 전용으로 활용했다. Agent 런타임은 이를 요구하지 않는다. 기존 공통 코드를 전체 복사하거나 수정하지 않았다. Playbook 경로·의존성 부재 시 핵심46항목만 검산하고 보조4개는 SKIP이다.

이번 시작 기준 Phase 0 일반 파일185개(기존 감사175개+Antigravity 감사10개), Playbook262개 해시가 일치한다. 기존 Phase 1-P 역사 보고서·색인·증거는 유지했고 수정된 기존 파일은 허가된 소스3개와 신규 회귀 테스트뿐이다. `artifacts/preservation.json`과 `../phase1p1/artifacts/baseline.json`을 따른다.

## 8. 독립 감사 요청과 생성 파일

Phase 1-P.1 요청서는 `../phase1p1/ANTIGRAVITY_REVIEW_REQUEST.md`, Phase 2-P 요청서는 `ANTIGRAVITY_REVIEW_REQUEST.md`다. 두 대상 모두 PENDING_REVIEW다. 기존 Antigravity 감사 원문은 그대로 보존했으며 자동 CLI 호출0회다.

신규 핵심 코드는 contracts.py, interpreter.py, tools.py, providers.py, validation.py, runtime.py, factory.py, examples.py다. 실행기는 run_agent.py, 증거 생성기는 generate_evidence.py, 보고 생성기는 write_completion.py다. TOOL_SCHEMAS.json·실행 계약·매뉴얼·tests·가상 fixture·Trace·XML·상태를 작성했다. 모든 대상 파일·크기·해시는 `artifacts/FILE_INDEX.json`을 따른다. 기존 phase1p 중 수정 대상4개(소스3+신규 테스트)도 이번 색인에 포함한다.

## 9. 데이터 승인 상태

공식 출처 정상 취득·원본 파싱과 대회 필수 적용은 분리한다. 제주시20251224 파일의 대회 적용은 UNKNOWN이며 공식 게이트는 **NO_GO**다. 1294행·15컬럼·등록일2025-12-24와 원본 해시는 기존 manifest에 묶여 있고 실제 계산은 읽기 전용 스냅샷에 대해 수행했다. 현장 관측일·고유시설 수·현재 운영을 보장하지 않는다.

raw 승격·원본 변경·공식 승인 PASS·외부 데이터 업로드·유료 API·Git push·대회 제출·인증 변경은 수행하지 않았다. Phase 2-P 완료는 대회 정식 GO가 아니다.

## 10. 다음 Phase 권고

수동 Antigravity 코드·Agent 동작 감사를 먼저 수행하고 지적 사항을 반영하는 것이 다음 단계다. 실제 LLM 스모크는 별도 사용자 승인과 모델·키·단가·예산·외부 전송 범위가 확인된 뒤에만 진행한다. 승인 대기 중에는 제한된 프로토타입 검증만 이어갈 수 있다. 공식 데이터 D 게이트는 적용 근거가 도착할 때 별도로 재평가하며 자동 GO 전환·새 Phase 자동 시작을 하지 않는다.
