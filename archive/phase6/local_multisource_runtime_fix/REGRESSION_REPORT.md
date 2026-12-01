# 자체 회귀 실행 보고

## 실제 결과

| 실행 | tests | PASS | FAIL | ERROR | SKIP |
| --- | ---: | ---: | ---: | ---: | ---: |
| 신규 test_runtime_flag.py | 40 | 40 | 0 | 0 | 0 |
| 기존 선택 활성 회귀 | 153 | 153 | 0 | 0 | 0 |
| 신규 동일 테스트 python -O 반복 | 40 | 40 | 0 | 0 | 0 |

JUnit: `evidence/new_tests.xml`(28.542초), `regression.xml`(309.697초), `new_tests_optimized.xml`(41.840초). 로그도 같은 evidence 폴더에 보존했다. 최적화 반복은 같은 40개다. pytest assert rewriting이 활성인 최적화 실행이며 모든 파이썬 코드의 assert 독립성 증명으로 확대하지 않는다.

## 실행 범위와 재현 명령

프로젝트 루트에서 실행한다. 테스트 환경에서는 `server_guard/sitecustomize.py`를 PYTHONPATH에 먼저 넣어 외부 통신·비밀 파일·실제 승인 원장 접근을 차단했다. 서버도 PATH/HOME/locale 등 허용된 비밀 없는 최소 환경만 상속했다.

```sh
PYTHONPATH="$PWD/phase6/local_multisource_runtime_fix/server_guard:$PWD" PYTHONDONTWRITEBYTECODE=1 ECOJEJU_AGENT_PROVIDER=OFFLINE python3 -B -m pytest -q phase6/local_multisource_runtime_fix/tests --junitxml=phase6/local_multisource_runtime_fix/evidence/new_tests.xml
```

```sh
PYTHONPATH="$PWD/phase6/local_multisource_runtime_fix/server_guard:$PWD" PYTHONDONTWRITEBYTECODE=1 ECOJEJU_AGENT_PROVIDER=OFFLINE python3 -B -m pytest -q phase6/rc5_4_pre_live_stabilization/tests/test_contracts.py phase6/rc5_4_pre_live_stabilization/tests/test_display_apptest.py phase6/rc5_4_pre_live_stabilization/tests/test_editor_apptest.py phase6/rc5_4_pre_live_stabilization/tests/test_rc4_contract.py phase6/rc5_4_pre_live_stabilization/tests/test_stabilization.py phase5_data_expansion/production_integration_v2/tests --junitxml=phase6/local_multisource_runtime_fix/evidence/regression.xml
```

```sh
PYTHONPATH="$PWD/phase6/local_multisource_runtime_fix/server_guard:$PWD" PYTHONDONTWRITEBYTECODE=1 ECOJEJU_AGENT_PROVIDER=OFFLINE python3 -O -B -m pytest -q phase6/local_multisource_runtime_fix/tests --junitxml=phase6/local_multisource_runtime_fix/evidence/new_tests_optimized.xml
```

기존 선택 회귀는 현행 UI 57개, RC5.4 안정화 39개, production 통합 57개로 총 153개다.

## 신규 검증 목적

두 변수의 true/false/공백/대소문자/1/on/yes/빈값, 기본 OFF, 표준 우선, 임의 환경값 비노출, 네 Source 로딩, OFF→별칭 ON→표준 false 동적 라우팅, OFFLINE/MOCK_LIVE 각 6개 실제 데이터 질문, 기존 OFF 안전 거절을 검사했다. `Trace.original_question`, Metric/Source binding, Mock Provider 식별, 기존 5종 export 구성도 검사했다.

실제 Chrome은 31개 시나리오/155개 다운로드, 복구한 8599 추가5개를 검사했다. 세부는 BROWSER_E2E_REPORT에 분리했다. 서비스 Mock 통과를 실제 LLM Live 성공으로 기록하지 않는다.

## 미실행 및 실패 이력

저장소 전체의 역사적 테스트 수천 개는 이번 최소 Flag 수정에서 재실행하지 않았다. 이전 보고의 Legacy 기대값·운영 승인 시점·UUID·과거 UI 구조·자기참조 출력 실패를 제거하거나 기대값 변경으로 PASS 처리하지 않았다. 기존 QA 원본도 수정하지 않았다. 따라서 이 결과는 선택한 활성 회귀 PASS이며 저장소 전체 PASS가 아니다.

최초 신규 브라우저 드라이버는 기존 OFF 문법 지원을 잘못 가정하여 실패했다. 해당 실행 로그를 보존했고 기존 지원 질문 검증을 추가했다. 최종31개와 최초 실패를 구분한다. 이번 수정 후 확인된 신규 기능 회귀는 없다. 기존 OFF `전체` 표현 거절과 테마 경고는 남아 있다.
