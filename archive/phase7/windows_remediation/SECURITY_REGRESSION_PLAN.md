# 보안 회귀 실행 결과와 Windows 재검증 명세

## 기존 독립 보안 상태 유지

원문: phase0/antigravity/reviews/candidate_b_security_gate/FINAL_SECURITY_AUDIT.md. 원본 B ZIP a7c92355... 대상으로 SECURITY_MAJOR_1=RESOLVED, SECURITY_MAJOR_2=RESOLVED, OVERALL_SECURITY_GATE=PASS_WITH_RISK입니다. 과거 동결 문서의 PENDING/UNRESOLVED는 당시 기록이며 수정하지 않습니다. 새 변경의 안전성은 별도로 평가합니다.

## Mac에서 실제 수행

- 검토 사본 단위28 PASS /0FAIL/0ERROR/0SKIP, python -O28 PASS. 정상114파일, 고정 외부hash 오류, 내용 변조, 누락파일, 동일 bytes 파일교체(열기 전/읽기 중), mtime을 복원한 내용변경, symlink/hardlink, Manifest 누락, native 정보 부족과 시각/ID/볼륨/크기/link 변경을 검사했습니다. Windows 케이스는 합성 metadata 계약 검사이며 실제 Win32 API 호출이 아닙니다.
- 기존 Gemini tests/run_security_probes.py를 읽기 전용 재사용했습니다. 새 임시 사본에 검토 verifier/bootstrap 및 그 사본의 test용hash만 적용하고 payload·외부 고정 Manifest SHA는 유지했습니다. 원본 테스트·QA 보고서는 수정하지 않았습니다. P0 정상 check-zip/check/66개 검증/5다운로드, P1A~P1D, P2A~P2C, P3의 실제 외부 고정hash 거절이 모두 통과했습니다.
- 원본 payload의 외부hash로 앱 import 이전 검증·스테이징이 완료됨을 확인하고서만 정상 Offline 분석을 수행했습니다. 검토 verifier의 python -O 경로에서도 기존 배포66개가0FAIL/0ERROR로 통과했습니다(evidence/mac_runtime_optimized.log). P1/P2 marker는 기존 Gemini의 무해 fixture를 그대로 재사용했으며 변조 코드 실행은0회입니다.
- **미수행**: P3의 '공격자가 자체 재계산한 hash를 신뢰하도록 실행'하는 부정 대조는 이번 우회 시연 금지에 따라 다시 실행하지 않았습니다. 기존 독립 결과를 참조합니다. 미수행을 PASS로 세지 않았고 전체 프로브 완주라고 표현하지 않습니다. evidence/security_rerun_summary.json에 범위/미수행을 명시했습니다.
- wheel 설치 normal dry-run0, 잘못된 hash dry-run1(거절), 별도 wheelhouse verifier 정상0/변조 fixture 거절1. 실제 설치/Windows 네이티브 실행은 아님.

## Windows에서 필요한 새 검사

| 검사 | 기대 결과 | 증거 |
|---|---|---|
| 원본114파일 진단 | 각SHA·크기·ID·시각 원문 확보 | COLLECT_WINDOWS_METADATA.json |
| 검토 verifier check / -O check | 실제 정상자료만 PASS | 원본B 고정 외부 Manifest SHA, 두 종료코드 |
| 읽기 중 쓰기/교체·링크 | OS 공유잠금이 거절하거나 검증기 FAIL | sharing violation 또는 안전한 오류, 원본복원 |
| ctime 의미 차이만 있는 정상파일 | ID·생성/수정/변경시각·hash 일치로 판별 | actual Win32/CPython metadata |
| 파일/Manifest 누락·변조·추가모듈 | import 전에 FAIL | child/marker실행0 |
| native API 실패·재분석 지점 | fail closed | 명확한 오류, 권한우회 없음 |
| offline hash 설치·pip check | 38개 실제 설치 및 의존성 정합 | stdout/stderr/버전/플랫폼 |
| B.1 통합 후 | 새 외부SHA와 출시경로·Mac회귀 재검증 | 신규 Gemini 독립검사 |

모든 변조/교체 검사는 운영자가 허용한 새 임시 fixture에서만 합니다. 사용자 원본·센터 정책·승인 원장·키·기존 서버를 변경하지 않습니다. 실제Windows가 없으므로 이 표를 실행완료로 보고하지 않습니다. 제안 변경 독립 QA=PENDING_REVIEW, 원본 보안 Major2건의 RESOLVED는 그대로입니다.
