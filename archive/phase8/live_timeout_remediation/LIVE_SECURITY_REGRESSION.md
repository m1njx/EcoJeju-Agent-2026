# LIVE 승인·스레드·배포 보안 회귀

이전 B.2.1 독립 감사에 기록된 SECURITY_MAJOR_1=RESOLVED, SECURITY_MAJOR_2=RESOLVED, B2_LIVE_THREAD_SECURITY=PASS를 기존 버전의 판정으로 보존했다. 이번 B.2.3 독립 판정은 PENDING_REVIEW다.

| 확인 | 증거 |
|---|---|
| 미승인·만료·다른 원장 재사용 차단 | 로컬 thread fixture 일반 15개 및 최적화 15개 통과. 구버전 fixture의 오류 코드 기대는 기존 일반 오류에서 의도적으로 노출된 PROVIDER_TIMEOUT으로 정렬했다. 중단·권한·비용 검사 조건은 유지했다. |
| 스레드 소유권, 재사용, 권한 폐쇄 | 동일 작업 스레드에서 정상·예외·취소 종료 뒤 네트워크 권한이 남지 않는다. 새 승인 세션의 모의 HTTP가 진행될 때 이전 세션의 보류 작업은 별개다. |
| 새 시간 제한에 따른 늦은 응답 | 요청 기한 이후 HTTP 200을 반환하도록 했으나 완료·토큰·Trace에 반영되지 않았다. 승인 만료와 대기 중 취소도 같은 종료 경계를 확인했다. |
| 비용·중복 | 승인된 요청만 이중 원장 예약 후 HTTP에 진입한다. 기존 슬롯의 중복 예약 차단과 예산이 부족한 경우 신규 슬롯 0건을 확인했다. 타임아웃 뒤 추가 호출이 없고 FAILED 슬롯의 예약은 유지된다. |
| 파일 검증·Windows 정적 경계 | 일반 21개, -O 21개 통과. 무해한 추가 파일·모듈명·누락된 Manifest·해시·링크·동일 바이트 파일 교체를 검사했다. 검증기는 B.2.2와 SHA-256이 같고 Windows 경로와 핸들 메타데이터 모의 검사도 유지된다. |
| 브라우저 미승인 LIVE 차단 | 정식 Chrome에서 사용 전 승인과 QA 실행의 활성화 차단을 확인했다. 신규 실제 평가 원장과 실제 API 요청은 0건이다. |

증거는 evidence/thread_b2/trace_evidence.json, evidence/thread_b2_optimized/trace_evidence.json, evidence/security_normal.json, evidence/security_optimized.json, evidence/delay_candidate.json, evidence/ui_gate.json에 있다. 기존 승인 SQLite나 키 원문을 조회하지 않았다. 시험용 SQLite는 임시 공간에 생성한 합성 승인만 기록하고 폐기했다.
