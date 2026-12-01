# Phase 5-M.2 최종 보고

**MAIN 자체 판정: PASS. 독립 QA: PENDING_REVIEW.** 실제 MAIN Streamlit 앱에 제한적 다중 데이터 분석을 연결했다. `ECOJEJU_MULTI_SOURCE_ENABLED` 기본값은 **false**이며, 최종 운영·배포 승인은 대기 상태다.

## 구현과 Minor 수정

- false: 기존 제주시 단일 데이터 서비스와 Agent를 그대로 사용한다.
- true: 감사된 후보 Registry의 4개 Source와 정확한 7개 지표를 MAIN의 질문·결과·차트·출처·Trace·5종 다운로드에 연결한다.
- 기존 후보가 지원하지 않았던 CCTV·수거함 수량 합계는 원래 Source/Metric 계약과 Runtime으로 실행해 보존했다.
- ‘등록 건수만’의 만을 한정 선택으로 해석한다. 원문과 지표를 보존하며, 제외절이나 운영시간 요구를 임의로 삭제하지 않는다. 동일 QA는 수정 전 89 PASS / 1 FAIL에서 수정 후 90 PASS가 됐다.
- Source 선택 버튼은 현재 선택값을 검증하고, 실제 결과의 Source와 대조한다. 질문 큐와 편집 초안을 분리하고, 결과가 삭제된 뒤 도착하는 취소 콜백도 안전하게 처리한다.
- UI 투영값과 발급된 실제 실행 결과를 결합해 질문·Source·지표·지역·단위·표·답변이 변조된 다운로드를 거절한다. 로컬 receipt는 최대 24개이며 만료 시 재분석이 필요하다.

## 실제 실행 결과

| 검증 집합 | 결과 |
| --- | --- |
| 최신 독립 QA 원본 재실행 | 90 PASS / 0 FAIL |
| 기존 후보 / Query 계약 / 이전 QA | 100 / 93 / 87 PASS |
| 신규 MAIN 통합 / UI AppTest | 57 / 4 PASS |
| DATA / 기존 DATA QA | 68 / 79 PASS; 후자는 별도 script 조건 |
| 기존 전체 MAIN 회귀 | 1,170 PASS / 기존 4 FAIL / 0 SKIP |
| RC1 새 ZIP 추출본 | 22 PASS; Rule·Mock 각각 5문항 포함 |
| 실제 MAIN 브라우저 | 두 모드·5개 해상도, 9개 상태를 포함한 114개 화면 검사 |
| 다운로드 | 브라우저 320개 파일 및 별도 24개 시나리오의 120개 파일 검증 |
| 최종 코드 새 세션 | 10개 조합 PASS; 데스크톱·모바일 Source 선택과 기존 수량 합계 HTTP 다운로드 추가 검증 |
| 보안 회귀 | 기존 python -O 6개 경로, 신규 명시 검사 10개, 격리 SQLite 승인 재사용·경합 검사 PASS |

표의 집합·반복 실행·시나리오·파일 수를 고유 pytest 총수로 합산하지 않았다. 개별 명령, 종료 코드, XML, 초기 실패와 수정 증거는 `evidence/`에 보존했다.

기존 MAIN 회귀의 4 FAIL은 과거 면적 오답 기대값, 승인08의 과거 미등록 기대값, 소비 원장의 과거 7건 기대값, 실행별 ID를 포함한 다운로드 바이트 동일성 기대값이다. 원본 테스트와 기대값은 변경하지 않았다. QA 출력 자기참조 문제는 별도로 기록했으며, 보호 파일을 제외하지 않고 이번 출력 경로만 분리했다.

## 수치와 제한

기존 제주시 1,294행·26지역, 한림읍 70행·단지명 빈칸 1행을 유지했다. A는 388행·17지역, B는 전체 116건과 명칭 일치 108건·검토 대기 8건을 분리했다. B 좌표 검토 2건·날짜 관계 검토 1건의 플래그를 전달하며, 나머지 기록의 CRS나 날짜 의미까지 확정됐다고 주장하지 않는다. C는 제주 43행이며 실제 원본을 독립 검산했다.

정확한 후보 지표는 `A_TOTAL`, `A_BY_REGION`, `B_TOTAL`, `B_BY_REGION`, `B_HOURS`, `C_POPULATION`, `SOURCE_PARALLEL`이다. 마지막 지표는 서로 다른 시점·정의의 병렬 표를 LIMITED로 제공하며 합산·우열 비교를 하지 않는다. 면적·서귀포 클린하우스 운영시간·인구당 비율·미확정 좌표 지도·거리·시계열·부족도·예측은 차단한다.

## 보존과 미완료 사항

보호한 내용 파일 39,439개와 메타데이터 555항목의 변경은 0건이다. RC1의 ZIP·PDF·Manifest와 운영 승인 SQLite의 전후 SHA-256도 동일하다. 공식 원본·DATA 정제·QA·DESIGN·Playbook·이전 Live 증거는 보존했다. `.env.local` 내용과 API Key는 조회하지 않았다. 실제 OpenAI·공공데이터 API 호출, Git push, 원격 배포, 대회 제출은 모두 0회다.

기존 네이티브 toolbar 터치 영역, 편집 팝오버 자동 닫힘, Esc 포커스 복귀, 아이콘 설명 Minor는 유지한다. 보조적인 연속 질문 편집 제스처 자동화 일부가 타임아웃해 해당 제스처 전체는 UNVERIFIED로 남겼다. 필수 상태·다운로드 검사 및 최종 새 세션 통과와 구분한다. 범용 자연어 해석, 영구 서명 receipt, 신규 데이터 Live 성공이나 최종 제출 완료는 주장하지 않는다.

## 다음 단계

`PRODUCTION_INTEGRATION_PENDING`, `MAIN_INTEGRATION_READY=false`를 유지한다. 새 코드의 독립 Codex QA 및 Antigravity 검증은 PENDING_REVIEW이고 신규 다중 데이터 Live는 PENDING이다. 공식 데이터 GO 범위는 기존 제주시 CSV 1종이며, 신규 3종의 후보 통합 성공으로 확대하지 않았다.

`CODEX_QA_HANDOFF.md`와 `ANTIGRAVITY_REVIEW_REQUEST.md`로 수동 재감사를 요청한다. 승인 전에는 Feature Flag 기본값을 바꾸거나 RC1을 덮어쓰지 않는다. 변경 코드 5개, 신규 테스트·보고서·실제 MAIN 스크린샷과 해시는 `FILE_INDEX.json`에 기록했다.
