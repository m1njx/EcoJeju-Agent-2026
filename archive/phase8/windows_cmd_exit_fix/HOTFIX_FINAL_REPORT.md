# CMD 종료 예방 핫픽스

판정 `CMD_EXIT_HOTFIX_MAC_VERIFIED`. 독립 QA PENDING_REVIEW, Windows WINDOWS_RETEST_PENDING, 최종 제출 NOT_READY다.

기존 QA 하네스 전용 CMD 잔존은 Windows 실기기 보고로 확인됐으나 실제 대기 지점과 근본 원인은 UNKNOWN이다. 사용자 승인하에 두 배치의 130에 대한 조건부 pause 위험을 예방적으로 제거했다. Python 런처·공통 배치 및 데이터는 변경하지 않았다. call 직후 종료 코드를 저장하고 130과 0은 그대로, 다른 코드는 오류 문구와 함께 그대로 반환하도록 작성했다. Mac에서는 코드 0·130·1·2·음수 분기를 정적 모델로 검사했으며 cmd.exe 실제 결과라고 주장하지 않는다.

새 ZIP `release/EcoJeju_Agent_Windows_CMD_Exit_FIXED_PRIVATE.zip`: 80,176,036바이트, SHA-256 `446de6584fad188d42513196d3bcd94dfaf5d10cc09e0e0430219807e0090eff`. 변경 항목은 외부 `Start_Evaluation.cmd`, 내부 `Start_EcoJeju.cmd`, `DELIVERY_MANIFEST.json`. ZIP 재추출로 배치·기존 런처·Anchor/Manifest·38개 wheel 검증. 키 미열람으로 키 항목 CRC NOT_VERIFIED; 나머지 53항목과 중첩 압축 39개 CRC PASS. PDF 불포함.

Mac 공식 검증 일반·`-O` 각각 66/66, 중복 SIGINT 20/20, 실제 Streamlit 11/11 및 동일 포트 재기동 10/10, SIGTERM 143 및 로컬 분석·다운로드 통과. 최초 Manifest 갱신 전 시험은 실패했고 갱신 후 통과했다. 자세한 결과 `REGRESSION_RESULTS.md`. Windows 시험은 미수행, 실제 API 0회. 독립 QA 전이므로 USB 전달 폴더와 기존 ZIP·PDF는 변경하지 않았다.

주의: 자체시험 파일 경로 오류로 이 폴더의 기존 자체시험 상세 증거 5개를 새 시험 결과로 덮어썼다. 과거 바이트는 복구하지 못했다. 독립 QA 원본과 과거 보고서는 변경하지 않았으며 상세는 `EVIDENCE_OVERWRITE_DISCLOSURE.md`에 기록했다.
