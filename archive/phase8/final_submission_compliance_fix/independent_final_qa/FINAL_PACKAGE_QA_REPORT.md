# 최종 제출 패키지 독립 QA

**판정: CROSS_QA_PASS_WINDOWS_FINAL_SMOKE_PENDING.** 실제 ZIP에 공식 네 가지 구성 요소가 들어 있고 Mac에서 확인 가능한 무결성·문서·오프라인 회귀는 통과했다. 이 판단은 대회 운영진의 최종 적격성 판단, Windows 새 ZIP 실기기 PASS 또는 제출 승인을 뜻하지 않는다.

최신 ZIP은 **80,182,925 bytes**, SHA-256 `4b0bcc86852f7d72e969afe321b50798643fb4e5e08b34c1a08615379d9b1d2a`로 기준과 일치한다. 별도 PDF는 SHA-256 `89ddf388f955ca764b328bb7b04c83f25140c890f6265e3045ea01c8eead5afc`, PDF 구조 11쪽이며 ZIP 내부에는 PDF가 없다. PDF는 이번에 텍스트·구조를 대조했으며 전 페이지 시각 재검사는 하지 않았다.

| 항목 | 판정 | 증거·한계 |
|---|---|---|
| 공식 구성 A 실행 소스·Prompt | PASS | 내부 payload의 실행·Tool·데이터 코드, `providers.py` 시스템 프롬프트, 모델 및 라이브러리 명세를 실제 확인. |
| B 실행환경·매뉴얼 | PASS | 두 README, CMD, 의존성과 `.env.example`, 사용자 안내 및 38 wheel 확인. Windows 실행은 별도 시험. |
| C 데이터 활용 명세 | PASS — 근거 제한 | 출처·시점·이용조건·가공·외부 자료를 실제 확인. 필수 LINK 자료 인정은 사용자 전달 회신에 근거하며 공식 회신 원문·문의 ID는 NOT_VERIFIED. |
| D 결과 설명자료 | PASS | ZIP 최상위 `RESULTS_EXPLANATION.md`에 문제·Agent 구조·기능·4종 자료·Windows 사용자 전달 결과·수치·검증·제약·159.6초·센터 활용·외부 의존성의 실질 내용이 있다. 상세 위치는 `OFFICIAL_COMPLIANCE_MATRIX.md`. |
| 기준 ZIP 대비 | PASS | 이전 Windows 후보 SHA `446de6584fad188d42513196d3bcd94dfaf5d10cc09e0e0430219807e0090eff` 확인. 비밀 항목 제외 파일별 비교: `RESULTS_EXPLANATION.md` 추가, `EVALUATION_PACKAGE_README.md`, `EcoJeju_Agent_Candidate_B_2_3/START_HERE.md`, `EcoJeju_Agent_Candidate_B_2_3/DELIVERY_MANIFEST.json` 변경, 삭제 없음. 런처·CMD·분석 payload·데이터·wheel 동일. |
| Manifest·Anchor·CRC | PASS — 비밀 항목 제외 | 배송 8개 파일·Anchor의 payload/런처/검증기·38 wheel과 lock 해시 일치. 외부 55항목 중 비밀 제외 54개와 내부 39개 아카이브 CRC 정상. 키 항목 자체 CRC·내용은 NOT_VERIFIED. Anchor는 내부 payload·런처·검증기를 묶고 외부 루트 문서는 묶지 않으며 제공된 전체 ZIP SHA가 배포 단위의 기준이다. |
| OFFLINE·MOCK_LIVE 및 다운로드 | PASS | 최신 추출본으로 Q08 3753, Q09 2603, Q10 70/188, Q11 43행, Q03→Q06과 표준 5종 다운로드·위조 999 거절을 재실행했다. `evidence/local_routing_and_completion_regression.json`. 실제 외부 API 호출 0회. |
| Windows 최종 스모크 | NOT_VERIFIED | 원문 Windows 성공 로그와 최신 ZIP의 Windows 실기기 실행을 이 Mac에서 확보하지 못했다. 기존 전용 CMD 잔존 실패와 최신 사용자 전달 Ctrl+C → Y 성공은 출처와 시점을 구분해야 한다. |

## 문서와 보안의 남은 주의점

1. 별도 PDF 8–9쪽은 Windows 실기기 미확인을 말하고 새 결과자료는 사용자 전달 Windows 성공을 적는다. PDF는 이전 시점의 보수적 기술로 보이지만 독립 Windows 원문이 없으므로 최신 주장을 실제 검증 사실로 확정하지 않는다.
2. PDF 9쪽의 ‘API 인증정보 … 배포 범위에서 제외’는 평가용 설정이 포함된 현재 비공개 ZIP에 관해서 문자 그대로 상충할 수 있다. 반면 ZIP 루트 README와 결과자료 10절은 외부 AI 평가용 설정·비공개 취급·폐기를 명시한다. ZIP은 암호화되지 않았으며 승인된 수령자에게만 전달해야 한다. 키 내용·종류·활성 상태는 열지 않아 NOT_VERIFIED다.
3. 내부 `LICENSE_AUDIT.md` 및 `MODEL_AND_API.md`는 wheel 미동봉·PyPI 설치를 말하지만 현재 외부 배포 계층에는 38 wheel이 있고 루트 README와 결과자료가 이를 명시한다. 내부 `EVALUATION_KEY_README.md`의 키 미포함 기술도 루트 README에서 우선순위를 따로 명시한다. 이들은 사용자 혼동이 가능한 문서 불일치이며, 현행 Windows 설치 안내의 정확성 자체를 부정하지는 않는다. 개별 wheel의 법적 재배포 허가 전체는 이번에 독립적으로 완결 확인하지 않았다.
4. 비밀 항목을 제외한 텍스트 111개에 패턴 기반 검사를 실행해 고신뢰 키·Bearer·serviceKey 패턴은 발견하지 못했다. 이는 모든 바이너리·변형된 비밀의 부재 증명이 아니다. 참가자 전용 데이터 목록의 명시적 후보 파일명은 발견하지 못했으며 이름 검사의 한계가 있다.

위 문서 상충을 숨기지 않았으며, 현재 정확한 루트 설명과 근거가 있어 이 감사에서 재현한 BLOCKER·MAJOR는 없다. 공식 대회 적격성 및 개별 제3자 권리는 최종적으로 운영진 판단 대상이다. [DAKER 공식 규정](https://daker.ai/hackathons/jeju-ai-bigdata-agent-challenge)은 평가용 외부 AI API 키의 ZIP 내 제출을 예외적으로 허용하고, 데이터 API 키는 포함하지 않도록 한다. 실제 키 값·운영 원장은 열지 않았고 유료 API, 업로드, 제출, 기존 ZIP·PDF·USB 수정은 없었다.

정식 검증 및 세부 증거는 `PACKAGE_DIFF_AND_HASHES.md`와 `evidence/`·`logs/`에 있으며 Windows 실행 단계는 `WINDOWS_FINAL_SMOKE_GATE.md`에 인계한다.

정식 `verify_release.py`를 실제 최종 ZIP에서 추출한 검증기와 payload로 실행했다. `tests/run_verifier.py` 명령에 따라 격리 환경에서 일반 및 `python -O` 각각 `check-zip`과 `verify`를 실행했으며 네 명령 모두 종료 0, 테스트는 각각 **66/66 PASS**였다. 로그 `logs/run_verifier.log`, `evidence/verifier_normal_verify.log`, `evidence/verifier_optimized_verify.log`, 결과 `evidence/verifier_results.json`. Windows CMD 또는 실제 유료 LIVE의 증거는 아니다.
