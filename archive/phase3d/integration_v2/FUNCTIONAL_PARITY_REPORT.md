# 기능 보존

| 기능 | 실제 연결 | 결과 |
|---|---|---|
| 질문·예시3종·작업 탐색 | service.run_analysis → Agent RuleProvider → 실제 CSV | PASS |
| 지역별 등록·수량 | 기존 Metric Registry / aggregate | 기존 정상 회귀 PASS |
| 품질·전체 품질 | quality 도구, 적용 지역·분모·행 참조 | PASS |
| 비교 제한 | 신뢰된 서귀포 입력 부재 → 재계획 → 제주시 대안 | LIMITED 보존 |
| 면적 질문 | 미지원 Metric 거절 | UNSUPPORTED, 허위 수치 없음 |
| 근거 | source/hash/조건/receipt/계획/도구/replan/원본 행/Trace | UI에 보존 |
| 다운로드 | 기존 service.exports 반환5종 | 현재 실행 bytes 일치 |
| Live | 별도 안내 gate | 실제 API/키 조회0 |

현재 MAIN 앱은 오프라인 실행이다. Fake Provider나 실제 외부 LLM으로 표시하지 않는다. 기존 Live08 실제5문항 QA PASS_WITH_MINOR는 과거 검증 사실로 분리해 안내한다. 새 UI의 실제 Live 호출은 수행하지 않았다. 기존 export의 live_status/summary에 남아 있는 LIVE_SMOKE_TEST_PENDING은 보존된 서비스 계약 필드이며 새 유료 연결 성공을 뜻하지 않는다.

이전 실제 화면은 phase3d/integration/evidence/before/browser_desktop_initial.png 및 browser_mobile_initial.png에 보존되어 있다. 현재 실제 MAIN 화면은 screenshots/initial_1440.png와 initial_390.png 등이다. 촬영 시점·구성이 달라 픽셀 동일성 비교로 해석하지 않는다.
