# 자산 보존

작성: 2026-11-12T13:57:11.887140+09:00

공식 데이터 NO_GO / 대회 필수 인정 UNKNOWN / 실제 LLM LIVE_SMOKE_TEST_PENDING / 새 코드 독립 검증 PENDING_REVIEW.


작업 전 프로젝트·Playbook 일반 파일 SHA-256을 evidence/baseline.json에 고정했다. 변경은 interpreter.py, providers.py, runtime.py 세 Codex 소스뿐이고 신규 실행 코드는 metrics.py다. 신규 보고·테스트·증거는 remediation2 아래에만 생성했다.

Phase0/과거 Codex 감사/실제 Antigravity 감사·테스트·이전 FAIL·기존 Codex 테스트/보고서·CSV 원본은 바이트 해시를 보존했다. 공통 Playbook은 작업 전후 차이가 발견되어 전체 보존을 확인하지 못했다. 변경 경로는 evidence/playbook_difference.json에 기록한다. 이번 코드·명령은 공통 폴더를 쓰지 않았으나 변경 주체는 미확정이며 임의 복원·수정하지 않았다. 자산 게이트는 BLOCKED_SHARED_ASSET_CHANGED다. data/raw 승격·Git push·원격 업로드·제출·유료 API는 없다. 상세 기존 파일 개수와 검사는 evidence/integrity.json을 따른다. 심볼릭 링크·디렉터리 메타데이터는 이 일반 파일 해시 감사 범위 밖이다.
