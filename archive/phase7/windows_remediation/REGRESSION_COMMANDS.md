# 실제 실행 명령과 범위

- tools/wheel_audit.py: 원본36개 핀 보존,Windows3.12.16 x64 markers/태그/Requires-Python/전이46개 평가. 최초36wheel 검사에서는2개 누락을 INCOMPLETE로 기록했고 보완 후38개 폐쇄를 확인했습니다.
- tools/lock_wheels.py: 공식 PyPI38개 파일 metadata hash와 실제wheel SHA 대조. 전역인증서/환경을 변경하지 않고 스크립트 한정 certifi CA로 TLS 검증을 유지했습니다.
- evidence/pip_download_command.json, windows_extra_command.json: 실제 pip download 모든 타깃 옵션·index·입출력 경로.
- evidence/hash_install_validation.json: 실제 offline target pip install --dry-run --require-hashes 명령 및 잘못된hash 거절 명령. 설치·전역패키지 변경은 미수행입니다.
- `python3 -I -S tools/test_review_proposal.py` / `python3 -O -I -S tools/test_review_proposal.py`:28/28 PASS. 실제WinAPI 테스트가 아닌 Mac/합성metadata 검증입니다.
- `python3 -B tools/rerun_existing_security.py`: 원본Gemini 프로브를 새임시사본에서 허용범위 재사용. 외부원본payload hash 유지. 최초구문오류시도는evidence/draft_syntax_failure/에 보존했고 수정후 실제PASS로 기록했습니다. P3자체위조hash 실행은 미실행으로 구분했습니다.
- 검토 verifier `verify --package <실제새추출본> --manifest-sha256 ba09d163b0e687b778bcacbfce4723f1fca28df27148e724bbac1ad93cbc0f5b --multi-source --no-live-api` 정상66 PASS. 동일경로 `-O -I -S`66 PASS; mac_runtime_optimized.log 및 optimized_runtime/verification.json 참조. 실제 절대경로/명령은existing_security_rerun.json에 보존했습니다. 현재Mac Python3.14.5의 기존라이브러리를 읽어 사용했고 설치·업그레이드/설정 변경을 하지 않았습니다. 새Mac청정설치나Windows 설치로 표현하지 않습니다.
- 최종 지원ZIP을 새임시폴더에 해제해49개 내부SHA 및38개 wheel 검사기를 재실행했습니다. 최종extract 결과는evidence/final_support_extraction.json입니다.

현재 변경이 없는 분석 엔진의 별도248개 전체 MAIN 테스트는 이번에 재실행하지 않았습니다. 실행하지 않은 전체회귀를 PASS로 합산하지 않습니다. 기존 배포66개와보안프로브·변경직접관련28개를 보고합니다. 실제Windows/최신제품Live/새변경독립QA는 미수행입니다.
