# Q08 원인 분석

**판정 CONFIRMED** · B.2.2 상품 안의 3초 제한이 레거시 LIVE 요청에 적용된 사실과 3초를 넘는 응답이 결과에 도달하지 못하는 현상을 확인했다. 실제 Q08의 원격 처리 구간과 전송 여부는 UNKNOWN이다.

| 관측 범위 | 확인한 사실 |
|---|---|
| B.2.2 실제 요청 1~12 | Q01·Q02·Q03·Q06에 각각 세 응답이 기록됐다. 12건 모두 HTTP 200이다. 초기 요청·응답별 시각은 증거에 없어 Q08과 실제 왕복 시간을 수치로 대조할 수 없다. |
| B.2.2 Q08 | 13번째 슬롯이 PROVIDER_TIMEOUT으로 기록됐다. HTTP 상태, 응답 토큰, 완료 Trace는 미기록이다. Q09~Q12는 미실행이다. |
| 전송 단계 | 슬롯은 HTTP 호출 전에 잡힌다. 원격 서버에 요청이 도달했는지나 DNS·TCP·TLS·헤더 중 어디서 멈췄는지는 기록으로 확인할 수 없다. 모델 추론 시간도 측정되지 않았다. |
| 요청 크기 | 예약액을 근거로 계산한 첫 입력 2,899B를 동일 제품 경로의 모의 HTTP 오프너에서 다시 관측했다. 성공 모의 전송의 세 입력은 2,899 / 8,119 / 16,811B였다. |
| 비용 | 전체 예약 59,487토큰, USD 0.0393948. 확인한 12건은 9,241토큰, 사용량 기준 추정 USD 0.0022182. Q08의 예약 USD 0.0030092가 남았으며 실제 청구 및 Q08 사용량은 미확인이다. |

B.2.2의 phase2p/ecojeju_agent/contracts.py에서 Limits.call_timeout 기본값은 3초, 전체 질문 제한은 15초다. runtime.Agent.run()은 레거시 provider.propose에 3초를 넘기면서 bounded()의 응답 큐도 같은 3초만 기다렸다. bounded()는 매 호출마다 daemon threading.Thread를 시작하고 Queue.get(timeout=...)을 사용한다. 이 경로에는 Future와 ThreadPoolExecutor가 없다.

providers.ResponsesProvider._http()는 같은 인자를 urllib 소켓 작업에 넘기고 응답 본문까지 읽는다. HTTP 연결·읽기 등에서 생긴 TimeoutError와 해당 URLError는 PROVIDER_TIMEOUT으로 변환한다. 레거시 큐 대기가 먼저 끝나는 별도 경로는 Agent TIMEOUT이며 B.2.2 UI에서 둘 다 일반 오류로 표시될 수 있었다. 일반 다중 자료 Bridge는 별도로 10초 인자를 넘겼다. 과거 원장에는 소켓 오류 코드가 남았으나 당시 UI와 작업 스레드 중 어느 쪽이 먼저 종료됐는지, 작업 종료 뒤 응답이 왔는지 보여주는 이벤트는 없다.

B.2.2의 HTTP 오프너만 모의 전송으로 교체했다. 첫 응답 2.80초는 성공했다. 3.20초 대기에서는 제품이 3.05초 부근에 먼저 중단됐고, 작업 스레드가 아직 사용 중인 슬롯을 남기는 경계가 재현됐다. 성공 경로에서 지역별 집계 도구 자체는 약 5~9ms였으며, 실제 실패의 첫 요청은 집계를 수행하기 전 단계다.

근거는 이전 동결본의 REAL_GPT_LIVE_REPORT.md, evidence/ledger_final.json, evidence/live_summary.json, evidence/progress.json, evidence/timeout_probe.json 및 이번 evidence/delay_baseline.json, evidence/delay_candidate.json에 있다. 기존 SQLite 승인 원장에 쿼리하지 않았다.
