# 제출 구조 및 자체 검증 보고

실행 ZIP과 기획 PDF를 각각 별도 파일로 준비했다. 이 ZIP은 평문 평가용 키를 포함하는 비공개 산출물이며 독립 QA가 완료되기 전 Windows에 전달하지 않는다.

| 첨부란 | 파일 | 크기 | SHA-256 |
| --- | --- | ---: | --- |
| 실행 ZIP | `private/EcoJeju_Agent_Execution_PRIVATE.zip` | 1,135,523 bytes | `b60f3d997512a169e9641f119856d35bff4b39973d697f1249cab8a104288cf7` |
| 기획 PDF | `private/EcoJeju_Agent_Final_Proposal.pdf` | 227,141 bytes | `c4642963bf5d6cafac098f3b199dc990f7c308eed08441e0814283f120092054` |

기존 비공개 ZIP에서 최상위 제안서 PDF만 제거했다. ZIP 외부 13개 항목은 원본과 바이트가 일치하고 CRC·중복 검사를 통과했다. 내장 payload ZIP을 포함해 모든 하위 ZIP에서 PDF가 없음을 확인했다. 페이로드·검증기·Manifest·anchor는 원본 그대로다. 공식 `check-zip` 일반·`python -O`에서 모두 `VALID`, 115개 파일을 확인했다. 별도 PDF는 11쪽이며 원본과 해시가 같다. [파일 명세](EXECUTION_ZIP_MANIFEST.md) · [검증기 결과](verification.json)

제품 서버 측 credential context로 평가 키 설정 경로의 로딩과 TLS 설정을 확인했다. 검사에 필요한 0600 임시 파일은 테스트 종료 후 삭제했다. 실제 API 호출 0회. 원본 비공개 ZIP 및 PDF는 작업 전후 기존 해시와 같았다. Windows 실제 실행, 평가 기간 키 유효성 및 공급자 인증은 미검증이다. [키 보안 감사](EVALUATION_KEY_SECURITY_AUDIT.md)

| 게이트 | 상태 |
| --- | --- |
| 구조·자체 무결성 | PASS |
| 제품 키 로더 | PASS · API 인증 미검증 |
| 새 ZIP Gemini 독립 QA | PENDING_REVIEW |
| Windows 전송 | 독립 QA 전 보류 |
| 대회 제출 | 미실행 · 사용자 최종 승인 대기 |

LAN 전송 서버는 열지 않았다. 인증 없는 공유는 사용하지 않았다. [독립 QA 인계](GEMINI_FINAL_PACKAGE_HANDOFF.md)
