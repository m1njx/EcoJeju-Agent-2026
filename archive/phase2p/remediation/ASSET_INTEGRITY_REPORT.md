# 자산 보존 확인

작성 시각: 2026-11-12T13:02:48.416121+09:00

공식 데이터 NO_GO / 필수 인정 UNKNOWN / 새 코드 독립 감사 PENDING_REVIEW / LIVE_SMOKE_TEST_PENDING. Antigravity CLI·실제 LLM·유료 API·Git push·제출·UI 개발은 수행하지 않았다.

작업 전 전체 프로젝트 및 Playbook의 일반 파일 SHA-256을 evidence/baseline.json에 고정했다. 수정한 기존 파일은 아래 허용된 Codex 소스뿐이다.

- phase1p/ecojeju/__init__.py
- phase1p/ecojeju/engine.py
- phase1p/verification/oracle.py
- phase1p/verification/write_report.py
- phase2p/ecojeju_agent/__init__.py
- phase2p/ecojeju_agent/interpreter.py
- phase2p/ecojeju_agent/providers.py
- phase2p/ecojeju_agent/runtime.py
- phase2p/ecojeju_agent/tools.py
- phase2p/ecojeju_agent/validation.py
- phase2p/generate_evidence.py
- phase2p/write_completion.py

Phase0 일반 파일254개(원본과 Codex 반례 감사 포함), Playbook262개, 기존 테스트·역사 보고서·FILE_INDEX·증거는 보존됐다. 원래 반례는 실행 출력 위치만 메모리에서 재지정했으며 소스 파일은 동일하다. data/raw 승격·원본 CSV 수정·공통 코드 수정은 없다. 심볼릭 링크와 디렉터리 메타데이터는 일반 파일 바이트 해시 범위에서 제외한다.

새 산출물은 phase2p/remediation에만 작성하고 pytest fixture는 /private/tmp에 격리했다. 허용되지 않은 기존 변경·새 프로젝트 파일은 검사에서 거부한다. 상세는 evidence/integrity.json을 따른다.
