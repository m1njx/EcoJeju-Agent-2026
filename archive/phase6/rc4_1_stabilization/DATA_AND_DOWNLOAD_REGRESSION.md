# 계산과 내보내기의 보존

전체 원본1818 테스트의 계산/보안/Provider/Source/Completion 관련 기존 통과는 유지됐다. 후보100·질의93·운영통합57·Citrus24·DATA102·독립 DATA/후보/질의/운영 QA 및 기존 Agent/Mock를 실제 다시 실행했다. 숫자를 이미지나 UI에 하드코딩하지 않았다.

확인 수치: 제주시1294/26·한림70/단지명빈칸1, 서귀포388/17, 도움센터116=108확인+8대기(좌표검토2/날짜관계1), 인구43행/제주시483966명·서귀포178151명. 실제7개 Metric A_TOTAL/A_BY_REGION/B_TOTAL/B_BY_REGION/B_HOURS/C_POPULATION/SOURCE_PARALLEL을 유지한다. 직접 동등 비교·지도/거리·시계열·인구당 비율·부족도/예측 제한도 유지했다.

5종 analysis.csv/maintenance.csv/plan.json/trace.json/summary.md의 파일명·MIME·UTF8 BOM·수식 주입 방어를 유지했다. analysis.csv는 UI 표와 같은 행·열·수치+출처 메타, trace v2의 original_question/normalized_question/runtime_trace는 보존한다. 같은 실행 파일 bytes를 HTTP로 받고 서비스가 발급한 SHA와 대조한다. 미지원 CSV는 헤더만 있고 실제 사유·조건은 JSON에 유지한다. 출처 불일치 안내는 다운로드 조건을 변경하지 않는다.

실제 MAIN OFF/ON의5해상도1440×900·1280×800·768×1024·390×844·375×812에서62화면·170HTTP 다운로드 통과. 이관 브라우저39개(37목적+AppTest물리닫힘2) 통과. 별도 UX8관측 통과. page/console오류0·검사 화면 수평 넘침0·폰트/이미지 실패0.

증거: evidence/browser_main.json·browser_downloads_main, migration_browser_all.xml·instrumented/, new_unit.xml(56PASS), display_unit.xml(1PASS), optimized.json(13개 명시 검사). 일반 pytest assert가 제거되는 -O를 PASS 근거로 삼지 않았으며 별도 require/예외/종료코드로 확인했다. 실제 LLM/공공데이터 API 호출0.
