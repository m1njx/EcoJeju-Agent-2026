# 실행한 검사 및 미실행 범위

| 실행 | PASS | FAIL | ERROR | SKIP |
| --- | ---: | ---: | ---: | ---: |
| 신규 전용 원장·Live HTTP 경계 Mock 단위 | 34 | 0 | 0 | 0 |
| 동일 신규 python -O 반복 | 34 | 0 | 0 | 0 |
| 기존 선택 활성 회귀 | 248 | 0 | 0 | 0 |

실제 명령은 프로젝트 루트에서 다음과 같고, 각 실행기는 비밀 없는 allowlist 환경·외부 통신/기존 원장/키 파일 차단 guard를 적용한다.

```sh
python3 -B phase6/local_interactive_live/tools/run_tests.py unit
python3 -B phase6/local_interactive_live/tools/run_tests.py optimized
python3 -B phase6/local_interactive_live/tools/run_tests.py regression
python3 -B phase6/local_interactive_live/tools/browser_check.py
```

신규 검사는 미승인→로더 도달 전 차단, 범위 hash 불일치, 승인 재사용, 질문5개, 요청당/질문당/전체 호출 한도, 비용·예약 토큰 상한, 중복 요청/응답, 만료·손상·원장 누락, 실패·프로세스 종료 후 재시도 금지, 두 프로세스 동시 begin 경쟁1회, HTTP 경계를 모의한5개 실제 엔진 질문, Auth/RateLimit/Timeout/모델 오류 후 HALTED, Mock 승인 미소비를 확인한다. 테스트용 LIVE 표시의 HTTP는 명확하게 모의한 단위 경계이며 실제 Live 증거 파일로 사용하지 않는다.

기존 선택248개는 RC5.4 활성UI57+안정화39+production통합57+기존 Live통합55+이전 로컬 Flag40이다. 저장소 전체 역사적 회귀 수천 개를 재실행한 것으로 주장하지 않는다. 과거 Legacy/UI/UUID/승인시점/QA 자기참조 실패 이력은 수정하지 않았다. -O 반복은 같은 신규 테스트의 재실행이며 별도 신규 개수로 합산하지 않는다. pytest assert rewrite 경고가 있으므로 모든 코드의 최적화 안전성 증명으로 확대하지 않는다.

## 실제 Chrome

1440×900와375×812에서 승인 없는 LIVE 거절2건, Mock5질문씩10건 총12개 검사 PASS. HTTP/페이지 오류·수평 오버플로 검사와 Source/Metric/Finish 연결·데이터 Oracle·원문 Trace·실제5종 다운로드50개를 검사했다. 1294행, 서귀포388, 센터116=108+8, 인구43/483966·178151, 비교LIMITED를 대조했다. 실제 키·유료 API는 사용하지 않았다. 다운로드는 `evidence/downloads`, 렌더링은 `screenshots`에 있다. 기존 Streamlit sidebar 색상 warn을 이번에 해결했다고 주장하지 않는다.

## 초기 실패와 수정 과정

- 최초 신규 단위25PASS/3FAIL: 신규 테스트의 B Metric ID를 실제 B_BY_REGION으로 바로잡았고, 축약2문구가 기존 계약상 UNSUPPORTED임을 확인했다. 원본 테스트는 변경하지 않고, 새 테스트에 미지원 유지와 지원되는 명확한 변형2개를 함께 추가했다. 이후 API실패4건을 추가해 최종34개다. 초기 로그/JUnit은 attempt1으로 보존했다.
- 최초 기존 회귀193PASS/55ERROR: 기존 Live fixture는 부모 환경에 API-key 변수 자체가 없어야 한다. 잘못된 초기 실행기가 이 전제를 충족하지 못했다. 값은 조회하지 않았고 비밀 패턴 검출0건이었다. 환경 repr 문맥은 로그/JUnit에서 제거해 보존했으며, 새 allowlist runner로 기존 기대값 변경 없이248개를 재실행했다.
- 브라우저 초기 드라이버는 숨겨진 radio input 직접 check, 구 모바일 토글 선택자, 모드 전환 직후 중복 stale node, legacy plan의 metric_id 누락 및 병렬 Source CSV 표현을 잘못 가정해 중단됐다. 실제 DOM과 기존 export 스키마를 확인해 가시 label·실제 토글 클릭·안정화 대기·기존 Source 표현의 정확한 대조로 수정했다. 최초 로그들을 보존했다. 이 실패를 실제 Agent 결함이나 실제 Live 실패로 분류하지 않는다.

## 미실행

실제 GPT/무료 인증API·Safari 자체 DOM·모바일 실기기·Windows·독립 보안 QA·새 제출 패키지 제작은 미실행이다. 이번 인터페이스의 실제 Live 및 독립 QA는 PENDING이다.
