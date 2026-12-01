# 원문과 정규화 및 신뢰된 실행 증거

기존 후보 Runtime·DATA·Completion Contract는 수정하지 않았다. UI 어댑터의 발급된 result에 normalized_question과 source_selection_reason을 추가하고 canonical Receipt로 보호했다. export wrapper는 ecojeju.trace-export/v2다.

- question/original_question: 사용자 원문. 예: 한림읍 자료 품질.
- normalized_question: 실제 실행문. 예: 한림읍 클린하우스 자료 품질 분석.
- source_selection: Registry 검증 결과의 Source IDs/Metric ID/적용 조건 및 query_intent.source_inference 또는 명시적 선택 근거 코드.
- runtime_trace: Runtime이 발급한 원본 전체 Trace와 정확히 동일. 현재 query_id/Call ID/Result ID/finish/Source hash와 내부 legacy 실행 증거를 보존한다.

하위 호환: 원래 후보 question/calls/results/finish/status/query_intent를 root에 남겼다. production bridge만의 정규화 legacy envelope를 export root로 기대한 v1 소비자는 runtime_trace.results[0].payload를 사용한다. 정확한 완료 검증은 v2 wrapper가 아닌 발급된 runtime_trace에 적용한다. wrapper의 구조 검사를 완료 PASS로 승격하지 않는다. OFF 모드 v1과 실제 Runtime/Receipt 해시는 변경하지 않았다.

신규31개 계약 테스트에서 원문·정규화 분리, 신뢰 증거 deep equality, Source/지표·조건, 변조 후 다운로드 차단을 확인했다. 보존한 HTTP 다운로드: evidence/browser_downloads_main/true_1440_quality/trace.json.
