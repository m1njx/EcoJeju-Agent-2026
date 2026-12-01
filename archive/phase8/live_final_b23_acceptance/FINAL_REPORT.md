# Candidate B.2.3 실제 GPT LIVE 최종 E2E

**최종 판정 FAIL · Q08 PASS · Q09 Major로 추가 호출 중단 · 제출 NOT_READY**

동결된 B.2.3의 외부 신뢰 SHA-256과 Antigravity의 동일 해시 보안·제품 PASS를 확인했다. 공식 검증기를 거친 새 Mac 프로필에서 Chrome의 제품 UI로 신규 승인 원장 하나를 활성화했다. 승인 전 제출 시 실제 모델 요청과 원장 생성이 모두 0건이었다. 실제 GPT 실행은 Q08부터 시작했다.

| 검증 | 결과 |
| --- | --- |
| Q08 지역별 재활용 | PASS. 3,753개, 26지역, 1,294 등록행. 화면, 원본 Oracle, CSV 일치. 실제 HTTP 200 세 건, catalogue → aggregate → finish, Trace와 다운로드 5종 확인. |
| Q09 지역별 종량제 | FAIL. 실제 HTTP 200 세 건 및 사용량 수납 이후 앱이 결과를 차단했다. 원장 중단 코드 LEGACY_QUANTITY_COMPLETION_INVALID. 결과와 다운로드가 발행되지 않았다. |
| Q10~Q12 및 Q01~Q07 | 미실행. Q09에서 원장이 HALTED로 닫혔다. 추가 유료 호출과 자동·수동 재시도는 0회다. |
| 비용 | 6/30요청 · 14,358토큰 · 최대 로컬 예산 USD 2.00 중 USD 0.0334432 예약 · 사용량 기준 USD 0.0031576 추정 · 계정 실제 청구액 미확인. |
| 브라우저와 세션 | JavaScript/콘솔 오류 0건. Q09 오류 화면에서 Q08 결과가 남지 않았고 OFFLINE 결과로 자동 전환되지 않았다. 검증 서버는 종료했고 포트 반환을 확인했다. |
| 무결성 | Baseline A부터 B.2.3까지 7개 동결 목록의 4,020건 SHA-256 재검증 통과. 대상 독립 감사 보고서 2개 해시도 작업 전후 동일했다. |
| Windows · 대회 제출 | Windows DEFERRED_BY_USER. 제출 NOT_READY. 자동 제출 0건. |

Q08 실응답 3건은 기존 10초 소켓·12초 응답·45초 루프 정책 내에서 수납됐다. Q09의 실패는 이 실행에서 기록된 소켓·응답·질문 제한 코드와 다르다. 세 응답은 모두 사용량과 함께 원장에 수납됐다. UI는 내부 비완료 코드들을 하나의 일반 오류로 변환하며 실패 Trace를 발행하지 않으므로, 세 번째 응답 처리 이후 실패한 정확한 검증은 미확인이다. Q09의 새 로컬 대조와 범위는 TIMEOUT_AND_LATENCY_AUDIT.md에 있다.

검증에 사용한 ZIP SHA-256은 `8705d0ddbda0ce53674fbca4691358c3eaef091e0296f5bcca81cdd4592f5a2e`다. 실행 증거는 `evidence/real_live/`, 사전 점검 보고서 원본은 `evidence/preflight_reports/`에 보존했다. 실행 명령은 `python3 -B tools/launch_live.py`, `python3 -B tools/live_browser.py`, `python3 -B tools/collect_live.py`다.
