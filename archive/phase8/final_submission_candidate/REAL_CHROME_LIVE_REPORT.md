# 실제 Chrome GPT LIVE 검증

Phase 8.17 독립 QA PASS의 비진단 매니페스트 `219d15e3075d335d64b664c4dccb1a8cb8c83ed3ddcf5c3e26e2c34ca082147a`를 정식 검증기로 사전 검사한 뒤 별도 프로필·포트에서 실제 Google Chrome과 GPT LIVE를 실행했다. 12문항 모두 PASS. 이 실행의 12개 질문과 5종 다운로드 60개를 확인했다. 중간에 빈 질문을 이용해 오류 후 복구도 확인했다.

| 질문 | 결과 | 실제 요청 |
| --- | --- | ---: |
| Q10 | 한림읍 70행·재활용 188개, `payload.aggregate_value=188` 완료 클레임 | 3 |
| Q08 | 재활용 3,753개, 26지역 | 3 |
| Q09 | 종량제 2,603개, 26지역 | 3 |
| Q11 | 인구 43행, 제주시 483,966·서귀포시 178,151명 | 3 |
| Q01 | 제주시 등록 1,294행 | 3 |
| Q02 | 한림읍 등록 70행 | 3 |
| Q03 | 두 도시 1,294·388행의 병렬 분석, LIMITED | 3 |
| Q04 | 2024년 운영 상태 요청 UNSUPPORTED | 0 |
| Q05 | 관리 우열 요청 UNSUPPORTED | 0 |
| Q06 | 직전 Q03을 참조하는 병렬 자료 기준일, LIMITED | 3 |
| Q07 | 가까운 시설 요청 UNSUPPORTED | 0 |
| Q12 | 빈 질문 복구 후 재활용 3,753개 재질문 | 3 |

모든 유료 요청의 HTTP 상태는 200이다. 실제 Tool Call ID, Source·Metric·필터·기준일·결과를 Trace 및 원장과 대조했다. Q10의 완료 참조와 클레임의 result_id·경로·188 값이 일치한다. 브라우저 오류 0건. 원장 질문 12건과 요청 27건에서 단일 제출의 중복 실행·예약은 관측되지 않았다. 유료 더블클릭을 따로 시험하지 않았으며 Phase 8.17의 독립 무과금 시험을 참조한다.

[문항별 정제 결과](evidence/real_live/progress.json) · [Q10 실제 Trace](evidence/real_live/downloads/Q10/trace.json) · [서버 종료 확인](evidence/real_live/outcome.json)
