# EcoJeju 로컬 실행

## 키 없이 다중 데이터 UI 실행

프로젝트 루트에서 아래 한 줄을 실행한다. `ECOJEJU_AGENT_PROVIDER=OFFLINE`은 실제 LLM API를 호출하지 않는다. 이 경로는 `.env.local`을 읽지 않는다.

```sh
ECOJEJU_MULTI_SOURCE_ENABLED=true ECOJEJU_AGENT_PROVIDER=OFFLINE python3 -B -m streamlit run phase3p/app.py --server.address 127.0.0.1 --server.port 8599
```

표준 변수는 `ECOJEJU_MULTI_SOURCE_ENABLED`다. 기존 안내/사용자 명령의 `ECOJEJU_ENABLE_MULTI_SOURCE=true`도 호환한다. 둘 다 설정하면 **표준 변수 우선**이며, 표준 `false`는 별칭 `true`로 덮어쓰지 않는다. 두 변수 모두 공백 제거·대소문자 무시 후 `true`일 때만 ON이다. `1`, `on`, `yes`, 빈 값은 OFF이며 미설정 기본값도 OFF다.

환경변수는 위처럼 **같은 명령 앞**에 지정하거나 먼저 `export`해야 자식 Python 프로세스에 전달된다. `NAME=true`만 별도 줄에 쓴 셸 지역변수는 전달되지 않을 수 있다. 기존 프로세스는 터미널의 나중 변경을 상속하지 않으므로 환경값을 바꿨다면 해당 앱을 종료하고 다시 실행한다. 이미 사용 중인 포트를 피하려면 `--server.port`를 변경한다.

사이드바의 `질문 분석 범위`와 `로컬 실행 설정`에서 실제 서버 PID·유효 데이터 모드·적용 변수만 확인한다. 다른 포트/오래된 브라우저 탭과 혼동하지 않는다. `제주시 고정 원본 CSV 1종 GO`는 공식 데이터 승인 범위이며, 다중 분석 ON/OFF 표시와 다르다. 신규 자료는 검증된 지표·품질 제한 범위로 분석한다. 데이터 탐색 선택은 질문의 Source를 무조건 강제하지 않는다.

기존 단일 모드 실행은 같은 명령에서 `ECOJEJU_MULTI_SOURCE_ENABLED=false`를 사용한다. 데이터 Flag는 LIVE 승인이나 API 키 로딩을 의미하지 않는다.

로컬 개발의 공통 진입점은 `local_run.py`다. 실행할 때마다 프로젝트 루트 `.env.local`을 읽으며 같은 이름의 기존 프로세스 환경변수보다 우선한다. Codex 세션이나 현재 작업 디렉터리에 키를 다시 export할 필요가 없다.

```sh
python3 -B local_run.py auth
python3 -B local_run.py dry-run
python3 -B local_run.py app
```

- auth: 고정 OpenAI GET /v1/models 무료 인증만 수행한다. HTTP200만 AUTH_READY다. 원시 응답/헤더/키를 출력하지 않는다.
- dry-run: 과금/네트워크 없는 기존 Smoke 설정 점검이다.
- app: 기존 Streamlit 앱을 localhost에서 오프라인 분석 모드로 실행한다. 실제 UI 서버는 이번 설정 작업에서 시작하지 않았다.

실제 키는 `.env.local`의 OPENAI_API_KEY 한 항목으로 관리한다. 파일 값이 없거나 잘못되면 auth는 안전하게 실패하며 오래된 환경 키로 대체하지 않는다. 앱 오프라인 모드에서는 키가 비어 있어도 기존 환경 키를 제거한 뒤 실행한다. 파일 권한/소유자 오류·symlink/hardlink는 허용하지 않는다.

단순 dotenv 문법(빈 줄/주석/export/따옴표)을 지원한다. 셸 명령, 변수 확장, 중복 키는 지원하지 않는다. 다른 설정 변수를 자동으로 환경에 주입하지 않는다. 키를 CLI 인자나 채팅·소스·테스트 결과·Trace에 입력하지 않는다. 키는 파일에서 프로세스 메모리와 검증 HTTPS Authorization 헤더로만 전달한다.

기존 Agent/Provider의 OPENAI_API_KEY 환경변수 API는 그대로 보존했다. 저수준 과거 CLI를 직접 실행하면 새 로더를 거치지 않는다. **로컬 개발 명령은 이 진입점으로 통일한다.** 기존 API_KEY_SETUP_GUIDE의 당시 .env 금지 설명은 역사 자료로 보존하며, 최신 사용자 지시의 로컬 파일 정책이 우선한다.

이 실행기는 유료 Live 명령을 제공하지 않는다. 인증 성공도 Live-08 실행을 의미하지 않는다. 향후 Live는 최신 승인 범위·미사용 원장·검증 gate를 별도로 확인한 기존 원자 실행 경로에서만 가능하다. 이번 작업의 유료 호출은0회다.

공유/제출 ZIP·백업에는 `.env.local`을 포함하지 않는다. Git ignore/export-ignore, Docker context 제외와 Time Machine 제외를 적용했다. 프로그램에서 묶을 때는 `phase4p.local_environment.artifacts.safe_files` 또는 `create_safe_zip`을 사용한다. rsync 백업은 `.backupignore`를 명시적으로 소비해야 한다. 임의 압축기/제3자 백업 프로그램이 이 규칙을 자동으로 읽는다고 가정하지 않는다.
