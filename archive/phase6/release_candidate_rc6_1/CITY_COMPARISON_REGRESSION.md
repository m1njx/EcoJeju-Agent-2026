# 병렬 비교 의미론 회귀

수정 전 실제 RC6에서 요청 원문 “제주시와 서귀포시 클린하우스 등록 현황을 각각 분석하고 자료 기준 시점과 정의 차이를 설명해 줘.”는 두 Provider 모두 UNPARSED_REQUIREMENT로 UNSUPPORTED였다. `evidence/before_long_query.jsonl`, before_browser.json을 보존했다.

새 comparison_language는 기존 Whitelist에서 고유 SOURCE_PARALLEL Source쌍을 찾고, 두 도시/등록된 두 도시 별칭과 비교·각각분석·설명 문법을 범위 안에서 해석한다. 요청된 metadata는 Query Intent→plan.binding→answer로 보존하고 동일 계약에서 검증한다. 질문 원문이나 임의 지원지표로 바꾸지 않는다. 대상 없는 기준시점 질문은 Source 명확화를 요청한다. 대명사 기반 일반 대화 문맥은 구현했다고 주장하지 않는다.

parallel_metadata는 Registry+고정 원본 schema·날짜·행수·지역수에서 값을 확인한다. 제주시1294/26/2025-12-24, 서귀포388/17/2024-08-23, 컬럼목록과 공통정확컬럼을 표시한다. 병렬 행수는 동일한 실제 시설 모집단 차이가 아니다. LIMITED를 유지하고 합·순위·우열·효율·정책성과·인구당비율·임의시점/필터를 계속 차단한다.

지원12변형×2 Provider, 차단12변형×2 Provider, 대상미지정2건, metadata/metric 변조 및 metamorphic 테스트를 수행한다. 브라우저에서는 짧은/긴 질문을 모든5폭·OFFLINE/Mock에서 실행하고 각각5파일을 실제 다운로드한다.

기존 RC6 자체단위 중 “제주시·서귀포시 자료별 비교 가능성”의 과거 UNSUPPORTED 기대1건은 이번 허용 범위와 충돌했다. 원본 결과와 테스트 사본을 보존하고 **RC6.1 소유 사본만** LIMITED/Source2개/1294·388/Finish 검증으로 이관했다. 기존 RC6·독립QA 기대값은 변경하지 않았다.
