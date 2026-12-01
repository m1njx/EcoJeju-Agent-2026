# 무결성 검사 자체 테스트

신규 고유 60개: **60 PASS / FAIL0 / ERROR0**. 같은 60개를 python -O에서도 전부 통과했다. 이를 120개 고유 테스트로 더하지 않는다. unittest의 명시적 비교와 별도 최적화 subprocess 종료 코드를 사용했다.

```sh
python3 -I -S -B phase6/release_candidate_rc3/tests/test_integrity.py
python3 -I -S -O -B phase6/release_candidate_rc3/tests/test_integrity.py
```

일반 텍스트·JSON·디렉터리·일반 파일 링크/FIFO fixture, 정상 ZIP/배포 사본만 사용했다. 추가/누락/변조·Manifest hash·중복키/중복경로·빈 목록·잘못된 타입·추가 빈 디렉터리·캐시/venv·symlink/hardlink/비정규 파일·읽기 실패·출력 중첩/덮어쓰기·독립 표준라이브러리 시작·프로젝트 import 순서·비밀 없는 환경을 검사했다. 정상 사본에서 정책 파일을 삭제하거나 일반 문서를 추가했을 때 실행 함수 호출0을 확인했다. 공격용 모듈·새 실행 페이로드·우회 시연은 수행하지 않았다.

초기58개가 모두 통과한 뒤 최상위 stdlib import 제한과 정상 payload 검사 후 미로딩 확인2개를 더해 최종60개를 실행했다. 반복 검사를 이중 집계하지 않는다. 실제 키를 비교하는 검사는 금지되어 실시하지 않았다. 합성 환경 Spy로 금지 키 항목과 전체 환경 복사 인터페이스가 요청되지 않는지 확인했다.

권한/플랫폼 때문에 차단된 필수 검사는 없다. 공격 모듈 표식 실행과 동시 권한 장악 시연은 사용자 금지 범위이므로 미수행이다. 실제 결과는 evidence/integrity_tests.json·integrity_optimized.json·각 log다.
