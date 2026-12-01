# 현행 계약 회귀 결과

| 실행 대상 | PASS | FAIL | ERROR | SKIP | 증거 |
|---|---:|---:|---:|---:|---|
| 현재 MAIN Phase7.4 단위 | 80 | 0 | 0 | 0 | evidence/unit.xml, unit.log |
| 현재 MAIN 활성 8모듈 | 248 | 0 | 0 | 0 | evidence/regression.xml, regression.log |
| 최종 ZIP 청정 venv 배포 계약 | 66 | 0 | 0 | 0 | final_verify66.log, verification66_final.json |
| 최종 ZIP python -O 배포 계약 | 66 | 0 | 0 | 0 | verify66_final_optimized.log, verification66_final_optimized.json |

위 검사는 중복 커버리지가 있으므로 서로 더해 독립 테스트 총수로 주장하지 않습니다. 기존54개 배포 검사를 삭제·skip·xfail·기대값 변경하지 않고12개를 추가했습니다. 추가 검사는 연도/월/계절·맥락 부재·검증된 맥락·위조맥락·필터보존·Provider/실제호출·plan/trace 해시·변조카드·병렬Oracle·품질·단일Source 맥락을 검증합니다. unittest의 assert 메서드를 사용하므로 -O에서도 의미 검사가 유지됩니다.

실행: `python3 tools/run_checks.py unit`, `python3 tools/run_checks.py regression`(이 폴더 기준). 추출본은 독립 외부 검사기의 `verify --package <payload> --manifest-sha256 <외부 기준> --output <새 경로>`를 `-I -S`와 `-O -I -S`로 실행했습니다. 정확한 절대 명령은 evidence/clean_commands_final.json 및 로그에 있습니다.

이전 문서 포함 전66PASS·중간 문서판66PASS·-O66PASS도 보존하되 최종 수치에 중복 합산하지 않습니다. 최초 브라우저는 서버 준비 전 접속 거절1회가 있었고, 초기 검사는 문서 동결을 위해 중단했습니다. 최종 기능 실패로 집계하지 않지만 raw로그/JSON을 보존했습니다.

## 이전 실패 이력

Phase7.3 48PASS/2FAIL, RC6.1 92PASS/7FAIL은 이번 작업에서 재실행하지 않았습니다. Gemini Phase7.4 NINE_FAIL_TRIAGE.md는9건 모두 무맥락 '두 도시'를 자동 선택하던 과거 계약과 현행 안전 계약의 EXPECTED_LEGACY_CONTRACT_CONFLICT로 개별 분류했습니다. 원본은 수정하지 않았습니다. 과거42개 UI/상태 계약·고정 해시·기존4FAIL 및QA 자기참조1FAIL도 소급 PASS로 바꾸거나 삭제하지 않았습니다. 현재 활성 목록과 역사적 전체 목록을 혼합해 가짜 전체 PASS를 만들지 않습니다.

실제 유료/공공데이터 API 요청0회. 처음 PyPI 의존성 설치는 실제 인터넷 다운로드로 수행했습니다. Windows 실환경·최신 제품 실제Live·독립 보안 QA는 미실행입니다.
