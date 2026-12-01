# 실제 회귀 결과와 과거 계약 분리

|실행 묶음|PASS|FAIL|ERROR|SKIP|
|---|---:|---:|---:|---:|
|기존 원본40묶음/1818개|1775|43|0|0|
|활성 MAIN 단위·AppTest·표시 계약|57|0|0|0|
|신규 Provider/Mock/평가 승인|55|0|0|0|
|독립 시작·무해한 fixture·보존|17|0|0|0|
|활성 원래 편집 동작/실제 Chrome|39|0|0|0|
|새 실행 트리 독립 시작/오프라인|54|0|0|0|
|보존 RC5 독립 시작/오프라인 재실행|54|0|0|0|

같은 기능의 반복 실행을 모두 고유 신규 검사로 합산하지 않는다. 별도로 python -O에서 assert에 의존하지 않는51개 명시 조건, 새 실행 사본8개 Mock/40파일, 브라우저26개 조건을 실행했다. 단순 pytest -O에서 assert가 제거된 결과를 검증으로 세지 않았다.

이전 원본은1776 PASS/42 FAIL이었다. 현재는1775 PASS/43 FAIL이며 원본 전체 PASS가 아니다. 기존42개(구 popover37, bar_chart1, 과거 면적·승인 상태·실행ID 등4)를 그대로 보존했다. 추가1개는 `phase3d.polish_v3.tests.test_polish::test_core_and_data_code_matches_before_polish`다. Phase3에서 서비스/Provider 무변경을 요구하던 정적 해시 검사이며 이번 명시적으로 승인된 Live 통합의 service.py/providers.py 수정과 충돌한다. Runtime·Metric·완료·Tool 검증·기존 approval.py 자체는 변경하지 않았고, 이번 시작17개 중 보존 검사가6파일의 현재 SHA를 작업 전과 직접 대조한다. 원본 테스트 기대값은 고치지 않았다. 새로운 사용자 기능 실패로 숨기거나 raw43개를 PASS로 변환하지 않는다.

기존 보호 파일/QA 출력 자기참조 문제는 역사적 기록을 보존했다. 이번 원본 QA는 원본 입력/기대값/보호목록을 그대로 두고 산출물 위치만 새 소유 디렉터리로 지정하는 기존 helper를 재사용했다. 원본 QA 파일은 쓰기 차단했고 보존 해시도 확인했다. 이번40묶음에서 자기참조로 인한 별도 추가 실패는 관측하지 않았다. 제거/skip/xfail로 해결한 것이 아니다.

새 회귀 실행기의 최초 연결에서는 예전 key env를 쓰는 fixture16개와 네트워크/운영 원장 차단 가드를 누락한 fixture2개가 실패했다. 기존의 테스트 호환 plugin·차단 guard를 적용해173/173,250/250을 확인했다. 원본94개 재감사 helper `ledger_worker.py` 복사 누락으로6개 프로세스 검사가 추가 실패한 최초 로그도 보존했다. 동일 helper를 byte-identical로 복사한 뒤93 PASS/기존 상태 실패1이었다. 모델/데이터/승인 제품 코드를 바꿔 기대값에 맞춘 것이 아니다.

활성 Chrome 최초 실행은35 PASS/1 FAIL에서 stop했다. 최초 로컬 미리보기가 Router를 통과하지 않도록 안전하게 분리되면서 fault-injection 관측기의 기존 fail_after(미리보기 포함) 카운트가 달라진 것이다. 테스트 입력/단언을 고치지 않고 테스트 관측기의 fault 주입에만 로컬 미리보기1회를 반영했다. 관측기가 공유 module에 남아 있던 동일 반례 재시도1 FAIL도 보존했다. 자신의 관측 서버를 재기동한 뒤 나머지4개를 통과하여 고유39개 목적을 완료했다. 결과 집합은 `evidence/browser_migration_coverage.json`에 있다. 이전 실패 증거는 별도로 남겼다.

상세 원본40묶음 명령·각 XML·실패 ID와 이전 차이는 `evidence/full_regression.json` 및 *_run.json이다. 기존 RC5의 데이터/권리/보안 판정을 이번 자체 검사로 상향하지 않는다.

실행 명령(root):
- `python3 -B phase6/rc5_3_live_windows_integration/tools/run_tests.py new` (및 active/startup/engine/multi)
- `python3 -I -B phase6/rc5_3_live_windows_integration/tools/run_offline_suites.py run_regression.py regression`
- 같은 wrapper로 `run_remaining.py`, `tools/run_current_source_suites.py`
- `python3 -B phase6/rc5_3_live_windows_integration/tools/run_verified.py verify` / mock / original
- `python3 -I -O -B phase6/rc5_3_live_windows_integration/tools/optimized_contract.py` (키 없는 allowlist 환경)
- 도구별 시작/브라우저 명령은 GEMINI_QA_HANDOFF.md 참조
