# RC4 회귀 계약의 명시적 이관

원본 전체1818건 실제 재실행:1776 PASS/42 FAIL/0 ERROR/0 SKIP. 현행 계약 커버리지1818/1818 PASS(원래1776 통과+명시적42개 이관). 이관 UI37+차트1+과거4 전부 PASS. 새 AppTest8/8 PASS 및 실제 Chrome 대응 닫힘2/2 PASS. 소유 테스트 묶음56/56, 한글 진단표1/1 PASS. python -O 명시 검사13개 PASS. 반복 테스트·같은 목적을 신규로 이중 합산하지 않는다.

기존 MAIN 테스트·Phase0 QA·RC4 테스트 원본을 수정하지 않았다. 수정 전 재현 XML/log는 evidence/before에 있고, 새 MAIN 소유 경로 migrated_tests/test_browser_migration.py 및 tests/test_contracts.py에 후속 계약을 작성했다. 원래42개 테스트별 파일·행·파라미터·본문·모든 assert 및 새 분기/단언은 MIGRATION_MAP.json에1:1로 남겼다.

37개 편집 테스트는 popover 내부 위젯이 항상 존재한다는 가정을 지우고, 실제 초기 예시/결과 후 명시적 dialog 열기·입력·제출·취소·추천·에러 복구로 이관했다. 스크린샷만 확인하지 않고 실제 서비스 호출 횟수, 결과·분모·조건·완료 증거·동일 실행의5종 HTTP bytes를 대조한다. 초안/취소 호출0, 제출1회·재질문·재추천1회를 확인했다. 잘못된 Source로 강제/과거 결과 재사용을 허용하지 않는다.

차트1건은 st.bar_chart를 monkeypatch하던 소비자를 실제 st.altair_chart 스펙·dataset으로 이관했다. 상위8행의 실제 지역/수치·수평축 의미·직접 값 text layer·전체26행·분모1294를 그대로 단언한다. 인구43행/직접 라벨도 별도 검사한다.

현행1818 집계는 원본 결과를 수정한 수치가 아니다. 전체 원본1818 실제 실행의42 FAIL을 그대로 두고, 원래1776 PASS + 개별적으로 대응한42개 대체 검증으로 같은1818개 검증 목적을 커버했다. canonical_regression.py는 실패 집합이 사전 매핑42개와 정확히 같고, 모든 대체 JUnit이 PASS일 때만 통과한다. 예상 밖 FAIL/ERROR/SKIP는 즉시 실패다. 테스트 삭제/skip/xfail/무조건PASS 없음.

브라우저용 테스트 관측기 tools/instrumented_app.py는 실제 phase3p/app.py를 runpy로 실행하고 실제 Router/엔진을 호출한다. 격리 환경에서 호출/결과/검증/5종 파일 SHA 및 UI 상태만 MAIN 소유 evidence에 기록하며, 원본 앱/데이터/결과를 대체하지 않는다. 예외 검사에만 원래 테스트의 더미 오류를 주입한다. 이 관측기 없는 실제 MAIN도 별도62화면/170파일로 검증했다. pytest의 대형 결과 repr를 피하기 위해 새 브라우저 단언은 require(condition,명시 메시지)를 사용한다. false이면 예외이며 -O에서도 제거되지 않는다.

재현: python3 -I -B phase6/rc4_1_stabilization/tools/run_migration_browser.py; tools/run_new_unit.py; tools/canonical_regression.py. 원본40개 suite의 명령·결과는 copied run_regression.py/run_remaining.py 및 tools/run_current_source_suites.py 로그로 재현한다.
