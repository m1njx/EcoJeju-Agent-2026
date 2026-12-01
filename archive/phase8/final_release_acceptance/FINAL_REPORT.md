# Candidate B.2.2 최종 수용 검증

실제 제품에서 재현한 B.2.1 KPI의 표시 오류를 수정해 B.2.2를 따로 동결했습니다. 26개 지역의 전체 수량을 상단에 표시하며, 3,753개와 2,603개가 검증된 표·다운로드와 일치합니다. B.2.1과 이전 동결본의 해시를 대조했습니다.

|항목|판정|
|---|---|
|표시·배포 자체 회귀|PASS|
|실제 GPT LIVE|FAIL|
|B.2.2 독립 제품·보안·PDF|PENDING_REVIEW|
|Windows 네이티브|DEFERRED_BY_USER|
|평가 키의 11월 23~27일 유효성·계정 예산|NOT_VERIFIED|
|제출 준비|NOT_READY|

12개 시나리오 중 7개가 기대 결과와 일치했습니다. 실제 모델 검증 4개, API 호출 없는 검증 3개입니다. 원장 계상 13건, HTTP 200 12건, 기록된 총 9,241토큰, 로컬 예약 USD 0.0393948입니다. 사용량 기준 추정 USD 0.0022182이며 실제 청구액은 계정 확인 전 미확정입니다.

Q08 첫 요청에서 `PROVIDER_TIMEOUT`이 기록돼 유료 호출을 중단했습니다. 응답을 받지 못해 원격 도달·지연 사유는 확인되지 않았습니다. Q09~Q12는 미실행입니다.
청정 프로필에서 정식 검증 후 브라우저를 열었고 이 실행의 서버 포트를 해제했습니다. 새 ZIP과 15쪽 PDF의 SHA-256을 기록했습니다. 최종 업로드는 수행하지 않았습니다.

- `submission/EcoJeju_Agent_Candidate_B_2_2.zip` · SHA-256 `a6ce80d0348c9db483fb4b71494aca7cb39087cb6efde07f2c9d422d974dca3b`
- `submission/EcoJeju_Agent_Candidate_B_2_2_proposal.pdf` · SHA-256 `3976d84b17346bf8bda961c804f0e42a116265953488cecdca98399aca060db7`
- 문항별 근거 `REAL_GPT_LIVE_REPORT.md`, 승인·회계 `LIVE_COST_REPORT.md`, 준비 상태 `SUBMISSION_GATE_MATRIX.md`
