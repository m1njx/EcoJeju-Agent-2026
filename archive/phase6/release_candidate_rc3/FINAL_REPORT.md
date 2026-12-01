# RC3 패키지 무결성 강화 최종 보고

**자체 수정·검증 PASS. 독립 QA PENDING_REVIEW.** RC2-001/RC2-002의 원인을 RC3 격리 후보에서 수정했다. 운영 MAIN이나 RC1/RC2를 덮어쓰지 않았다. 기존 RC2 독립 FAIL은 보존하며, 이번 자체 결과를 독립 해소 승인으로 표시하지 않는다.

## 수정과 신뢰 경계

실제 파일/디렉터리 집합을 Manifest와 정확히 비교하고 추가·누락·변조 시 중단한다. 프로젝트 밖의 stdlib 검사기를 -I -S로 실행해 먼저 검사한 뒤, 검증했던 바이트만 비공개 사본에 복사·재검증하고 읽기 전용으로 실행한다. 검사 전 offline_policy import를 제거했고 과거 내부 런처는 안내 후 종료2로 중단한다. 새 실행 명령은 EXECUTION_GUIDE.md에 있다.

외부 검사기와 ZIP/Manifest SHA는 별도 신뢰 경로에서 확인해야 한다. 함께 바뀔 수 있는 JSON이나 내부 Manifest는 발행자 인증이 아니다. 서명/공증을 제공했다고 주장하지 않는다. 세부 전제·의존성·동시 권한 장악 등 한계는 RELEASE_TRUST_BOUNDARY.md에 기록했다.

## 실제 검증

| 집합 | 결과 |
| --- | --- |
| 새 무결성 | 고유60 PASS / FAIL0, 같은60개 -O 반복 PASS |
| 실제 추출본 기능·Mock |54 PASS / FAIL0, 같은54개 -O 반복 PASS |
| 원본 핵심 Engine/Agent |112 PASS. 첫108/4와 기존 합성 fixture 적용 재실행을 모두 보존 |
| 실제 브라우저 |두 모드·1440/390px,16화면·12분석·60다운로드 PASS |
| ZIP·PDF |실행 ZIP99파일, 별도 검증서4페이지 전체 렌더·직접 검수 PASS |
| 보존 |원본 내용66,610파일 및 별도 metadata 변경·누락·추가0. RC1/RC2/운영 원장 SHA 동일 |
| 보안 |ZIP 비밀 패턴0. 실제 키 조회·외부 API·운영 원장 쓰기0회 |

악성·shadow 모듈/공격용 실행 코드·우회 시연은 제작하거나 실행하지 않았다. 무해한 텍스트/JSON/정상 사본을 사용했고 시작 함수 미호출과 import 순서를 확인했다. 공격 probe를 실행해 성공한 결과라고 보고하지 않는다. 처음 브라우저 드라이버 의존성 실패도 설치 없이 기존 QA 도구로 해결하고 기록했다.

## 생성물과 잔여 범위

submission의4파일: 실행 ZIP·외부 verify_release.py·RELEASE_ANCHOR.json·무결성 기술 PDF. 과거 실행/제안서를 덮어쓰지 않았으며 전체 파일 해시는 RC3_MANIFEST와 FILE_INDEX에 있다. 핵심 원인·계약·실행 명령·QA 요청은 각 보고서와 CODEX_QA_HANDOFF·ANTIGRAVITY_REVIEW_REQUEST에 있다.

기존 전체1818개는 이번 재실행하지 않았다. 과거4 FAIL과 QA 자기참조1 FAIL은 별도 보존한다. 새 설치/다른OS/375px 반복 편집·새 다중 데이터 Live·Antigravity 교차 검증은 미검증 또는 PENDING이다. 기존 UI Minor는 해결했다고 하지 않는다. 공식 GO는 기존 제주시1종이며 신규3종의 제한과 Feature Flag 기본 false를 유지한다.

다음 단계는 이 RC3 배포 묶음과 외부 신뢰 계약을 대상으로 한 독립 재검증이다. 그 전 MAIN 통합·최종 운영·제출 승인은 없다. Git push·원격배포·실제 대회 제출0회다.
