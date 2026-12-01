# 제출 구성 검토

공식 [DAKER 대회 안내·규정](https://daker.ai/hackathons/jeju-ai-bigdata-agent-challenge)의 필수 최종 ZIP 구성은 실행 소스, 실행환경·매뉴얼, 데이터 활용 명세, 결과 설명자료 네 가지다. 사용자가 지정한 `/public/...tab=rules` URL은 도구에서 직접 열리지 않았지만 같은 공식 대회 페이지의 규정 본문은 확인했다.

| 필수 항목 | 새 ZIP 안의 실제 위치 | 상태 |
| --- | --- | --- |
| 실행 소스 | `EcoJeju_Agent_Candidate_B_2_3/EcoJeju_Agent_Candidate_B_payload.zip` 안의 `phase1p/`, `phase2p/`, `phase3p/`, 검증·Tool 코드 | 포함; 검증기가 추출·검증 후 실행 |
| 실행환경·매뉴얼 | 루트 `EVALUATION_PACKAGE_README.md`, `EVALUATION_KEY_README.md`, `Start_Evaluation.cmd`; 배포 폴더 `START_HERE.md`; payload의 `requirements.txt`; `Offline_Wheels/` | 포함; 결과자료 링크와 Windows 종료 안내 추가 |
| 데이터 활용 명세 | payload 안 `DATA_PROVENANCE.md`, `DATA_LICENSE_REGISTER.json`, `SOURCE_REGISTRY.json`, `LICENSE_AUDIT.md` 및 루트 결과자료 4·10절 | 포함; 실제 데이터 출처와 제한 기재 |
| 결과 설명자료 | 루트 `RESULTS_EXPLANATION.md`, 1~11절 | 신규 포함 및 재추출 확인 |

구조상 네 항목이 존재한다. 내용의 대회 적격성 최종 판정은 운영진과 독립 QA 대상이다. 필수 자료 15110514의 제주데이터허브 LINK 관계와 공개 포털 원본은 기존 등록부에 근거한다. 2026-11-16 LINK 허용 회신은 사용자 전달 근거이고 원문 URL/문의 ID를 독립 확인하지 못했다. 이를 별도 사실로 고지했다.

공식 규정은 제주데이터허브 등 공공데이터 API 키의 제출을 금지하고 외부 AI 평가용 키에 한해 ZIP 제출을 허용하며 평가 후 폐기를 안내한다. 기존 비공개 평가 설정은 사용자 지시에 따라 내용 미열람 상태로 보존했다. 실제 키의 만료·범위·활성 여부와 키 항목 CRC는 NOT_VERIFIED이며 제출 전 사용자가 직접 확인해야 한다. ZIP은 암호화되지 않아 공개하면 안 된다. 실제 대회 제출은 하지 않았다.
