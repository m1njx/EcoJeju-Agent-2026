# 프로세스 소유 및 종료

기존 Job Object의 생성·할당·finally 핸들 종료를 유지했다. 기존 종료 코드는 자신이 Popen으로 만든 PID 트리만 대상으로 하며 포트 번호를 기준으로 임의 프로세스를 죽이지 않는다. Windows Job 할당 실패 및 종료 예외 시 핸들 닫기는 모의 시험으로만 확인했다. 실제 Windows Job Object, 콘솔 Ctrl+C, CMD 배치 종료 프롬프트와 포트 점유 상태는 NOT_VERIFIED다.
