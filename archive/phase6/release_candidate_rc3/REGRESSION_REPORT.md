# RC3 기능 회귀 및 범위

| 집합 | 이번 실제 결과 |
| --- | --- |
| 새 무결성 고유 검사 | 60/60 PASS |
| 같은 무결성 -O 반복 | 60/60 PASS |
| 실제 ZIP 추출본 기능/Mock | 54/54 PASS |
| 같은 기능/Mock -O 반복 | 54/54 PASS |
| 원본 Engine/Agent 핵심 | 112/112 PASS, ERROR0/SKIP0 |
| 실제 브라우저 | 16화면·12분석·60파일 PASS |

추출본 기능54개는 새 공통 검사기를 거쳐 비공개 검증 사본에서 실행했다. 제주시1294행/26지역·한림70행/단지명 빈칸1행, 후보7개 지표 전체 값과 원본 csv/Counter oracle, Source/Metric/지역/CallID/Finish·단위·CSV·미지원/LIMITED·5종 내보내기·임시 SQLite 재사용 방어·호출 가드를 포함한다. 패키지 기능 검사 한 실행의 Fake HTTP13회·Mock5문항은 실제 LLM 성공이 아니다. 일반/-O 반복의 호출 수를 한 번의 실제 Live 사용량으로 집계하지 않는다. 실제 외부 API는0회다.

```sh
python3 -I -B phase6/release_candidate_rc3/tools/run_release_verification.py
python3 -I -B phase6/release_candidate_rc3/tools/run_source_core.py
python3 -I -B phase6/release_candidate_rc3/tools/run_browser.py
```

기존112개 핵심의 첫 실행은108 PASS/4 FAIL이었다. 과거 Provider 테스트가 ECOJEJU_LLM_API_KEY 합성 변수를 사용하는데 현행 Provider가 OPENAI_API_KEY만 받는 계약 차이였다. 이전 RC2 기준 실행과 같은 기존 legacy_key_bridge·legacy_approval_fixture·명시 Registry context를 적용해112 PASS를 확인했다. 브리지는 합성 fixture만 옮기고 실제 HTTP를 거절하며 운영 fallback이 아니다. 원본 코드/기대값은 바꾸지 않았고 core_initial.*에 최초 결과를 보존했다. 같은112개를 추가 고유 집합으로 더하지 않는다.

브라우저 드라이버 첫 실행은 기존 runtime venv에 QA용 Playwright가 없어 시작 전에 실패했다. 설치/API 호출 없이 기존 개발 Python의 Playwright를 사용해 검증했다. 서버는 계속 RC2 runtime venv였으며 이 차이를 clean-install 성공으로 표시하지 않는다. 최초 로그는 browser_driver_initial_missing_dependency.log다.

## 보존하는 기존 전체 회귀 이력

이번 전체1818개 재실행은 미수행이다. RC2 독립 QA의1813 PASS/5 FAIL과 MAIN의1814 PASS/4 FAIL은 역사적 결과로 보존한다. 이번112/54/60개로 전체 회귀 PASS를 주장하지 않는다.

| 과거 실패 | 분류 |
| --- | --- |
| test_issue_001_regression_hole_with_cleanhouse_keyword | 과거 면적 오답 기대. 현행 안전한 UNSUPPORTED와 차이 |
| test_canonical_unknown_id_blocks_before_provider | 승인08이 아직 미등록이라는 과거 시점 기대. 이미 소비 상태로 차단 |
| test_15_operating_ledger_readonly_state | 7개 승인 기대와8개 소비 사실의 시점 차이 |
| test_export_bytes_unchanged_by_design | 별도 실행 ID가 포함된 export의 전체 bytes 동일성 가정 |
| test_oracle_without_playbook | QA가 phase0 보호 집합 안에 자신의 출력을 생성한 자기참조 문제. Legacy와 분리 |

기존375px 관찰·네이티브 Toolbar/Popover/포커스·Source 탐색 설명 Minor는 해결했다고 주장하지 않는다. 이번 UI 표본은1440/390px·신선한 질문 세션뿐이다. 신규 다중 데이터 Live·Antigravity 교차 검증·새 RC3 독립 QA는 PENDING이다.
