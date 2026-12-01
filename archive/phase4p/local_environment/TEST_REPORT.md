# 로컬 설정 검증

실제 pytest **35개 중 35 PASS / FAIL0 / ERROR0 / SKIP0**. 명령과 exit0은 evidence/test_run.json, JUnit과 원문은 tests.xml/tests.log다.

범위: .env.local 우선순위·오래된 환경 제거·원래 환경 복구·매번 파일 재읽기·독립 자식/다른 CWD·단순 dotenv 문법·빈 값/파일 부재·600/owner/link·중복/따옴표/공백/셸 확장 차단·GET200만 성공·401 등 실패·비밀값 포함 예외와 checker 응답 비노출·TLS검증·symlink/hardlink/경로탈출·ZIP/백업/Git ignore/archive·유료명령/키인자 거절이다.

테스트에는 더미 키만 썼고 DNS/socket/urllib를 차단했다. 새 자식 프로세스는 더미 fixture만 읽었다. Git 커밋은 격리 더미 저장소에만 생성했고 hook/signing을 비활성화했다. 실제 프로젝트는 Git 저장소를 생성하거나 커밋하지 않았다.

별도 실제 인증: `python3 -B local_run.py auth` → HTTP200/AUTH_READY/키source=.env.local/출력 비밀0/유료0. 이 실제 인증은 Mock 테스트 통과와 구분한다. `python3 -B local_run.py dry-run` → DRY_RUN_NO_NETWORK/키source=.env.local/credentials_transmitted=false. 기존 Agent 테스트 코드를 수정하지 않았으며 기존 전체919개를 이번에 다시 실행했다고 주장하지 않는다.

Time Machine은 실제 [Excluded]·파일600, 승인08 미사용·원장 hash 보존, 기존 10374개 파일 보존을 확인했다. UI 서버·브라우저·실제 모델 호출·유료Live·실제 제출ZIP·제3자 백업은 미실행이다.
