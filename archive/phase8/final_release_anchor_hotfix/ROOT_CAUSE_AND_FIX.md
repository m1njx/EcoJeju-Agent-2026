# Anchor 불일치 원인 및 수정

Phase 8.20 부분 설치 복구에서 런처를 `2a6cf28300dea7dfc548828472f3cfabc4fa82de181c9bd7002e04af70363fe1`에서 `0ade2429f5fd43f79833d13688b0a9da7d6da53aa6f16926addf1c93e4ae7bd3`으로 수정하고 배송 Manifest의 런처 항목만 갱신했다. 이전 Anchor를 그대로 보존하여 Anchor의 런처 해시가 이전 값을 가리켰다. QA가 실제 실행 실패나 공격 성공을 확인한 것은 아니다.

새 ZIP의 런처는 Phase 8.20 승인된 작업 사본과 바이트가 같고 이전 버전과의 diff도 Phase 8.21 독립 QA `launcher.diff`와 완전히 일치했다. 런처 자체는 수정하지 않았다. Anchor는 Manifest에 포함되므로 순환 참조를 피하기 위해 런처 확정 → Anchor의 런처 해시 갱신 → 배송 Manifest의 모든 파일 해시 갱신 → 패키징 후 실제 ZIP에서 세 값과 모든 Manifest 항목 검사 순으로 처리했다. 빌드 스크립트는 이를 강제한다. 런타임 검증기는 변경하지 않았다.
