# DAKER 공식 제출 구성 독립 확인

기준은 직접 읽은 [DAKER 공식 대회 규정](https://daker.ai/hackathons/jeju-ai-bigdata-agent-challenge)이다. 사용자가 지정한 `/public/...tab=rules` 주소는 도구에서 열리지 않아 같은 공식 대회 페이지의 규정 본문을 확인했다. 공식 최종 ZIP 네 항목과 별도 15쪽 이내 기획서를 요구한다.

| 공식 항목 | ZIP에서 직접 확인한 내용 | 판정 |
|---|---|---|
| A 실행 소스·Prompt·Tool/API·처리·모델 | payload `phase2p/ecojeju_agent/providers.py` 235행 이후 시스템 프롬프트 및 Responses 도구 호출, `phase2p/ecojeju_agent/`·`phase1p/ecojeju/`·`phase3p/`, `MODEL_AND_API.md`, `requirements.txt` | PASS — 구성 존재와 실행 검증 범위 |
| B 실행환경·매뉴얼 | 루트 `EVALUATION_PACKAGE_README.md`, `EVALUATION_KEY_README.md`, `Start_Evaluation.cmd`; 배포 `START_HERE.md`; payload `USER_GUIDE.md`, `.env.example`, 의존성; 38 wheel. Ctrl+C·조건부 Y/Enter·재실행·재접속을 두 README에 명시 | PASS — Windows 실제 동작은 별도 미검증 |
| C 데이터 활용 명세 | payload `DATA_PROVENANCE.md`, `DATA_LICENSE_REGISTER.json`, `SOURCE_REGISTRY.json`, `LICENSE_AUDIT.md`; 루트 `RESULTS_EXPLANATION.md` 13–24·65–69행. 4종 자료·출처·이용조건·전처리·외부 모델/오픈소스 고지 | PASS — 문서 구성; 제주데이터허브 LINK형의 대회 필수자료 인정은 사용자 전달 회신을 근거로 하며 원문 URL/문의 ID 독립 미확인 |
| D 결과 설명자료 | 실제 ZIP 최상위 `RESULTS_EXPLANATION.md` | PASS — 아래 실질 내용 확인 |

자료별 공식 페이지에서 현재 제공기관과 이용허락범위 ‘제한 없음’을 재확인했다: [제주시 클린하우스](https://www.data.go.kr/data/15110514/fileData.do), [서귀포시 클린하우스](https://www.data.go.kr/data/15056472/fileData.do), [재활용도움센터 API](https://www.data.go.kr/data/15109194/openapi.do), [행정안전부 인구](https://www.data.go.kr/data/3033254/fileData.do). 이는 해당 과거 스냅샷의 모든 제3자 권리 또는 LINK형 대회 인정 회신 원문을 독립 인증하지 않는다. 참가자 전용 데이터 목록으로 보이는 이름의 파일은 패키지 이름 검사에서 발견되지 않았으나, 이는 숨겨진 이름·모든 바이너리 내용을 증명하는 전수 판정이 아니다.

## 결과 설명자료 실제 위치

- 문제 정의·해결 전략: 5–7행. 아키텍처·Tool 흐름: 9–11행. 데이터·출처·품질·이용조건: 13–24행.
- 기능 및 5종 결과물: 26–31행. Windows 실측은 사용자 제공 요약이라고 33–35행·44행에서 출처와 한계를 표시한다. Q08/Q09/Q10/Q11 수치: 37–44행.
- 이전 Mac 검증과 이전 LIVE·사용자 전달 Windows 출처 구분 및 999 거절: 46–51행. Windows 3.12 전제·159.6초 관측·비용과 품질 제약: 53–59행.
- 제주빅데이터센터 활용: 61–63행. 사용 모델·개발 AI·API·오픈소스·외부 데이터 및 평가키 취급: 65–69행. 실제 구현과 향후 지도 등 계획을 구분하며 Multi-Agent, RAG, 예측을 구현했다고 주장하지 않는다.

[공식 규정](https://daker.ai/hackathons/jeju-ai-bigdata-agent-challenge)은 데이터 API 실제 키 포함을 금지하고 평가용 외부 AI API 키의 ZIP 내 제출은 예외적으로 허용한다. 문서는 외부 AI 평가용 설정, 비공개 전달, 평가 후 폐기를 고지한다. 실제 키 원문·활성·유효기간·범위는 확인하지 않았다.

## 문서 간 주의사항

- 별도 기획 PDF 8–9쪽은 Windows 실기기 검증이 확인되지 않았다고 쓴 이전 시점의 보수적 서술이고, 결과 설명자료 35·44행은 최신 Windows 사용자 전달 성공 요약을 쓴다. 동일 시점 사실처럼 읽으면 상충한다. 독립 Windows 원본을 확인하지 못했으므로 둘 중 최신 주장을 독립 실측으로 확정하지 않는다.
- 기획 PDF 9쪽의 ‘API 인증정보 … 배포 범위에서 제외’라는 포괄 표현은 평가용 키 설정이 포함된 현 비공개 ZIP의 README 및 결과 설명자료 69행과 문자 그대로 상충할 수 있다. ZIP 수령자에게 키가 포함될 수 있음을 분명히 안내해야 한다. 키 공개를 정당화하지 않는다.
- payload `LICENSE_AUDIT.md` 5행과 `MODEL_AND_API.md` 9행은 wheel 미포함·PyPI 최초 설치를 말하지만 실제 외부 배포 계층에는 Windows wheel 38개가 있고 루트 README·결과 설명자료는 이를 설명한다. `EVALUATION_KEY_README.md`도 키 미포함 구문이 있으나 루트 `EVALUATION_PACKAGE_README.md`가 해당 사항에 관해 우선한다고 명시한다. 이 세 곳은 과거 내부 배포 설명과 현재 외부 포장의 차이로 읽히지만 명확한 문서 불일치다. 내용이 올바른 현재 루트 안내가 있으므로 코드 결함으로 추정하지 않는다.

이 점들은 문서 정합성 주의 항목이며 실제 키 상태·Windows 성공을 입증하지 않는다. 38개 제3자 wheel 각각의 재배포 허가 전체는 이번에 독립적인 법률 검토를 마치지 않았다.
