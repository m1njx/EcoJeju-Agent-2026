# 비진단 최종 릴리스 준비 결과

**비진단 B.2.3 작업 사본과 무과금 검증을 완료했다. 실제 Chrome GPT LIVE 재시험과 최종 릴리스 확정은 별도 신규 승인 대기다.** 원본 B.2.3이나 DIAG, 공개 데이터, 기존 승인 원장은 수정하지 않았다. 새 제출 ZIP·최종 PDF를 생성하거나 Windows 테스트를 시작하지 않았다.

| 검증 | 결과 |
| --- | --- |
| 작업 사본 | B.2.3 배포 외부 SHA-256과 정식 검증기 그대로. 진단 훅·저널 전달 없이 114개 payload 검증 |
| DIAG 차이 | 공통 14개 파일 수정, 진단 모듈 1개 추가, 삭제 0개. 관측 훅과 버전·런처 차이를 실제 코드에서 확인 |
| 동일 모의 응답 | 완료 9개, 추가 오류 2개, 타이밍·승인 15개에서 결과 일치. 실제 LIVE 동등성 미검증 |
| 정식 제품 회귀 | 일반 모드 66/66, python -O 66/66. 각각 실패·오류 0건 |
| 실제 Chrome 무과금 | OFFLINE·MOCK LIVE 각 13개 사례. 고유 사례의 다운로드 130개 검증. 미승인 질문과 승인 생성 차단 |
| API | 0회. 기존 DIAG의 30회 원장은 재사용 없음 |
| Windows wheelhouse | Windows x64 CPython 3.12.16에 대해 해시·버전·태그·의존성 38개 정적 확인. Windows 실기기 보류 |
| 최종 문서 | 기존 PDF 렌더 검토, 공개 출처 4개와 제공기관·실제 자료 시점·포털 이용조건 재확인, 편집 초안 작성 |

Chrome 첫 실행이 하네스 시간 제한에 도달해 두 구간의 증거를 대조했다. 무과금 폼 재시도 11회가 있었다. 실제 LIVE 계획은 첫 실패의 원장·화면·결과 근거를 남긴 뒤 중단하도록 구성했다. 30회 이내 실행안은 Q09 단독, Q08→Q09, 인구 전환, 나머지 Q01~Q12 순서이며 A~C에서 실제로 확보한 문항을 D에 다시 합산한다.

DIAG에서 과거 Q09는 재현되지 않았으며 하위 오류가 없는 과거 비진단의 실패 이유는 UNKNOWN이다. 이번 무과금 동작은 제출 승인 근거를 대신하지 않는다. 새 승인 후 **이 비진단 해시**로 실제 Chrome LIVE를 확인하고, 이후 최종 PDF와 Mac·Windows 공통 바이트의 제출 ZIP을 확정한다. 이 단계의 수동 독립 검증은 PENDING_REVIEW다. 기존 동결 릴리스 4,020건과 DIAG 외부 해시가 일치했다.

[DIAG 차이와 로컬 타이밍](DIAG_DIFFERENTIAL.md) · [Chrome 결과](BROWSER_PREFLIGHT_REPORT.md) · [승인 범위 및 실행 계획](CHROME_LIVE_APPROVAL_PLAN.md) · [PDF 편집 준비](PDF_EDITORIAL_PREPARATION.md) · [Windows 인계 준비](WINDOWS_HANDOFF_PREPARATION.md) · [최종 후보 게이트](RELEASE_GATES.md)
