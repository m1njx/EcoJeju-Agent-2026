# 실제 RC2 추출본 브라우저

**핵심 인수 PASS / 고정375px 반복 PASS_WITH_MINOR.** 원래 MAIN이 아닌 최종ZIP100멤버의 새 추출본과 clean venv에서 loopback8681(OFF)/8682(ON) 서버를 실행했다. 원래 프로젝트·Playbook·개발 site-packages 읽기를 차단했다. 기존 설치 Chrome의 격리 profile+Playwright 및 Orca 내장 브라우저를 사용했다. 실제 API/키 조회0회다.

1440×900,1280×800,768×1024,390×844,375×812 각각 OFF/ON을 검사했다. 초기10화면+기존5문항×10조합+ON 추가7시나리오×5조합으로 고유95화면,85분석 실행이다. 모든 실행의5파일425개를 실제 클릭·저장·HTTP MIME/bytes·파일명·원문 질문·상태·Source hash·단위·분모·품질 플래그·독립 raw oracle·CSV 수식 방어로 검사했다. page/console error0, 문서 수평 overflow0, SVG 깨짐0, 로컬 SUIT/SUITE 로딩 정상이다. Source 탐색은 ON에만 있고 근거/Trace panel을 확인했다. 판정 소비자는 실제 Runtime 검증 후 export이며 별도 client 재계산은 원문·조건·value·CSV 의미를 대조한다.

## 375px 반복의 실제 결과

기존 독립 QA의 stale DOM30초 timeout1회 관찰은 보존한다. RC2에서 같은5질문을 두 모드·각3새세션으로 고정 반복했다. 총6세션 중4 PASS, ON2세션은 세 질문 후 ‘질문 수정’ text locator가2개여서 중단했다.26/30질문이 그 strict 표본에서 완료됐고 나머지4는 미실행이다. 이번6세션의 timeout0이 과거 timeout 해결을 뜻하지 않는다.

추가 가시성 진단3회는2 PASS/1 중복제어 중단이다. 후속 hit-test 진단은2회 모두 다음 등록 질문70행으로 이어졌다. 중복을 실제 관찰한 표본에서는 text노드2개 중 하나가 y≈521px로 viewport 안에서 pointer를 받고, 다른 하나는 y≈2540px로 viewport 밖에 있어 pointer를 받지 않았다. 이 때문에 strict text 선택의 모호성과 실제 한 개의 화면 내 클릭 제어를 구분했다. 다만 원래2FAIL·진단1FAIL을 PASS로 바꾸지 않았고 모든375px/실사용환경이 안정적이라고 주장하지 않는다. 제품 UI 수정0, 기존 popup/포커스 Minor와 함께 독립 재검증 대상으로 남긴다.

초기 브라우저 실행은 조건부 원본 행 패널에 대한 신규 하네스 기준을 실제 UI 계약과 정렬하면서 종료 코드 143으로 중단했다. 그 시점의 화면 20개와 분석 16건의 다운로드 80개를 보존하고, 완료되지 않은 조합부터 계속했다. 초기 기록은 browser_interrupted_initial.json에 있다. 최종95/85는 중복 없는 질문/해상도/모드 조합이며 실행하지 않은 질문을 PASS에 더하지 않았다.

## 재현

```sh
python3 -B phase6/release_candidate_rc2/tools/serve_isolated.py false
python3 -B phase6/release_candidate_rc2/tools/serve_isolated.py true
python3 -B phase6/release_candidate_rc2/tools/browser_isolated.py
```

실행 도구는 개발 검증용이고 ZIP 심사자용 명령은 EXECUTION_GUIDE다. 스크린샷은 screenshots/false_*·true_*·orca_rc2_B_TOTAL.png와375px 진단 이미지다. 실제 CSP/브라우저 렌더를 검사했으나 전체 보안/접근성·실기기·IME 인증이 아니다. 그림/Mock 숫자를 실제 결과로 쓰지 않았다.
