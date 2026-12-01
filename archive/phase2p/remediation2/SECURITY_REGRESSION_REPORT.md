# 보안 회귀

작성: 2026-11-12T13:57:11.887140+09:00

공식 데이터 NO_GO / 대회 필수 인정 UNKNOWN / 실제 LLM LIVE_SMOKE_TEST_PENDING / 새 코드 독립 검증 PENDING_REVIEW.


기존166개 전체에 포함된 -O 별도 subprocess·위조 결과/해시/순번·지역 필터·비밀정보 마스킹·Python/SQL 차단·반복 제한·Provider 왕복 검사는 통과했다. 최적화 검증은 pytest의 assert 제거에 의존하지 않고 명시적 예외·종료코드를 확인한다.

새 Metric Binding은 source_hash/source ID/column을 실행 전에 검증한다. 신뢰된 내부 결과와 완전 대조하는 기존 verify_result는 제거·약화하지 않았다. 단위·분모·지문·추가 필드 검증은 그대로다. 실제 비밀키 대신 DUMMY fixture만 사용했다. 새 Trace에는 키·인증 헤더를 저장하지 않는다. 실제 모델·외부 업로드·승인 우회는 수행하지 않았다.
