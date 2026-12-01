# Phase 3-P 구현 및 통합 보고

작성: 2026-11-12T14:33:54.199879+09:00

전체 판정은 **PARTIAL**이다. Streamlit UI와 실제 Agent 연결·계산·내보내기는 구현 및 자체 검증했으나 실제 서버가 플랫폼의 localhost 바인딩 제한으로 시작하지 못해 브라우저·화면 검증은 BLOCKED다. 새 코드의 독립 검증은 PENDING_REVIEW다. 데이터 GO(제주시20251224 1종), 기존 Phase2-P.2 외부 코드 품질 PASS, Playbook PARTIAL, LIVE_SMOKE_TEST_PENDING을 각각 유지한다.

## 구현 결과

단일 페이지의 서비스 소개·데이터 제공판·오프라인 모드, 자연어 입력·직접 실행 예시3개·진행 상태, 결과 표·지역별 막대그래프·단위별 품질 차트, 정비 후보 목록, 적용 조건·분모·검증 상태, 출처·원본 해시·실제 도구 호출·계획 변경·행 참조, CSV2종·JSON2종·Markdown 내보내기를 구현했다. 실패/빈 입력 시 이전 성공 결과를 지운다. 원문 셀을 HTML로 넣거나 임의 Python/SQL을 실행하는 기능은 없다.

`service.py`는 기존 default_registry, Agent, Dispatcher, verify_result를 직접 사용한다. 검증된 receipt와 연결되는 실제 도구 반환만 렌더링하며 다시 무결성 검증한다. 통계값을 UI에 하드코딩하지 않았다. 원본 해시·버전·실제 schema가 최신 승인 manifest와 일치해야 실행한다. UI는 키가 있어도 외부 LLM 호출 경로를 제공하지 않는다.

`확인이 필요한 기록`은 기존 제한 어휘 해석기가 확인 요청한 경우에만, 지역·자료·조회 요청 외 알 수 없는 잔여 속성이 없는 좁은 표현에서 `품질 점검 기록`으로 정규화한다. 원 질문·실제 전달 질문·이유를 화면/Trace/계획 JSON에 기록한다. 미지원 면적·인구·혼합 지표는 이 경로로 우회하지 않는다. 기존 Engine/Agent 소스는 수정하지 않았다.

## 실제 대표 시연

| 질문 | 실제 결과 |
| --- | --- |
| 제주시 클린하우스 지역별 등록 현황을 보여줘. | COMPLETED ·26개 원문 지역·1,294행, 그룹합=분모 |
| 한림읍 클린하우스 자료에서 확인이 필요한 기록을 찾아줘. | COMPLETED ·분모70행·단지명 빈칸1행·지역 일치 정비 후보 |
| 제주시와 서귀포시를 비교해줘. | LIMITED ·실제 서귀포 입력 부재 확인→계획 변경→제주시 지역별 등록 현황 대안. 두 도시 수치 비교 없음 |
| 제주시 클린하우스 면적 합계 | UNSUPPORTED ·허위 등록 건수 답변 없음·계산 표 없음 |

위 결과는 `artifacts/exports/*/trace.json`, `artifacts/demo_results.json`의 실제 신규 실행이다. 고정 Trace를 반환하는 방식이 아니다. 전체 품질 통계도 실행 시 엔진에서 계산하며 빈칸4행·완전중복 초과3행·식별키 의심18그룹·공백 후보11그룹으로 검증됐다.

## 테스트

| 검증 | PASS | FAIL | ERROR | SKIP |
| --- | ---: | ---: | ---: | ---: |
| 기존 엔진 |64|0|0|0|
| 기존 Agent/Provider |48|0|0|0|
| 기존 감사 반례 |28|0|0|0|
| 기존 P2-P.1 회귀 |26|0|0|0|
| 기존 P2-P.2 회귀 |35|0|0|0|
| 기존 Antigravity 신규 독립 테스트 재실행 |36|0|0|0|
| Legacy 원문 재실행 |24|1|0|0|
| 신규 Agent·UI adapter·다운로드 통합 |25|0|0|0|
| 신규 Streamlit AppTest |9|0|0|0|
| 고유 테스트 합계 |295|1|0|0|

기존 Codex201개와 Antigravity36개는 모두 PASS다. 신규34개는 통합25개·UI AppTest9개다. Legacy1건은 과거 면적→등록1294 오답을 기대하는 역사 테스트로 원문과 실제 FAIL을 유지한다. 이전31개 예비 실행과 최종34개 실행을 중복 합산하지 않았다. `python -O -B phase3p/verify_optimized.py`도 종료코드0으로 미지원 지표·위조 결과 거절을 확인했다. 실제 브라우저 PASS로 AppTest를 대체하지 않는다.

## 데이터·지도·승인

입력은 승인 manifest가 가리키는 기존 격리 CSV다. SHA-256 `1ae1ab16de1274580791f6f67c99e614ee0b0291af858172da5617e75ba9693c`,154,374바이트·CP949·15컬럼이다. 출처는 https://www.data.go.kr/data/15110514/fileData.do 이며 허브 ID1335 LINK 및 현재 승인 JSON을 함께 표시한다. `등록 일시`2025-12-24는 현장 실사일/현재 운영 보장이 아니다. 등록행은 고유 운영 시설 수가 아니다.

실제 dataset CRS는 UNKNOWN이다. TM/WGS84 여부를 임의 확정·변환하지 않았으며 지도 핀은 생성하지 않는다. 좌표 수치 검사·원본 참조·차트·표와 CRS 불확실 사유를 제공한다.

기존 Agent Trace에는 승인 전 NO_GO/PRE_APPROVAL 계약이 남아 있다. 지문을 보존한 원문을 envelope 내부에 두고, 현재 승인 GO를 별도 필드와 안내로 표시한다. 과거 감사·상태 파일을 일괄 수정하지 않았다.

## 보존과 한계

기존 Phase0 285개·Phase1-P45개·Phase1-P.1 29개·Phase2-P174개·이전 승인 증거16개가 전후 일치했다. Playbook에서는 진행 중 내용 변경2개·추가18개가 관찰됐다(스냅샷 시점 기준). 핵심 헬퍼3종은 이번 시작 및 원초262 기준과 일치했다. Phase3는 Playbook에 쓰거나 import하지 않으며 변경 주체는 단정하지 않는다. 전체 자산 보존 상태는 PARTIAL을 유지한다.

서버 시작 실패: `PermissionError: [Errno 1] Operation not permitted`, 위치 `tornado.netutil.bind_sockets → sock.bind`. 승인 우회·재시도는 수행하지 않았다. 데스크톱/모바일 실제 화면·스크린샷·브라우저 다운로드 이벤트는 미검증이다. 내보내기 파일은 실제 디스크 저장·재파싱 검증했다. 성능·배포·Live LLM 검증도 수행하지 않았다.

## 파일과 다음 단계

생성 파일은 전부 `phase3p/` 아래이며 기존 파일 수정은0개다. 코드 app.py/service.py, 설정 .streamlit/config.toml/requirements.txt, 테스트 tests/, 재현 run_checks.py/generate_evidence.py/verify_optimized.py, 문서·로그·실제 내보내기는 FILE_INDEX.json을 따른다. 후속 작업은 바인딩 허용 환경에서 RUN_GUIDE대로 실제 브라우저·모바일·다운로드를 검증한 뒤 Antigravity 독립 UI/E2E 감사다. 자동 CLI 호출·원격 업로드·제출·Git push·유료 API 호출은 없다.
