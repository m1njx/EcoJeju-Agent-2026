# 작업 스레드 권한·보안 자체 감사

동결 B.1의 `run_live()` 경로에서 모의 HTTP 전송이 1회 원장에 예약된 뒤 작업 스레드의 실제 정책 검사에 걸렸습니다. 임시 테스트 전용 원장과 로컬 DNS 스텁만 사용했습니다. B.2에서 동일 경로의 요청별 허용 범위를 적용하니 작업 스레드가 정책을 통과하고, 검증된 Tool과 Finish가 실제 계산을 완료했습니다.

B.2의 권한은 사용자/문항 승인과 두 원장 예약 이후의 HTTP 콜백에만 연결됩니다. 권한 값은 실행 스레드를 검사하고, 질문 범위가 끝나면 스레드 공유 취소 신호를 설정합니다. DNS와 소켓 연결에서 만료를 다시 확인합니다. 작업이 끝난 뒤나 복사된 컨텍스트를 다른 스레드에서 실행할 때 가드가 차단합니다. 진행 중 이미 연결된 소켓이나 서버 사용량까지 소급 취소하는 기능은 없습니다.

|대표 회귀 체크|결과|
|---|---|
|unapproved_product_stops_before_transport|PASS|
|expired_product_stops_before_transport|PASS|
|A_quantity_then_population|PASS|
|B_cleanhouse_then_center|PASS|
|C_D_parallel_limited_then_single_region|PASS|
|E_unsupported_then_new_question|PASS|
|used_[식별자 비공개]|PASS|
|concurrent_sessions_keep_separate_ledgers|PASS|
|transport_error_halts_only_own_session_and_cleans_scope|PASS|
|thread_ownership_reuse_and_exception_cleanup|PASS|
|cancel_revokes_permission_in_delayed_worker|PASS|
|expiry_checked_before_callback|PASS|
|expiry_checked_again_at_resolver|PASS|
|non_model_destination_blocked|PASS|
|missing_credential_scope_blocks_capture|PASS|

이 체크는 일반 및 `python -O`에서 각각 15 PASS입니다. 배포 보안의 일반 및 최적화 루틴은 각각 19, 19 PASS입니다. 외부 SHA, 배포 Manifest 누락, 파일 집합 및 바이트 해시, 무해한 미등록 파일, 링크·파일 교체와 Windows 시각 차이 fixture를 검사했습니다. B.1 Windows 검증기 해시는 동일합니다. 기존 Candidate B Major 두 건 상태는 RESOLVED이며 B.2 독립 회귀는 PENDING_REVIEW입니다.
