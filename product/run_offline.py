"""RC5는 프로젝트 모듈을 여기서 import하지 않는다. 독립 검사기를 사용한다."""
import sys
sys.stderr.write('RC5_EXTERNAL_VERIFIER_REQUIRED: use the trusted external verify_release.py with python -I -S and the independently trusted manifest SHA-256.\n')
raise SystemExit(2)
