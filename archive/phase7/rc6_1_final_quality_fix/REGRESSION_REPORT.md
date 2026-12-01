# 회귀 결과 원문과 현재 계약

| 실행 선택 | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|
| unit | 80 | 0 | 0 | 0 |
| optimized | 80 | 0 | 0 | 0 |
| phase73 | 48 | 2 | 0 | 0 |
| baseline99 | 92 | 7 | 0 | 0 |
| regression | 248 | 0 | 0 | 0 |

명령: `python3 -B phase7/rc6_1_final_quality_fix/tools/run_checks.py <unit|optimized|phase73|baseline99|regression>`.
실제 pytest 명령은 run_checks.py에 있고, 정상 실행과 -O는 같은 새 테스트를 사용한다. 원본50/99/248 경로는 수정하지 않았다. XML·로그가 원문 증거다. 초기 새 테스트62개 및73개 중간 실행도 수행했으나 최종 시점 반례를 포함한80개를 다시 실행했다. 최적화 모드의 pytest 경고는 일반 Python assert 최적화 설명이며 제품 계약은 명시적 예외 검사로 유지한다.

원본 Phase7.3 2건, RC6.1 7건의 FAIL은 모호한 ‘두 도시’를 맥락 없이 고정 pair에 대응시키던 기대값이다. 사용자 Phase7.4의 ‘대화 맥락 없으면 임의 도시 선택 금지’가 우선한다. 같은 문장에 유효한 직전 병렬 영수증을 연결하면 LIMITED, 맥락 없으면 UNSUPPORTED/명확화 안내가 된다. 정확한 실패 이름/원문은 legacy_contract_failures.json에 보존한다. 원본 기대값을 변경하거나 이9건을PASS로 바꾸지 않았다.

과거 전체의42개UI/상태 계약 및 고정해시/기존4실패·QA 자기참조 이력은 과거 증거를 읽기 전용으로 유지한다. 이번에는 요청된 현재 스위트 전체를 실행했으며 프로젝트의 모든 역사적 테스트를 다시 실행한 것으로 주장하지 않는다. 원래42/고정해시 실패와 이번9건의 의도적 안전 계약 충돌을 합치지 않는다.

새 범위: 달력/상대 시점·시계열 가드, 날짜 설명/시점 필터 구분, 맥락 유무·도시/시설/기간 유지, 4종자료·7지표, canonical참조, Source/Metric/지역/Finish 위변조 차단. 실제 계산 Oracle는 data_oracle.json, 보호 원본은 originals_after.json이다.

자체 기능 검증 PASS는 원본 전체가0FAIL이라는 뜻이 아니다. 이 계약 변경은 Gemini가 원문 기대와 사용자 지시를 함께 검토해야 한다.
