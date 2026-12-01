# 실행 회귀 결과

|실행|PASS|FAIL|ERROR|SKIP|
|---|---:|---:|---:|---:|
|기존 활성 MAIN|248|0|0|0|
|설치된 B.2 기준 7.3·7.4 자연어|128|2|0|0|
|정식 배포 검증 일반|66|0|0|0|
|정식 배포 검증 -O|66|0|0|0|
|스레드·실제 제품 모의 전송 일반/-O|15/15|0|0|0|
|배포 보안 무해 fixture 일반/-O|19/19|0|0|0|

두 실패는 B.1 원본 XML과 테스트 이름을 대조했습니다. 일치 여부 **True**. 테스트 기대값과 skip 설정은 변경하지 않았습니다.

- `test_parallel_is_structured_without_converting_to_completed[OFFLINE-\ub450 \ub3c4\uc2dc \uc790\ub8cc\uc758 \ucc28\uc774\uc810\uc740?]`
- `test_parallel_is_structured_without_converting_to_completed[MOCK_LIVE-\ub450 \ub3c4\uc2dc \uc790\ub8cc\uc758 \ucc28\uc774\uc810\uc740?]`

레거시 입력 한도도 B.1/B.2를 별도로 실행했습니다. 개별 한림읍 합계는 세 모의 요청이 모두 20,000바이트 이하입니다. 제주시 지역별 수량 합계는 후보 양쪽에서 23,584바이트의 세 번째 요청이 `PROVIDER_INPUT_LIMIT`에서 중단됩니다. 내부 상태를 기록했고 성공 집계에 포함하지 않았습니다. 기존 시 문구 집계의 미지원 범위도 양쪽에서 같습니다.

명령과 원시 결과는 `evidence/active_test_commands.json`, `evidence/deployed_test_commands.json`, `evidence/known_limits.json`, `evidence/browser_*.json` 및 각 로그에 있습니다.
