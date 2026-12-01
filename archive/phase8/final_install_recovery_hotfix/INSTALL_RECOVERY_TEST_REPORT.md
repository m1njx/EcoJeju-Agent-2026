# 설치 복구 회귀

`python3 -X utf8 -I -S phase8/final_install_recovery_hotfix/tools/recovery_tests.py`: A 최초 설치, B 정상 재실행, C 빈 경로, D 필수 파일 누락, E 중단 staging, F Manifest 존재·파일 손상, G 남은 staging, H 권한/잠금 오류 모의, I 사용자 파일 보존, J 반복 재실행, 독립 QA 반례, 링크 차단 총 12개 조건 통과 (`evidence/recovery_tests.json`). 경로에 한글과 공백이 포함된 임시 디렉터리를 사용했다.

`qa_reproduction_after.py`는 실제 런처 진입 경로에서 기존 반례 복구 및 파일 보존을 확인했다. `hard_interrupt_test.py`는 staging 단계에서 프로세스를 실제 강제 종료한 후 재실행과 기존 내용 보존을 확인했다. `interruption_test.py`는 KeyboardInterrupt 처리도 확인했다. H는 Python `PermissionError` 주입이며 실제 Windows 파일 잠금·NTFS 권한 시험은 아니다. 기존 staging·불완전 파일은 삭제하지 않으므로 담당자가 확인 후 정리해야 한다.
