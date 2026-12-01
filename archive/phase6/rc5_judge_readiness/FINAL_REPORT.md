# RC5.2 심사 실행 준비 조사 결과

**허용된 조사·오프라인 재현·평가 계획 작성은 완료했다. 실제 심사 준비는 NOT_READY다.** Windows 환경이 없고 현재 RC5는 오프라인 전용이며, 신규 다중 Live 연결·평가 전용 승인 계약은 준비되지 않았다. 기능 개발이나 새 RC 제작으로 이 차이를 숨기지 않았다.

## 확인한 결과

| 구분 | 이번 결과 |
|---|---|
| 센터 공식 안내 | 현재 게시판에서 Windows11(version26H2), 추가설치·외부LLM 이용 안내, 서명 없는 확장 제한/운영자 허용 등록 재확인 |
| Windows 실제 실행 | **WINDOWS_RUNTIME_NOT_VERIFIED**. 이용 가능한 Windows 실행기/VM을 찾지 못함 |
| 정적 호환성 | 배포 Python37파일 AST,36의존성,9native배포판/132현재macOS binary파일 감사 |
| Windows wheel | 해당9종의 고정버전 x64 공개 wheel 확인. Windows 설치/import는 미수행 |
| Windows 추가 의존성 | colorama/watchdog가 조건부 추가. 기존macOS36pin은 Windows 완전 closure가 아님 |
| 호환성 위험 | os.open의O_BINARY 부재·POSIX chmod와Windows ACL차이·reparse 검증 동등성 미확인. 원본 패치 없음 |
| 현재 오프라인 재현 | 기존54/54, 같은54개-O반복54/54, 질문10개 실행 및5종 파일 각각50개 |
| Oracle | 제주시1294/26·한림70/빈칸1·서귀포388/17·센터116=108+8·인구43/483966/178151 재계산 일치 |
| 현재Live 경로 | RC5는 명시적으로 외부통신 차단. 후보next/name·args/result_id와 기존propose/tool·arguments/claims의 연결 없음 |
| Live 계획 | A~G별 Source/Metric/Oracle/상태·도구·호출·비용·중단 조건 작성. 현재 canonical의 고정5case 승인과 구분 |
| 평가 전용키 | 분리 프로젝트·최소권한·환경/secret전달·비용/만료·폐기 계획만. 실제 키작업/API인증0 |
| 과거LINK 원문 | 기존 사용자 전달5항목·한정GO 보존. 이번에도 동일 원문URL/ID/답변일 미확인 |

## 실행 가능한 범위와 막힌 범위

오프라인 심사는 기존 외부 검사기·신뢰한anchor와 `--multi-source` 안내로4종의 검증 분석을 체험할 수 있다. 기본false를 바꾸지 않고 첫 데모 명령만 MODE B로 명확히 제시했다. 키가 필요하지 않다. Windows 명령은 코드기반 검증 절차로 정리했지만 실제 성공을 보증하지 않는다.

현재 RC5에서 실제 LLM Tool Calling을 시연하는 것은 설정 변경만으로 충분하지 않다. 기존 ResponsesProvider 클래스나 과거 Live08의13콜 성공을 현재ZIP의 기능으로 확대하지 않는다. 신규 다중 Runtime 어댑터·평가범위/원장·심사용 전달 경로에 별도 검토가 필요하다. 이번 작업은 코드 추가 없이 해당 공백을 확정했고, 없는 Live CLI 명령이나 새 승인 ID를 만들어 실행하지 않았다.

전체 심사 실행 확정을 위해서는 센터의 특정 의존성 허용 등록·PyPI/HTTPS 조건, Windows의 실제 검증, 별도 심사용 Live 경로/평가키 승인, 보안 독립QA가 남는다. 외부 검사기가 ZIP밖에 있는 현 구조의 전달/배치 방법도 운영자와 확인해야 한다. 관련 질문은 ORGANIZER_QUESTION_DRAFT.md에 있으며 자동 게시하지 않았다.

## 실제 수행과 미수행

실행명령·wall/CPU·자식RSS·출력해시는 evidence/runtime_probe.json에 있다. 출력은 신규 scratch에만 작성했고 기존 RC5의 원본·ZIP·PDF·Manifest·venv를 덮어쓰지 않았다. 새 원본 Oracle는 표준라이브러리로 ZIP의 고정 파일을 읽어 계산했다. 추가50파일은 CLI 수출 결과이며 이번 새 브라우저 다운로드 시험이라고 부르지 않는다.

기존1818건 전체 회귀·새 최초설치·브라우저5해상도·Windows·실기기/IME·독립 보안·무료인증/Live API는 이번에 수행하지 않았다. 과거 회귀42FAIL·역사적4FAIL/QA자기참조 분류와 이전브라우저 결과는 이력으로 보존하고 신규검사 결과에 섞지 않는다. 이번 오프라인54개에는 기존Mock5문항/7지표/신뢰·다운로드 계약 검증이 포함되지만 독립 보안 감사 대체가 아니다.

## 보존·상태·인계

BLK-01/03 범위 제한 RESOLVED, BLK-02/04 INTERNAL_QUALITY_GATE, BLK-05/06 REQUIRES_EVIDENCE 유지. SECURITY_QA_PENDING, 신규다중Live PENDING, 이번 조사 독립PENDING_REVIEW, 제출NOT_READY다. 공식 공개자료를 다시 일률적 사전승인 대상으로 돌리지 않았다.

실제 LLM/공공데이터 API0, 키/.env.local 열람0, 운영원장 수정0, Git push/배포/제출0. 원본전후 해시는 evidence/originals_after.json, 자체 산출물 검증은 evidence/deliverable_validation.json에 있다. 새로운RC나 실행ZIP은 만들지 않았다.

모든 산출물은 `phase6/rc5_judge_readiness/`. 주요 안내는 [Windows 매트릭스](WINDOWS_COMPATIBILITY_MATRIX.md), [두 실행모드](OFFLINE_VS_LIVE_EXECUTION.md), [7시나리오 Live 계획](LIVE_SMOKE_TEST_PLAN.md), [평가키 계획](EVALUATION_API_KEY_PLAN.md), [Gemini 인계](GEMINI_QA_HANDOFF.md)다.
## 최종 보존 및 출력 대조 수치

보호 내용 파일 87,656개 및 비밀 가능 파일의 metadata 전후 비교에서 변경·추가·누락0을 확인했다. 새50개 수출파일의 Oracle/Source/Metric/상태/질문/참조 연결 등 146조건을 일반·python -O에서 확인했다. 각 실행 결과를 기존 전체 회귀 수에 더하지 않았다. 산출물15조건도 통과했으며 Windows/Live/독립 보안은 여전히 미검증이다.
