# 로컬 다중 데이터 실행 복구 최종 보고

자체 판정: **PASS_WITH_MINOR**. 사용자 질문 `서귀포시 등록 클린하우스 건수 알려줘`를 실제 Chrome에서 수정 전 `DATA_UNAVAILABLE`, 수정·8599 재기동 후 `COMPLETED / A_TOTAL / 388행`으로 확인했다. 수치는 기존 데이터 엔진이 계산했고 Source는 `portal:15056472:20240823:31b421793700`이다.

## 원인과 수정

기존 파서는 `ECOJEJU_MULTI_SOURCE_ENABLED`만 읽었다. 사용자 명령의 `ECOJEJU_ENABLE_MULTI_SOURCE`는 무시됐다. 표준 변수 우선·별칭 호환을 추가하고 기본 OFF 및 명시적 `true`만 활성화하는 계약을 보존했다. 기존 8599 프로세스는 새 Chrome 세션에서도 이전 UI를 제공했다. 해당 서버만 최신 코드·명시적 OFFLINE/다중 ON으로 재기동했다. 과거 프로세스의 환경 전체는 조회하지 않았으므로 당시 변수 전달 여부 자체는 미확인이다.

MAIN 변경은 `phase3p/service_router.py`, `phase3p/design/view.py`, `RUN_LOCAL.md` 3개다. 사이드바에 실제 서버 PID·유효 모드·적용 변수의 안전한 진단을 추가했다. Source Registry·계산·완료 검증·다운로드 엔진은 변경하지 않았다.

## 현재 사용

**http://127.0.0.1:8599** 에 복구한 MAIN이 OFFLINE/다중 ON으로 실행 중이다. Safari에서 새로고침 후 질문을 실행할 수 있다. Chrome 1440×900 및 375×812에서 같은 8599의 정상 결과를 확인했다. Safari 자체 자동화 검증은 수행하지 않았다. 기존 8501 프로세스는 변경하지 않았다.

다음 명령은 프로젝트 루트에서 다음 실행 때 사용한다. 이미 실행 중인 같은 포트의 서버와 중복 실행하지 않는다.

```sh
ECOJEJU_MULTI_SOURCE_ENABLED=true ECOJEJU_AGENT_PROVIDER=OFFLINE python3 -B -m streamlit run phase3p/app.py --server.address 127.0.0.1 --server.port 8599
```

`true`만 ON이다(공백 제거·대소문자 무시). `1`, `on`, `yes`는 OFF다. 별칭도 지원하지만 두 변수가 있으면 표준 변수가 우선한다. `NAME=true`만 별도 줄에 쓰면 셸 지역변수로 남을 수 있으므로 같은 명령 앞에 지정한다.

## 실제 검증

| 범위 | 결과 |
| --- | --- |
| 신규 환경·라우팅·실데이터 계약 | 40 PASS / 0 FAIL·ERROR·SKIP |
| 기존 활성 UI·서비스·안정화 회귀 | 153 PASS / 0 FAIL·ERROR·SKIP |
| 동일 신규 테스트 `python -O` 반복 | 40 PASS / 0 FAIL·ERROR·SKIP |
| 별도 포트 Chrome | 31 시나리오 PASS, 실제 다운로드 155개 |
| 복구한 8599 | 원문 질문 PASS, 실제 다운로드 5개, Desktop/Mobile 렌더링 |

40개 최적화 반복을 별개의 40개 신규 테스트로 합산하지 않는다. 전체 역사적 저장소 테스트는 재실행하지 않았다. 세부 명령과 범위는 `REGRESSION_REPORT.md`에 기록했다.

## 제한과 보존

기존 OFF 파서는 `제주시 전체 클린하우스 등록 현황`을 UNSUPPORTED 처리한다. 기존 지원 문구 `제주시 지역별 클린하우스 등록 현황`은 1,294행/26지역으로 정상 처리한다. 이 기존 문법 제한을 이번 환경 수정으로 변경하지 않았다. Streamlit sidebar 색상 경고도 남아 있다. Chrome 시나리오의 페이지 오류·콘솔 error·수평 오버플로·깨진 이미지는 0이었다.

기존 RC·DATA·Playbook·Live 증거·원장 파일의 기존 내용 변경·삭제는 없다. 단, 보호 트리 대조 중 QA 폴더에 신규 증거 4개가 추가되어 **전체 트리가 완전히 동일하다고 주장하지 않는다**. 이 작업은 해당 QA 파일에 쓰지 않았으며 생성 주체는 미확정이다. 원본 대조 결과와 별도 해석은 `evidence/originals_after.json`, `evidence/protection_review.json`에 보존했다.

독립 검증은 `PENDING_REVIEW`다. Antigravity CLI는 실행하지 않았다. 실제 API 호출 0회, 승인 원장 소비 0회, Git push·배포·제출·새 ZIP 생성 0회다. 이번 설정 수정은 공식 데이터 승인 범위를 확대하지 않는다. 기존 고정 제주시 CSV의 제한된 GO와 신규 자료의 기존 지표·품질 제한을 유지한다.
