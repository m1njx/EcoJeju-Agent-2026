# 실제 Tool·Trace·다운로드 감사

| 항목 | Q08 통과 근거 | Q09 상태 |
|---|---|---|
| 모델·Provider | LIVE · gpt-5.6-luna · 원장과 Trace에서 실제 요청 3회 확인 | LIVE · 응답 3건은 모델 계열과 사용량 수납 조건 통과. 제품 완료 Trace 미발행. |
| Source·Metric | portal:15110514:20251224:1ae1ab16de12 · sum:재활용 수거함 수 | 요청 의도는 동일 자료의 종량제 합계. 실제 완료 Source·Metric은 미확인. |
| 지역과 시점 | 제주시 전체, 읍면동 명으로 지역 집계, 2025-12-24 | 완료 결과 미발행. |
| Tool 검증 | catalogue → aggregate → finish. 서버의 고유 Tool Call ID를 각각 검증했고 완료 참조는 검증된 결과 ID와 일치했다. | HTTP 200만으로 개별 Tool 또는 완료 계약의 통과를 판정할 수 없다. |
| 자연어와 상태 | 실제 화면에 ‘전체 수거함 수량 합계’ 3,753개 및 26개 지역. 26개 지역의 각 수량과 원본 합계 일치. | 검증 실패 안내. 이전 질문의 화면 결과가 혼입되지 않았다. |
| 다운로드 | analysis.csv, maintenance.csv, plan.json, trace.json, summary.md 총 5종. UTF-8 BOM과 수식 접두사 검사, 원본 질문·집계·Trace·run_id·파일 SHA-256 확인. | Q09 결과·다운로드 미발행. |

실측 파일은 `evidence/real_live/downloads/Q08/`에 있다. Q09는 오류 화면과 원장을 보존했다. API 미호출 제한 문항 Q04·Q05·Q07은 재검증에서 미실행이라 판정에 합산하지 않았다.
