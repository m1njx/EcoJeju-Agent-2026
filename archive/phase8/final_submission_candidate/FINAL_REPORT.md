# 최종 제출 후보 및 실제 LIVE 보고

실제 Google Chrome에서 비진단 통합 제품의 Q01~Q12가 모두 PASS했다. Q10은 한림읍 70행·재활용 188개와 `payload.aggregate_value` 완료 클레임을 확인했다. Q08·Q09·인구 전환은 3,753개·2,603개·43행과 도시별 합계가 일치했다. Q03→Q06 맥락도 맞았다. 3개의 미지원 질문은 실제 요청 없이 제한했다. [상세 문항](REAL_CHROME_LIVE_REPORT.md)

실제 요청 27회는 모두 HTTP 200, 입력 38,605·출력 1,037토큰이다. 로컬 예약 USD 0.1116912, 사용량 기준 추정 USD 0.0089654, 실제 청구액 미확인이다. [사용량과 비용](LIVE_COST_REPORT.md)

[최종 후보 ZIP](submission/EcoJeju_Agent_Final_Candidate.zip)은 1,321,131 bytes이며 SHA-256은 `ab8fadd49371bbf425453c5a71201f273991f318b764e239b4749f0687dfa16b`이다. [최종 PDF](submission/EcoJeju_Agent_Final_Proposal.pdf)는 227,141 bytes, SHA-256 `c4642963bf5d6cafac098f3b199dc990f7c308eed08441e0814283f120092054`이다. [상세 매니페스트](FINAL_RELEASE_MANIFEST.md)

ZIP의 제품을 새 프로필에 추출해 신규 venv 설치·재시작, Chrome OFFLINE·MOCK LIVE Q10과 5종 다운로드를 확인했다. 추출 payload의 공식 검증기는 일반 및 `python -O` 각각 66/66을 통과했다. 청정 설치 이후 ZIP 루트에 사용자 결정에 맞춘 평가 키 보충 문서만 추가했고, 실행 구성과 PDF가 청정 설치본과 바이트 일치함을 대조했다. [청정 설치](evidence/clean_install_result.json) · [ZIP 내용 대조](evidence/final_zip_reconciliation.json) · [일반 검사](evidence/zip_verify_normal.log) · [최적화 검사](evidence/zip_verify_optimized.log)

PDF 11쪽을 전부 렌더링해 검사했다. 자료 4종 공식 링크가 클릭 가능하며 지도·처리 흐름·튜토리얼은 FUTURE로 표시했다. [PDF 검수](PDF_FINAL_AUDIT.md)

| 판정 | 결과 |
| --- | --- |
| REAL_CHROME_GPT_LIVE | PASS |
| FINAL_PDF | 자체 PASS · 독립 QA 대기 |
| FINAL_PACKAGE | 자체 PASS · 키 미포함 |
| SECURITY_GATE | 통합 payload 독립 PASS · 최종 ZIP 독립 QA 대기 |
| INDEPENDENT_QA | PENDING_REVIEW |
| WINDOWS_NATIVE | NOT_VERIFIED |
| SUBMISSION_READINESS | NOT_READY |

평가용 기존 키의 만료일과 예산은 확인되지 않았다. 이 ZIP에는 키가 없다. 키 전달 방식과 포함 여부, 최종 제출은 사용자 승인이 필요하다. 실제 업로드는 수행하지 않았다. [제출 게이트](SUBMISSION_READINESS.md) · [Windows 인계](WINDOWS_USB_HANDOFF.md) · [Gemini 인계](GEMINI_FINAL_QA_HANDOFF.md)
