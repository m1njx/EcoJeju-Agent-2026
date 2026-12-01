# RC2 Major 2건의 원인

읽은 원문은 phase0/codex_qa/reviews/phase6_rc2_external/FINAL_AUDIT_REPORT.md·ISSUE_REGISTER.md·SECURITY_AUDIT.md다. 독립 판정은 FAIL이며 그 기록을 수정하지 않았다. 원본 ZIP에 악성 코드가 존재한다는 지적이 아니라, 추출 폴더가 변경됐을 때의 실행 경계 결함이었다.

| 이슈 | 기존 경로 | 근본 원인 | RC3 변경 | 무해한 재검증 |
| --- | --- | --- | --- | --- |
| RC2-001 / Major | run_offline.verify_package | 명세 항목만 해시 검사하고 실제 파일 집합의 차집합을 검사하지 않음 | 모든 파일·디렉터리 집합을 정확히 대조. 추가 파일과 빈 디렉터리도 중단 | 일반 문서 추가·파일 누락·본문 변조·ZIP 문서 추가/누락/변조 거절, 실제 RC3 사본 추가 문서 거절 |
| RC2-002 / Major | run_offline 최상위 offline_policy import | 검사 대상 코드가 검사보다 먼저 실행됨 | 프로젝트 밖의 독립 stdlib 검사기가 검증·실행 바이트 복사·재검증을 완료한 후에만 프로젝트 import | 최상위 stdlib import 제한, 정상 payload 검사 후 프로젝트 모듈 미로딩, 기존 정책 파일 삭제 시 시작 함수 호출0, 정상 54개 실행 |

이번에는 QA의 표식 모듈 실행 probe를 호출하거나 새 shadow/악성 모듈을 만들지 않았다. 변경한 일반 텍스트를 실행하지 않았고, 오류 상태에서 실행 함수가 호출되지 않는지 spy로 확인했다. 과거 공격 실행 시연을 재현한 결과라고 주장하지 않는다. 자체 재검증은 두 원인의 방어 조건을 확인한 것이며 독립 QA의 RESOLVED 판정을 대신하지 않는다.
