# EcoJeju-Agent 최종 보관 안내

2026-12-01 기준 개인 비공개 보관 사본입니다. 최종 실행 ZIP과 실행용 원본·가공 데이터는 Mac 프로젝트에 보존했습니다. 단계별 문서는 로컬 계정 경로와 이메일 등 개인 정보를 가린 사본입니다. 문서 본문에 남은 기존 실험 경로는 원본 프로젝트를 기준으로 하며 일부 상대 링크에 해당하는 원시 증거는 로컬에 있습니다.

| 경로 | 보관 범위 |
| --- | --- |
| `product/` | 최종 분석·Agent·Streamlit 소스, 데이터 계약·출처·패키지 명세, 디자인 리소스와 라이선스 |
| `delivery_reference/` | Windows/macOS 실행기, 정식 검증기, 배포 Manifest 및 의존성 명세 |
| `submission/` | 최종 기획 PDF 원본 바이트와 결과 설명자료 |
| `archive/` | Phase 0~8 주요 보고서, 선별 테스트 및 최종 폴더 정리 기록 |

## 주요 파일

- [최종 기획 PDF](../submission/EcoJeju_Agent_Final_Proposal.pdf)
- [결과 설명자료](../submission/RESULTS_EXPLANATION.md)
- [Phase별 개발 이력](DEVELOPMENT_HISTORY.md)
- [Phase 0 최종 보고서 사본](../archive/phase0/final/PHASE0_FINAL_REPORT.md)
- [최종 제출 패키지 독립 QA 사본](../archive/phase8/final_submission_compliance_fix/independent_final_qa/FINAL_PACKAGE_QA_REPORT.md)
- [최종 정리 기록](../archive/FINAL_CLEANUP.md)

## 보존 및 무결성

- 최종 기획 PDF SHA-256은 `89ddf388f955ca764b328bb7b04c83f25140c890f6265e3045ea01c8eead5afc`이다.
- 로컬에 보존한 최종 실행 ZIP의 SHA-256은 `4b0bcc86852f7d72e969afe321b50798643fb4e5e08b34c1a08615379d9b1d2a`이다. 평가용 키 설정이 동봉돼 원격 보관 대상에서 제외했다.
- Mac에서 원본 payload의 정식 `check-zip`을 일반·`python -O` 모드로 재실행했으며 각각 내부 파일 115개가 유효했다. 이 검증의 대상은 원본 payload이며 현재 저장소의 단독 실행을 검증한 결과는 아니다.
- 데이터 원본·가공 결과, 실제 키·환경설정·승인기록, 참가자 전용 자료, 과거 ZIP, 원시 로그, 휠과 캐시는 로컬에 남겨 두었다. 비밀 패턴이 탐지된 테스트 파일 1개도 이번 원격 보관 범위에서 제외했다.
- `PACKAGE_MANIFEST.json`과 `DELIVERY_MANIFEST.json`은 원본 배포 참고용이다. 현재 보관 사본은 필요한 데이터와 ZIP·오프라인 wheelhouse가 없어 단독 실행을 검증하지 않았다.

## 이번에 확인한 보관 파일

- 최종 제품 92개
- 실행 참고 9개
- 제출 산출물 2개
- 단계별 보고서 357개
- 개발 테스트 11개
- 정리 기록 1개
