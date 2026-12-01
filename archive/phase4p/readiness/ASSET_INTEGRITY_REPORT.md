# 자산 보존·동시 작업 분리

작성 2026-11-12T15:43:26.370453+09:00. 일반 파일 원문 bytes SHA-256을 시작/종료 비교했다. 숨김·cache 일반 파일 포함, symlink/디렉터리 메타데이터 제외다. baseline.json/preservation.json에 경로별 결과와 provider_diff.patch가 있다.

Phase0 313개, Phase1-P45개, Phase1-P.1 29개, Phase3-P100개는 경로·내용 모두 동일하다. Phase2-P174개 중 providers.py만 허용된 수정이며 기존 테스트·Runtime·Engine/Metric 코드는 보존했다. AGENTS.md와 공통 설정은 수정하지 않았다. 원본 CSV도 Phase0 해시 비교에 포함된다.

디자인 영역은 시작54→관찰85개, 내용 변경4·추가37개가 관찰됐다. 이 작업은 해당 영역에 쓰지 않았으며 동시 전담 작업과 별도 관리한다. Playbook은 시작741→관찰744개, 내용 변경28·추가3·누락0개다. 변경 주체는 이 해시만으로 단정하지 않는다. 공용 파일을 실행/수정/복원/삭제하지 않았고 기존 PARTIAL을 해제하지 않았다.

과거 감사 PASS/FAIL·이전 NO_GO·최신 한정 GO를 재작성하지 않았다. API 키·인증정보·전역 설정을 변경/발급하지 않았으며 로컬 테스트의 가상 환경변수만 격리 하위 프로세스에 사용했다. 새 출력은 readiness/에 한정했다. 기존 코드 스냅샷 사본 providers_before.py는 Codex 소유 파일의 감사 증거이고 제출물 동봉 판정이 아니다.
