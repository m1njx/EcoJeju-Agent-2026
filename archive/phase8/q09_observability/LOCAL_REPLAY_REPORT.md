# 로컬 재생 결과

B.2.3을 배포 검증기로 확인하고 임시 진단 사본을 검증한 뒤 실행했다. 아래는 저장된 모의 전송과 고장 주입 결과다. 과거 Q09의 GPT 응답 원본은 보존되지 않아 해당 응답의 재생은 할 수 없었다.

| 검증 묶음 | 결과 | 확인 내용 |
| --- | --- | --- |
| T1~T5 | 5 PASS | Q09 단독, Q08→Q09, 역순, 반복, Q09→인구. Q08 3,753개·26지역, Q09 2,603개·26지역, 제주 인구 43행을 기존 공개 원본 및 CSV·카드·Trace와 대조 |
| T6~T9 | 4 PASS | 실패 세션 재실행 차단과 분리된 합성 세션 복구, 정상 완료, 잘못된 완료 스키마, 누락된 호출 ID |
| 추가 경계 대조 | 2 PASS | 검증되지 않은 결과 참조와 네 번째 요청 시도의 실패 코드 분리 |
| 미승인 실행 | 1 PASS | `SESSION_BEGIN`에서 `PREVIEW_APPROVAL_REQUIRED`, 전송 예약 0건 |
| 화면 및 상태 | 5 PASS | Streamlit AppTest 제품 화면에서 Q09 KPI·다운로드 5개, 렌더링 예외, 다운로드 예외, 게시 전 검증 예외, HALTED 세션의 재진입 차단 |
| 지연과 승인 경계 | 15 PASS | 빠름·기존 3초 전후·현행 제한 초과, 응답 없음, 소켓 읽기, 뒤늦은 본문, 예외, 만료, 취소, 다른 세션, 연속 전환, 중복 예약, 비용 상한 |
| 저널 활성화 | PASS | 기본 비활성, 잘못된 경로 차단, 중복 활성화 시 동일 저널 유지, 파일 모드 0600 |
| 정식 검증기 | 2 PASS | 사본 파일 집합 115개를 일반·`python -O`에서 검증, 프로젝트 코드 선행 import 없음 |

실패 신호는 다음처럼 구분됐다. 제품 오류에 자체 진단 코드가 있는 경우 해당 값을 그대로 기록했다.

| 로컬 주입 | 관측 경계 | 코드 및 클래스 |
| --- | --- | --- |
| 완료 인자 타입 오류 | `COMPLETION_RESPONSE_SCHEMA` | `SCHEMA_TYPE` · `AgentError` |
| 호출 ID 필드 누락 | `TOOL_CALL_ID_LINK` | `PROVIDER_CALL_ID_MISSING` · `AgentError` |
| 검증되지 않은 완료 참조 | `COMPLETION_RESPONSE_SCHEMA` | `UNSUPPORTED_CLAIM` · `AgentError` |
| 네 번째 요청 시도 | `PROVIDER_REQUEST` | `PROVIDER_CALL_LIMIT` · `AgentError` |
| 정지 세션 재실행 | `SESSION_BEGIN` | `PREVIEW_SESSION_STOPPED` · `PreviewError` |
| 화면 렌더링/게시 전 검증 예외 | `RESULT_FIRST_RENDER` | `RESULT_FIRST_RENDER_EXCEPTION` · `RuntimeError` |
| 파일 생성 예외 | `DOWNLOAD_GENERATION` | `DOWNLOAD_GENERATION_EXCEPTION` · `RuntimeError` |
| 응답 제한과 승인 만료 | `HTTP_RESPONSE` | `PROVIDER_DEADLINE_EXCEEDED` / `PREVIEW_APPROVAL_EXPIRED` · `AgentError` |
| 명시 취소 | `RUN_FINAL` | `PREVIEW_EXECUTION_CANCELLED` · `KeyboardInterrupt` |

저널의 20개 단계, 실패 스택의 정제, Span 연결, 질문별 식별자 격리를 자동 검사했다. 재생 1,658건, 지연 819건, 활성화 2건에서 저널 쓰기 오류와 실제 API 요청은 각각 0건이다. 이 단계의 화면 검사는 Streamlit AppTest이며 새 Chrome 실브라우저 실행은 미수행이다.

실행 명령
```sh
python3 -B phase8/q09_observability/tools/run_diagnostics.py
python3 -B phase8/q09_observability/tools/run_diagnostics.py --timing
python3 -B phase8/q09_observability/tools/run_diagnostics.py --startup
```

기존 B.2.3 청정 설치에서 검증한 Mac 가상환경의 Python을 사용했다. 그 가상환경이 없으면 `--python`으로 동일 배포 의존성을 설치한 독립 venv의 Python 절대 경로를 지정할 수 있다. `--stage-only`는 제품 의존성 없이 파일 검증만 수행한다.

[재생 요약](evidence/replay_summary.json) · [재생 JSONL](evidence/replay_events.jsonl) · [지연 요약](evidence/timing_summary.json) · [지연 JSONL](evidence/timing_events.jsonl) · [활성화 검사](evidence/startup_summary.json)
