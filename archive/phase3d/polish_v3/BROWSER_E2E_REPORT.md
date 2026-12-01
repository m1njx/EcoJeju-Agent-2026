# 실제 브라우저 E2E

실행기: serve_offline.py는 현재 phase3p/app.py를 cwd=phase3p,loopback8563에서 실행한다. --slow-fixture8564는 실제 계산 전1.5초 지연만 추가한다. .env.local을 읽는 local_run.py는 사용하지 않았다. 기존 브라우저/서버를 빌려 결과를 단정하지 않았다.

browser_checks.py:1440×900/1280×800/768×1024/390×844/375×812 ×9상태45조합 PASS. LOADING5건만 타이밍fixture, 나머지40건 실제 MAIN 상태다. 실제 다운로드25개를 같은 실행 service.exports bytes와 대조했다. page/console error0, 외부 HTTP 요청0, 수평 overflow0, 로컬 폰트/SVG 정상.

edit_workflow.py:5해상도×A~H40검사 PASS. 편집 이동0px·서버 rerun0·취소 전후 Trace 동일·추천 초안 교체·새 실행/실패/재질문70행 확인. 추가 Trace25개를 저장했다. UI script run1~2회와 Agent 계산1회를 혼동하지 않았다.

키보드 추가:3해상도 Enter열기/Tab이동/Esc닫힘/toolbar44px 목표는 확인했다. Esc 후 trigger 포커스 복귀 목표는3건 미충족이며 keyboard_probe.py는 종료1이다. 자동 닫힘 추가 목표도 재현3건 미충족이다. 이를45조합 또는 pytest 고유건수에 섞어 PASS로 숨기지 않는다. native 아이콘 이름·focus 개선은 독립 QA/향후 프레임워크 검토에 남긴다.

재현: python3 -B phase3d/polish_v3/serve_offline.py, 별도 --slow-fixture; python3 -B phase3d/polish_v3/browser_checks.py; edit_workflow.py; contrast_extra.py; keyboard_probe.py; reproduce_minors.py after. 마지막2개는 위 잔여 목표 때문에 종료1이 예상된다. 원시 로그/측정 JSON/실제 PNG를 함께 읽는다. 실제API0회·새 패키지 설치0.
