# Phase6-RC4 최종 자체 보고

**종합 PARTIAL.** 요청한 기능과 디자인을 MAIN에 통합하고 RC4 제출 후보를 실제 생성했다. 실제 브라우저/추출본 기능은 통과했으나 전체 회귀는 CLEAN이 아니며 독립 검증·최종 제출 준비는 미완료다.

- A. MAIN 통합: 완료. CSV 사용자표, 원문/정규화 Trace, 공식 편집 dialog 자동 닫힘,43지역 탐색, 회화풍 Hero/sidebar·아이콘·직접 값 라벨. 변경5·신규4·삭제0.
- B. RC4 생성: 완료.103파일 ZIP(4998259bytes), 새12페이지 기획 PDF, 별도 외부 무결성 검사기/anchor, 실제 실행가이드. 기존4페이지 보안 보고서는 별도 보존.
- C. 자체 기능: 기존 원본 회귀 1818건: 1776 PASS / 42 FAIL / 0 ERROR / 0 SKIP. 신규 계약31/31 PASS(일반·-O 각각), 무결성60/60 PASS(일반·-O 각각), 추출본54/54 PASS(일반·-O 각각). 새 dialog AppTest8건: 6 PASS / 0 FAIL / 2 ERROR. 반복 실행을 신규 테스트로 이중 집계하지 않는다.
- 실제 브라우저: MAIN 62개 화면·170개 HTTP 다운로드, RC4 검증 후 실행 30개 화면·70개 HTTP 다운로드, 추가 모바일/상태 26개 화면·20개 다운로드. 모두 완료, 콘솔·페이지 오류0/폰트·이미지 로딩 실패0/검사한 화면의 document 수평 넘침0. 브라우저는 설치된 Chrome/Playwright, 1440×900·1280×800·768×1024·390×844·375×812, OFF/ON 모두 사용. 실기기·다른OS는 미검증.
- D. Gemini 새 수정본 독립 QA: PENDING_REVIEW. 자동 CLI 재시도0.
- E. 보안 Major RC2-001/002 독립 QA: PENDING. 자체60개·ZIP scan hits0을 보안 독립 PASS로 표현하지 않음.
- F. 실제 제출 준비: **NOT_READY**. 회귀 UI 소비자 마이그레이션·AppTest2 ERROR의 독립 판단, Gemini 재검증, 보안 독립 검증, 회화 자산 계보/권리 최종 확인 필요. 실제 대회 제출/배포/push0.

제주시1294/26·한림70/이름빈칸1·서귀포388/17·도움센터116(108+8)·인구43을 실제 엔진·독립 원본 oracle와 대조했다.7개 새 지표/미지원·LIMITED 계약은 유지했다. 신규 자료 Live는 PENDING이며 과거 단일 제주시 Live08을 확대해 주장하지 않는다. 실제API 호출0, .env.local/실제키 열람0.

원본67,671개 내용 해시 +11,511 metadata-only 비교: 변경/누락/추가0. RC1/RC2/RC3·공식DATA·QA·디자인원본·Playbook·운영 원장은 보존했다. 전후 증거 evidence/originals_before.json·originals_after.json. MAIN 허용 변경은 main_changes.json에 별도 기록했다.

미완료와 분류: 원본 회귀42FAIL 중4는 과거 기대값·승인 시점·실행 nonce. 나머지38은 popover/차트 프로토콜을 가정한 UI 소비자 계약 차이이며 PASS로 바꾸지 않았다. 새 AppTest2건도 fragment 제출 후 stale widget state 조회의 ERROR로 남는다. 실제 Chrome의 대응 흐름 통과와 구별한다. QA 자기참조는 원본의 출력경로를 수정하지 않고 별도 이력/개선안으로 유지한다.

문서·코드·재현명령·스크린샷·원문 결과는 이 디렉터리와 FILE_INDEX.json을 참조한다. 다음 단계는 RC4_GEMINI_QA_HANDOFF.md를 통한 독립 재검증이다.
