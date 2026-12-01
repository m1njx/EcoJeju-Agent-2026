# Phase3-P 자산 보존 및 Playbook 관찰

작성: 2026-11-12T14:33:54.199879+09:00

기존 프로젝트 Phase0 285개·Phase1-P45개·Phase1-P.1 29개·Phase2-P174개·이전 승인 증거16개는 전후 경로·SHA가 모두 일치했다. 시작 기준은 artifacts/preservation_before.json, 종료 비교는 preservation_after.json이다. 일반 파일의 원문 bytes를 SHA-256으로 계산하고 숨김/캐시도 포함했으며 symlink/디렉터리 메타데이터는 제외했다. 과거 독립 PASS·FAIL·NO_GO·CSV·기존 테스트를 수정하지 않았다. 이번 생성 범위는 phase3p/뿐이다.

공용 Playbook은 시작670개→검사 시688개, 일치668개·내용 변경2개·신규18개·누락0개다. 변경 경로는 competition_playbook/intelligence/cache.py, scripts/benchmark_v411_memory.py다. 신규 경로는 preservation_after.json에 모두 기록돼 있다. v4.1.1 관련 파일명/보고서가 관찰되지만 파일 생성 주체·권한은 이 관찰만으로 확정하지 않는다. 전체 트리 불변 PASS는 선언하지 않으며 기존 PARTIAL을 유지한다.

핵심 헬퍼 core/contracts.py, harness/inspect.py, harness/data_quality.py는 이번 시작 및 원초262 기준과 모두 동일하다. 실제 SHA는 playbook_helper_hashes.json이다. Phase3 런타임은 Playbook을 import하지 않는다. 기존 보조 검산 전체를 실행하거나 공용 폴더에 쓰지 않았으며 원본 코드·seed·cache를 복원/수정/삭제하지 않았다. 필요한 보조 검산은 기존 표준 라이브러리 경로와 CSV 독립 파싱을 재사용했다. 코드 전체 복사·라이선스 미확정 코드 동봉은 없다.

이번에 일치한 짧은 구간을 과거 Playbook 전체 무결성 회복이나 작성자 규명으로 확대하지 않는다. 동시 변경이 더 진행되면 스냅샷별로 별도 기록해야 한다. 승인 포인터도 기존 공식 답변 반영 FILE_INDEX의 해시와 일치하는지 approval_pointer_integrity.json에서 확인했다.
