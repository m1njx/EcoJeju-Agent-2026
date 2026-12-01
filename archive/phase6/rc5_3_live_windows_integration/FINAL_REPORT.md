# RC5.3 MAIN Live 경로·플랫폼 준비 결과

MAIN의 실제 서비스에 OFFLINE / MOCK_LIVE / LIVE Provider 선택 경로를 통합했다. 기존 데이터 flag와 유료 승인 계약을 분리했으며 기본값은 OFFLINE·단일 데이터 그대로다. 새 Live는 별도 평가 승인·질문 범위·비용/호출 제한·키를 요구한다. 과거 승인01~08을 재사용하지 않는다. 초기 미리보기·페이지 갱신은 실제 API를 실행하지 않는다.

|판정 축|결과|
|---|---|
|OFFLINE_FUNCTION|PASS|
|MOCK_LIVE_INTEGRATION|PASS|
|MULTI_SOURCE_TOOL_CALLING|PASS — 모의 Responses + 실제 데이터 계산|
|WINDOWS_STATIC_COMPATIBILITY|PARTIAL|
|실제 Windows|WINDOWS_RUNTIME_NOT_VERIFIED|
|REAL_LIVE_VALIDATION|PENDING|
|독립 Gemini/Antigravity 검토|PENDING_REVIEW|
|SECURITY_INDEPENDENT_QA|PENDING|
|SUBMISSION_READINESS|NOT_READY|

새 통합55/55, 시작·무결성·보존17/17, 활성 MAIN57/57, 실제 Chrome 편집 목적39개, Provider/flag/반응형26개 조건을 검증했다. 새 실행 사본과 기존 RC5 오프라인54개가 각각 통과했다. python -O에서는 제거되지 않는51개 명시 조건을 검사했다. 같은 목적의 반복/조건/다운로드 수를 고유 pytest 수로 합산하지 않았다.

기존 원본 전체40묶음1818개는1775 PASS /43 FAIL /0 ERROR /0 SKIP다. 이전42개 실패를 유지하며, 추가1개는 이번 허용된 service/Provider 변경과 충돌하는 과거 Phase3의 정적 무변경 해시 검사다. 원본 기대값·입력·QA 파일은 수정하지 않았다. 현재 Runtime·Metric·Completion·Tool 검증과 기존 approval.py의 무변경 SHA를 별도로 확인했다. 원본 전체가 PASS라고 주장하지 않는다. 최초 fixture/관측기 오류와 재실행 내역도 REGRESSION_REPORT에 남겼다.

Mock 8문항의 실제 엔진 수치: 제주시1294행, 한림읍70행/이름 빈칸1, 서귀포388행, 도움센터116건/지역확인108+대기8, 인구43행/483966·178151명. 비교는 근거 있는 LIMITED, 인구당 비율은 UNSUPPORTED로 유지했다. 지원7개 지표와 Source·지표·지역·Call/Result ID·다운로드 계약을 보존했다.8회 별도 검증 시작에서 모의 Provider21회/합성2520tokens, 실제 외부 API0회다.

기존 ResponsesProvider·RuleProvider·실제 Runtime을 재사용하고 다중 Runtime에 protocol bridge를 붙였다. 사용자 원본/정규화 질문과 실행 Trace, 5종 다운로드, Jeju Citrus & Forest UI를 유지했다. 실제 Mock 브라우저 다운로드5개 로컬 HTTP200과 수치/Metric/출처/Trace/BOM도 확인했다.24개 실제 렌더링 캡처가 screenshots/에 있다. 폰트/수평 넘침/모바일 연속 상태 전이를 검사했으며, 기존 sidebar 색상 warning은 남았다.

Windows 개선은 새 독립 검사기의 O_BINARY, CreateFileW 읽기 공유 잠금, reparse 거절, USERPROFILE/TEMP/APPDATA 설정이다. 실제 NTFS·ACL·설치/실행은 미수행이다. POSIX chmod를 Windows 보안 검증으로 간주하지 않는다. 센터 PC/패키지 정책·네트워크·IME도 이번에 실증하지 않았다.

원본87990개 파일 보존 감사에서 허용된 MAIN6개 수정·2개 신설 외 변경0이다. RC1~RC5·운영 원장·DATA·QA·디자인·Playbook·.env.local은 보존했다. 키 조회·유료API·공공데이터API·Git push·배포·제출은0회다. 새 제출 ZIP은 만들지 않았다. application/은 검증 실행용 작업 사본이며 기존 RC5 배포본을 교체하지 않는다.

실행 방법: JUDGE_EXECUTION_GUIDE.md. 변경8개와 SHA·전후 diff: evidence/main_changes.json/.diff. 독립 검증 인계: GEMINI_QA_HANDOFF.md 및 ANTIGRAVITY_REVIEW_REQUEST.md. 실제 다중 데이터 Live와 Windows·보안 독립 검증이 완료되기 전에는 제출 준비 완료로 상향하지 않는다.
