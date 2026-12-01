# Q09 원인 판정

**Q09_ROOT_CAUSE = UNKNOWN**

실제 Q08은 HTTP 200 세 건 이후 재활용 수거함 수량 3,753개를 표시했고 5종 다운로드를 제공했다. 실제 Q09도 HTTP 200 세 건과 사용량 원장 기록이 확인됐으나 `LEGACY_QUANTITY_COMPLETION_INVALID`로 중단됐다. Q09 결과와 내부 예외, 해당 응답 구조가 남아 있지 않다. 당시 타임아웃은 관측되지 않았다.

이 단계에서는 로컬 데이터로 종량제 수거함 2,603개를 재검산하고, 정상 완료와 여러 실패 경계를 합성 전송으로 분리했다. 스키마 타입, 호출 ID 누락, 검증되지 않은 주장, 요청 한도 위반은 각각 다른 진단 코드를 남기면서 같은 레거시 상위 오류로 이어질 수 있다. 이 재생은 당시 Q09의 하위 원인을 특정할 근거를 추가하지 않는다.

원인이 재현되면 같은 `run_id`의 첫 실패 이벤트와 전후 `correlation_id`를 사용한다. 3회 HTTP 수신과 `BOTH_RECORDED` 이후 어느 검증이 실패했는지 본 뒤 종료 상태를 대조한다. 내부 오류, 실제 클래스 또는 안전한 스택을 수집하지 못했으면 원인은 계속 `UNKNOWN`이다.

[실제 실행 보고서](../live_final_b23_acceptance/FINAL_REPORT.md) · [Phase 8.5 증거 대조](../q09_live_completion_forensics/evidence/actual_boundary.json)
