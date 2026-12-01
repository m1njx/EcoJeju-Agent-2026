# 근본 원인 및 실행 경로

## 수정 전 실제 재현

`AGENTS.md` 확인 후 실행 PID·포트·명령·cwd만 조사했다. 프로세스 환경 전체, API 키, `.env.local`은 조회하지 않았다. 8501 PID 73926과 8599 PID 78697은 모두 현재 프로젝트의 `phase3p/app.py`였다. 8599의 새 Chrome 컨텍스트에서도 사용자 원문은 DATA_UNAVAILABLE였고 다중 Source 탐색 UI가 없었다. 증거: `evidence/before_browser.json`, `before_existing_8599.txt`, `screenshots/before_existing_8599.png`.

## 공통 원인

1. 기존 `service_router.multi_source_enabled()`는 표준 `ECOJEJU_MULTI_SOURCE_ENABLED` 한 개만 조회했다. 사용자 명령은 별칭 `ECOJEJU_ENABLE_MULTI_SOURCE`였으므로 코드상 활성화되지 않았다.
2. 디스크 수정 뒤에도 기존 PID의 새 브라우저 세션은 새 진단 UI 없이 이전 코드를 제공했다. Safari의 특정 Session State만의 문제는 아니다. 기존 프로세스의 모듈 갱신 미반영은 관측했지만 당시 watcher 설정이나 원시 환경값은 조사하지 않았으므로 단정하지 않는다.
3. 환경변수 별도 줄 대입은 `export`되지 않으면 자식 프로세스에 전달되지 않을 수 있다. 사용자의 실제 셸 export 여부는 미확인이다. 최종 안내는 한 줄 앞접두 환경 설정으로 이 모호성을 제거한다.

## 전체 전달 경로

`phase3p/app.py` → `phase3p/design/view.py` → `service_router.multi_source_enabled()` → OFFLINE이면 `multi_service.run_analysis()` 또는 기존 `service.run_analysis()`, MOCK_LIVE이면 `provider_runtime.run_selected()` → 검증된 후보 Runtime/Source/Metric → 완료 결과 → 표시층 및 기존 exports.

단일 OFF 경로에서는 서귀포 미등록이 DATA_UNAVAILABLE인 것이 안전한 정상 동작이다. 이 상태를 임의 COMPLETED로 바꾸지 않았다. Flag가 ON일 때 기존 다중 Registry·계산 경로가 선택되도록 연결만 수정했다. 질문 원문·Metric·Source·Result/Finish 검증과 5종 다운로드의 기존 계약은 그대로 사용한다.

## 세션·캐시·Source 안내

표시층은 기존 `active_provider_mode`, `active_multi_mode`와 현재 설정을 대조해 모드가 바뀌면 과거 결과를 지우는 로직이 있었다. Flag 조회 함수에 캐시가 없고 서비스 호출마다 유효 설정을 읽는다. 신규 테스트로 OFF→ON→표준 false 전환 후 같은 질문의 상태 변화를 검증했다.

초기 미분석 Source/preview가 제주시인 것은 기존 기본 탐색 상태다. 분석 뒤 실제 출처는 결과에 연결된다. 탐색 Source와 실제 질문 Source가 다를 때 기존 안내 배너가 표시되는 것도 Chrome에서 확인했다. `고정 원본 CSV 1종 GO`는 데이터 승인 범위를 의미하며 실행 모드 수가 아니다. 이를 보존하면서 별도 `질문 분석 범위`를 추가했다.

## 복구

8599 기존 서버만 종료하고 최신 코드/표준 true/OFFLINE으로 PID 91689를 시작했다. 초기 포트 검사에서 종료 후 TIME_WAIT를 사용 중으로 잘못 판단한 시도는 중단됐고, listener 부재 확인 및 SO_REUSEADDR 검사 후 정상 시작했다. 이 과정에서 실제 API는 호출하지 않았다. 8501은 그대로 뒀다.

복구한 8599의 실제 진단·원문 분석·5종 다운로드는 `restarted_8599.json`, `after_existing_8599.json`, `repaired_8599_result.json` 및 screenshot에 연결된다. 기존 PID의 환경은 역추정하지 않고 재기동 후 명시적 유효 설정만 확인했다.
