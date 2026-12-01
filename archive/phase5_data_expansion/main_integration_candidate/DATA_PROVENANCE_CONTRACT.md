# 출처·실행 증거 계약

코드에 고정된 metrics.py / integrity.py / TRUSTED_CONTRACT.json SHA를 먼저 검사한다. DATA 고정 계약 SHA는 `c188f45593827866a5d09c7d71bae1a4ca687a986e50a6a12942a664cc99390c`이다. 외부 JSON의 선언으로 Source나 검증 범위를 확대하지 않는다. code_anchors.json은 기록본이며 실행의 신뢰 상수는 candidate.py에 있다.

Registry는 매 조회마다 고정 whitelist·sources와 전체 JSON 타입/내용을 대조한다. 미등록 Source ID, 빈 출처, 파일 누락, 조회 오류, Registry 변조는 검증 완화 없이 실패한다. Adapter는 요청의 metric_id와 순서까지 포함한 source_ids를 실제 전체 봉투에 결합한다. 유효한 B 결과도 A 요청에 붙이면 거부한다.

DATA evaluate → 요청 ID/지표/Source 일치 → 전체 verify_result 및 엄격 JSON 타입 재계산 대조를 유지한다. `True==1` 문제는 canonical JSON 비교와 원본 행 순번의 type(int) 검사로 보완했다. 미허용 입력 필드·결과 필드는 거부한다.

원본/정제 SHA·Source ID·버전·입력/포함/제외/대기 수·계산식·단위·날짜 의미·지역 범위·주의문·품질 플래그를 응답과 export에 유지한다. A/B의 삭제·복제는 단순 합계가 아닌 원문 전체 multiset/순번 대조로 검출한다. C의 제주43/전국제외3578을 원문 필터로 재검산한다.

발급된 실행의 canonical bytes를 Runtime 내부 receipt에 보존하며 외부 trace 변조·다른 Runtime의 과거 ID를 거부한다. JSON 구조 통과만으로 실행 완료를 인정하지 않는다. 저장 Trace는 감사 증거이며 새로운 프로세스에서 실행 사실을 자체 인증하는 서명은 아니다. 재감사는 제공한 실행 명령으로 다시 실행하고 숫자·조건을 대조한다. 배포 코드와 신뢰 상수를 동시에 수정할 수 있는 공격자는 본 로컬 신뢰 모델 밖이다.
