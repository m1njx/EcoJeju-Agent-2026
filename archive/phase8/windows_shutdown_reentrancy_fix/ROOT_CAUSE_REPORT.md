# 중복 SIGINT 원인

독립 Codex QA의 실제 반례 코드를 복사하고 실패 ZIP에서 비밀키를 제외한 런처만 추출해 실행했다. 첫 SIGINT 후 자식이 SIGTERM을 무시하고 리스닝하는 동안 두 번째 SIGINT를 주자 부모 130에도 자식과 포트가 남았다 (`evidence/red_double_signal.json`). 첫 인터럽트 처리의 `run_wait`는 SIGTERM만 임시 무시하고 `_stop_owned_tree`의 최대 12초 wait을 수행했다. 이 중 두 번째 SIGINT가 KeyboardInterrupt를 다시 일으키면 강제 종료 코드에 도달하지 못하는 흐름이 실제로 재현됐다. Windows Job 핸들에 관한 동일 현상은 실기기 미확인이다.

수정본에서는 종료 요청 또는 예외로 정리할 때에만 SIGINT/SIGTERM을 임시 무시하고, 소유한 자식에 종료 요청 후 제한 시간 대기와 강제 종료를 시도하며 finally에서 Job을 닫고 기존 핸들러를 복원한다. SIGINT를 영구적으로 무시하지 않는다. POSIX 프로세스 그룹은 SIGTERM·2초 대기 뒤 finally에서 SIGKILL을 시도하고 2초 이내 자식 대기를 확인한다. Windows는 소유 PID 트리에 대한 taskkill 시간 상한 3초, 자식 대기와 kill 후 대기 각 2초, 마지막 Job 핸들 정리를 사용한다. OS 또는 권한이 종료를 보장하지 않는 경우까지 성공을 보증하지 않는다.
