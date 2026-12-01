# 신규 반례 검증

신규 pytest **93 PASS / 0 FAIL / 0 SKIP**. 순수 계약 함수와 실제 Runtime/다운로드를 분리해 검사했다. 원본 QA는 수정 전83/4, 수정 후87/0이며 새로운 독립 감사 수행이 아니라 MAIN의 원본 재실행이다. 최종 신규/원본 QA에는 과거 Synthetic Registry 호환 플러그인을 적용하지 않았다.

| 요구 범주 | 실제 검사 |
| --- | --- |
| 운영시간/등록/지역 분포/인구/면적/비율 | 원문 슬롯 보존과 올바른 상태·Metric 대조 |
| 시설/Source 변경 | A시간을 B시간으로 치환 불가, 유효한 다른 Source도 거부 |
| 실제 지역/조건 | 한림읍 조건 제거·애월읍 변경·전체1294 위장·행 참조 누락·분모/해시 변조 거부 |
| Metric/연산/단위 | count→hours, 시간 합계/평균, 인구+시간, 지역별 시간 미지원 |
| Finish/Call/과거 결과 | 다른 질문 Result ID·변조 call_id·Finish·손상 Trace 거부 |
| 다운로드 | 지표/SourceLabel/원문/answer 변조 거부, 미지원 상태 행과 무수치 확인 |
| 별칭/어순/조건 역할 | 영업시간/개방시간/OPENINGHOURS, 띄어쓰기·어순, 명시적 제외/컬럼 부재의 유효 count |
| 메타모픽 | count 요청을 hours로 바꾸면 기존388 완료 재사용 불가, 지역 변경 시 과거 결과 재사용 불가 |
| 결정성 | 동일 질문의 intent/plan/answer 동일, 실행 nonce는 고유 |
| python -O | 신규10 명시 검사·독립 QA17 명시 검사 모두 PASS |

필수30개 범주는 tests/test_query_contract.py의 파라미터화된93개 사례와 verify_optimized.py에 포함된다. 테스트 입력·기대값을 수정하거나 기존 QA 실패를 삭제하지 않았다. 새 입력의 미해석 조건은 성공으로 가정하지 않는다. 복합 질문은 지원된 Source 필드와 미지원 요구를 설명하지만 부분 수치를 자동 계산하지 않는 보수적 정책이다.

실제 명령: `python3 -B phase5_data_expansion/query_contract_remediation/run_checks.py new`, `python3 -B phase5_data_expansion/query_contract_remediation/run_checks.py qa-after`, `python3 -B phase5_data_expansion/query_contract_remediation/run_optimized.py`. XML/exit code는 evidence/*_run.json과 *.xml에 있다.
