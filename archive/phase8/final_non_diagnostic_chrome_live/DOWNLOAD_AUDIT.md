# 브라우저 내보내기

Phase 8.9 실제 Chrome의 OFFLINE A·B 2건·C, 총 4건에서 사용자가 받는 5종 파일을 각각 저장했다. 총 20파일이다.

| 파일 | 확인 사항 |
| --- | --- |
| analysis.csv | UTF-8 BOM, 수식 인젝션용 선두 문자, 수량 컬럼별 합계와 지역행, 인구 43행 및 시 단위 합산 |
| maintenance.csv | 파일 존재, 보안 패턴 점검, UTF-8 BOM |
| plan.json | 원래 질문과 계획 JSON 식별 |
| trace.json | 질문과 상태, Source·Metric·시점, 실행 식별자, 실제 API 0 |
| summary.md | 원문 질문 표시 |

각 파일 SHA-256은 Chrome 실행 기록에 연결한다. 두 Q09는 동일 제품의 별도 제출이며 각각 2,603개·26지역을 내보냈다. 실제 GPT LIVE 브라우저의 5종 다운로드는 승인 대기다.

[다운로드 해시 및 행 확인](evidence/chrome_stability.json)
