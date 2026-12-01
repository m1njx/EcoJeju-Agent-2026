# Mock Live E2E 결과

실제 API 호출0회, 실제 HTTP200·인증 검사는 미수행이다. 기존 ResponsesProvider→프로토콜 브리지→실제 Runtime/데이터 엔진→완료 계약→UI/5종 파일 경로를 검증했다. Mock transport는 함수 선택만 모의하며 수치를 생성하지 않는다.

|질문|결과|실제 로컬 Oracle|Provider 모의 호출|
|---|---|---|---:|
|제주시 전체|PASS / COMPLETED|1294행|3|
|한림읍 품질|PASS / COMPLETED|70행/이름 빈칸1|3|
|서귀포시 등록|PASS / COMPLETED|388행|3|
|도움센터 전체|PASS / COMPLETED|116건|3|
|도움센터 지역별|PASS / COMPLETED|108확인+8확인대기, 총116|3|
|읍면동 인구|PASS / COMPLETED|43행, 483966/178151명|3|
|시설 간 직접 비교|PASS / LIMITED|시점·정의 제한, 병렬 기록|3|
|인구당 비율|PASS / UNSUPPORTED|로컬 거절, 허위 수치 없음|0|

합성 Provider 호출21회, 합성 usage 보고21건/2520tokens다. 각 지원 호출은 catalogue→evaluate 또는 production→finish이며 현재 Tool Call ID와 Result ID 연결을 확인했다. 마지막 거절은 실제 Tool 호출이 없으므로 호출했다고 보고하지 않는다. 비용/예약 추정은 dummy usage 및 가상 payload 기준이며 실제 청구0이다.

새 통합 pytest는 55 PASS/0 FAIL/0 ERROR/0 SKIP다. 기존 단일5문항, 추가 Whitelist7개, 오류 응답, usage 누락, 지표/Source/지역/단위/Finish/중복ID/불완전JSON, 질문 간 혼입, 메타데이터 변조, 실제 두 프로세스 원자 예약·재시작, Mock 승인 미소비를 검사했다. `scratch/verified_mock/1..8`에40개 실제 산출물이 있다. 독립 검사 진입점에서 각각 실행했고 `evidence/mock_oracle.json`이 CSV·Trace·Source·수치·파일 해시를 재검산한다.

브라우저는 새 검증 실행 사본에서 Provider×data flag×5해상도20개,375px 연속5개, 승인 없는 Live 게이트1개, 총26개 조건을 검사했다. 모의 결과가 실제 LLM 결과로 보이지 않는지, Dialog 닫힘·상태 전이·수평 넘침·Source 경고·모드 표시를 확인했다. 최초 화면 검사에서는 갱신 중 상태를 너무 빨리 읽었고 다음 시도에서 보이지 않는 body CSS 대기를 사용해 드라이버가 timeout됐다. 두 증거를 보존하고, 현재는 Streamlit notRunning/잔존 stale0/Dialog0을 읽어 완료 후 판단한다. 제품의 완료 조건을 완화하지 않았다.

추가로 실제 Mock UI에서5개 다운로드 버튼을 눌러 각 로컬 HTTP200/MIME/파일명과 실제 bytes를 확인했다. analysis.csv의A_TOTAL/388행/Source와 같은 실행 trace.json 원본 질문·모드·출처를 대조했다. CSV2종BOM·수식 방어도 검사했다. 근거는 evidence/browser_mock_download_validation.json 및 browser_mock_downloads/다. 브라우저 콘솔 관측1000개에는 오류0, 반복된 Streamlit sidebar 색상 warning이 있다. 네트워크 관측은1000건에서 잘려 전체 캡처라고 주장하지 않으며, 기록 구간에서 외부 host는 관찰되지 않았다.
