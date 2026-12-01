# 종료 수정과 안전 범위

실제 변경은 `launch_product.py`의 `_stop_owned_tree`와 `run_wait`; 그 외 RELEASE_ANCHOR와 DELIVERY_MANIFEST만 갱신했다. 정상적으로 실행 중인 서버를 위한 대기는 계속 유한한 0.25초 반복이다. 정리 중 예외에도 POSIX 강제 종료를 finally에서 시도하고 오류를 숨기지 않는다. Windows Job 할당 실패 및 cleanup 예외 후 핸들 정리 흐름은 모의 시험했다.

소유한 프로세스 그룹/Popen PID 또는 Job만 다루고 포트 기준의 무관 프로세스 종료는 하지 않는다. 다만 OS별 PID 재사용, Windows Job 할당 이전의 짧은 경합, Windows 실제 콘솔 신호·Job 핸들·잠금·권한 정책은 Mac만으로 보증할 수 없어 Windows 실기기 재검증이 필요하다. `verify_release.py`의 서버 수명 중 communicate 및 자체 종료 경로는 변경하지 않았고, 외부 부모의 그룹/Job 정리와 함께 Windows에서 확인해야 한다.
