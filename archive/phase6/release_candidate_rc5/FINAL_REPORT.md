# Phase6-RC5 최종 후보 제작 보고

**RC5_BUILD_STATUS: PASS_WITH_MINOR. SUBMISSION_READINESS: SUBMISSION_BLOCKED.** 실행 ZIP `104파일 /1,064,497bytes`와 기획 PDF12쪽을 실제 생성했다. 기존 RC4.1 기능을 최신 MAIN에서 반영했고 MAIN/이전 RC 원본은 불변이다. 새 데이터/지표를 추가하지 않았다.

|실제 실행 묶음|PASS|FAIL|ERROR|SKIP|
|---|---:|---:|---:|---:|
|기존 원본 40스위트 /1818건|1776|42|0|0|
|활성 MAIN 단위·계약·AppTest|57|0|0|0|
|활성 편집 Chrome (37+물리닫힘2)|39|0|0|0|
|추출 RC5 기능·Mock·7지표·보안 계약|54|0|0|0|
|같은 추출본 python -O 반복|54|0|0|0|
|무해한 패키지 무결성 fixture|16|0|0|0|

추가 조건 검사: MAIN의 -O 명시 조건 13개, Flag 9개, 실제 RC5 화면 62개/HTTP 파일170개/편집10개, 추가 UX8개, 오류 후 버튼20개·복구 HTTP 파일20개. 이 조건·화면·파일 수를 pytest 테스트 수에 더하지 않는다. -O 반복54개를 새로운 고유54개로 합산하지 않는다.


새 venv의 실제 설치·pip check·기본/최적화54개 및 실제 RC5 OFF/ON·5해상도 실행이 통과했다. 데이터는1294/26·한림70/빈칸1·서귀포388/17·도움센터116=108+8·인구43/483966/178151로 일치한다. CSV 사용자표·Trace v2·5종 다운로드·Source 안내·한글 헤더·Source/Metric/Finish·승인 재사용 방어를 유지했다.

권리 미확정 회화PNG2종과 참고JPEG는 ZIP/PDF에서 제외하고 기존 프로젝트SVG로 대체했다. 따라서 승인 시안의 회화풍·돌하르방을 그대로 구현한 최종 승인 버전이라고 표현하지 않는다. 실제 화면/비교/변경diff와 자산계보를 남겼다. 신규3종은 공식 공개 이용조건을 확인했으나 운영·대회 사용 최종 승인은 후보로 유지한다. Playbook은 동봉/런타임 의존0이다.

|게이트|판정|
|---|---|
| RC5_BUILD_STATUS | PASS_WITH_MINOR |
| FUNCTIONAL_QA_STATUS | SELF_PASS; RC5_INDEPENDENT_PENDING_REVIEW |
| DATA_LICENSE_STATUS | PUBLIC_CONDITIONS_CONFIRMED; NEW3_OPERATIONAL_AND_CONTEST_APPROVAL_PENDING |
| DESIGN_ASSET_RIGHTS_STATUS | PACKAGED_PROJECT_SVG_AND_OFL_NOTICES_RECORDED; MAIN_PNG_RIGHTS_UNVERIFIED_EXCLUDED |
| PACKAGE_EXECUTION_STATUS | PASS_MACOS_ARM64_PYTHON_3_14 |
| SECURITY_INDEPENDENT_QA_STATUS | SECURITY_QA_PENDING |
| LIVE_LLM_VALIDATION_STATUS | HISTORICAL_LIVE08_CODEX_QA_PASS_WITH_MINOR; NEW_MULTI_SOURCE_AND_RC5_LIVE_PENDING |
| SUBMISSION_READINESS | SUBMISSION_BLOCKED |

후보의 기술적 제작과 실제 제출 가능성은 별개다. 제출 차단 사유는 신규자료 운영·제출 적합성·독립 패키지 보안·대체시각 수용/RC5 최종 인수·제출 단계 최신 공지 확인이다. 기존 Live08 제주시5문항 성공은 보존하되 새 다중Source/RC5 Live는 PENDING이다. 기존 일반 UI Minor·실기기/IME·센터Windows·장시간부하·오프라인 최초설치 한계도 명시했다.

실제 유료 LLM/공공데이터 API 호출 0회. .env.local·실제 키 내용 조회 0회. 운영 승인 원장·기존 RC1~RC4·RC4.1/QA·DATA·DESIGN·Playbook 원본 불변. Git push·배포·대회 제출 0회.

다음은 GEMINI_FINAL_QA_HANDOFF.md에 따른 수동 독립 인수다. RC5 빌드 성공으로 독립 보안 PASS나 대회 제출 승인을 선언하지 않는다. 모든 실제 명령/초기 하네스 실패/최종 결과는 evidence에 보존했고 FILE_INDEX.json에서 해시를 확인할 수 있다.
