# Phase 5-M 실제 구현

candidate.py에 후보 Registry/Schema/허용 도구/요청 결합 Adapter/제한 어휘 해석/MockProvider/ScriptedProvider/최대6단계 Runtime/공통 완료 검사/5종 export를 구현했다. 기존 MAIN/RC1 코드를 덮어쓰지 않았다. Runtime의 새 SOURCE_PARALLEL은 후보의 두 실제 Source를 사용하며, 기존 운영 제주시 단독 비교 시나리오는 원래 미등록 서귀포시 제한 계약을 그대로 검증한다.

원본 DATA evaluate/verify_result를 재사용하고 코드/계약 해시를 고정했다. 새 데이터 숫자를 다시 구현하지 않았다. 검산용 oracle만 별도로 원본에서 계산한다. 내부 helper인 calculate/assemble은 Agent 도구가 아니다.

| 실제 시나리오 | Agent 상태 | 검사 결과 | 실제 후보 호출 |
| --- | --- | --- | --- |
| jeju | COMPLETED | PASS | catalogue → production → finish |
| seogwipo | COMPLETED | PASS | catalogue → evaluate → finish |
| comparison | LIMITED | PASS | catalogue → evaluate → finish |
| b_total | COMPLETED | PASS | catalogue → evaluate → finish |
| b_region | COMPLETED | PASS | catalogue → evaluate → finish |
| population | COMPLETED | PASS | catalogue → evaluate → finish |
| population_ratio | UNSUPPORTED | PASS |  |
| map | UNSUPPORTED | PASS |  |
| timeseries | UNSUPPORTED | PASS |  |
| forged_source | UNSUPPORTED | PASS |  |
| seogwipo_regions | COMPLETED | PASS | catalogue → evaluate → finish |
| b_hours | COMPLETED | PASS | catalogue → evaluate → finish |
| hanlim_quality | COMPLETED | PASS | catalogue → production → finish |
| hanlim_total | COMPLETED | PASS | catalogue → production → finish |
| area | UNSUPPORTED | PASS |  |

다운로드는 신규 결과 result.csv/quality.csv/plan.json/trace.json/summary.md이며 기존 제주시 위임은 analysis.csv/maintenance.csv/plan.json/trace.json/summary.md를 그대로 유지한다. CSV는 utf-8-sig, JSON/Markdown은 UTF-8이다. MIME은 CSV text/csv, JSON application/json, Markdown text/markdown이다. 파일명은 고정 허용명이고 수식 시작 문자열은 작은따옴표로 무력화한다. B quality.csv에 116개 원본 참조/108·8 상태가 남는다. 신규 다운로드 Schema는 후보 전용이며 운영 다운로드 Schema를 교체하지 않았다.

구현 범위는 오프라인 후보다. Live Provider 신규 통합, UI/운영 Registry 변경, 새로운 데이터 승인, 제출 패키지 갱신은 수행하지 않았다. 실행은 현재 프로젝트의 읽기 전용 DATA/Engine 경로를 요구하며 독립 배포 패키지로 주장하지 않는다.

신규 3종은 후보 데이터다. 공식 운영 GO는 제주시 20251224 고정 CSV 1종에 한정한다. 신규 A~F 운영 승인·실제 MAIN 등록·독립 후보 QA는 완료되지 않았다. `MAIN_INTEGRATION_READY=false`, `PRODUCTION_INTEGRATION_PENDING`, `PENDING_REVIEW`를 유지한다. Antigravity CLI 자동 실행 및 외부 API 호출은 수행하지 않았다.
