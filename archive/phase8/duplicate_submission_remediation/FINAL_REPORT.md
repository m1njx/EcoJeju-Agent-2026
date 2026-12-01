# Phase 8.10 중복 제출 수정 결과

**자체 검증 PASS. 실제 OpenAI 요청 0회.** 실제 Chrome에서 단일·더블·3회 클릭 50건이 각각 논리 실행 1건으로 완료됐다. 전체 정상 모의 Tool 요청과 비용 예약은 각각 150건이고 중복 예약은 0건이다. [Chrome 시험](CHROME_DOUBLE_CLICK_TEST.md)

| 반복 시험 | 통과 | 실제 클릭 | 논리 실행 | 정상 모의 예약 | 중복 예약 |
| --- | ---: | ---: | ---: | ---: | ---: |
| T1 단일 클릭 | 20/20 | 20 | 20 | 60 | 0 |
| T2 빠른 더블클릭 | 20/20 | 40 | 20 | 60 | 0 |
| T3 빠른 3회 클릭 | 10/10 | 30 | 10 | 30 | 0 |

일반 반복은 결과 게시와 5개 다운로드 버튼을 확인했다. 단일 3회, 더블 20회, 3회 클릭 10회에서 5종 파일을 실제로 내려받아 원문·형식·수치와 Trace를 대조했다. 해당 매트릭스의 내려받은 파일 검증 건수는 165개다. [단일](evidence/chrome_matrix-single.json) · [더블](evidence/chrome_matrix-double.json) · [3회](evidence/chrome_matrix-triple.json)

## 확인된 원인과 변경

기존 Streamlit 폼은 중복 이벤트를 같은 제출로 식별할 서버 ID가 없었다. 기존 원장은 이미 등록된 시도 안에서 요청 중복을 막지만 첫 시도가 끝난 뒤 같은 UI 신호의 새 실행을 구분하지 못했다. 제출 세대와 서버 발급 ID를 추가하고 이 ID를 화면 게시와 SQLite 질문 등록에 연결했다. 워커는 rerun과 별개로 실행되고, 완료·취소는 현재 소유 작업에만 반영된다. [원인](ROOT_CAUSE_ANALYSIS.md) · [설계·변경 파일](IDEMPOTENCY_DESIGN.md)

과거 결과 미게시 1건의 내부 예외와 Q09의 과거 실제 LIVE 실패 원인은 `UNKNOWN`이다. 과거 유료 중복·청구는 `NOT_VERIFIED`다. 이번 증거는 모의 전송에서의 등록·예약·게시 안전성을 입증한다.

## 추가 검증

- Chrome 경계 체크포인트 12개 통과. 재실행·다른 두 세션·취소·실패 후 새 승인·타임아웃·늦은 응답·Q08→Q09→인구를 검증했다. 편집 취소는 1440·390·375px에서 확인했고, 승인 없는 LIVE와 명시적 동일 질문 재제출도 확인했다. [경계 증거](evidence/chrome_faults.json) · [화면 제어](evidence/chrome_controls.json)
- OFFLINE·MOCK LIVE 각 12문항 통과. Q03 `SOURCE_PARALLEL`, Q06 맥락, 수량 3,753·2,603·188 및 인구 43행과 시별 합계 일치. [제품 회귀](PRODUCT_REGRESSION.md)
- 정식 배포 검증 일반 66/66, `python -O` 66/66. 동시성·승인 가드 각 17/17, 불일치 파일 차단 4/4. 동결 체크섬 4,018개와 DIAG 외부 신뢰 해시 일치. [보안 회귀](SECURITY_REGRESSION.md)

## 게이트

| 항목 | 판정 |
| --- | --- |
| `DOUBLE_CLICK_ROOT_CAUSE` | `CONFIRMED` |
| `DUPLICATE_SUBMISSION_FIX` | `PASS` |
| `COST_RESERVATION_IDEMPOTENCY` | `PASS` |
| `CHROME_UI_REGRESSION` | `PASS` |
| `SECURITY_REGRESSION` | `PASS` |
| `REAL_CHROME_GPT_LIVE` | `NOT_RUN_PENDING_APPROVAL` |
| `SUBMISSION_READINESS` | `NOT_READY` |

격리된 개발 작업 사본 매니페스트 `dcd483e8b0a9743622f7b6f87b55df7cb592d2973f50f31e7567f69732c516ac`. 동결 릴리스는 그대로 유지했고 최종 제출 ZIP은 제작하지 않았다. 변경분 독립 QA는 `PENDING_REVIEW`다. Windows 실기기 검증은 보류 상태다. [독립 QA 인계](GEMINI_QA_HANDOFF.md) · [후속 LIVE 계획](LIVE_RETEST_PLAN.md) · [판정 원본](status.json)
