# 패키지 변경 대조

이전 ZIP SHA-256 `446de6584fad188d42513196d3bcd94dfaf5d10cc09e0e0430219807e0090eff`. 신규 ZIP 비키 항목에서 변경된 것은 루트 `EVALUATION_PACKAGE_README.md`, `EcoJeju_Agent_Candidate_B_2_3/START_HERE.md`, 그 해시를 갱신한 `EcoJeju_Agent_Candidate_B_2_3/DELIVERY_MANIFEST.json`; 신규 추가는 루트 `RESULTS_EXPLANATION.md`다. 두 README에 자료 위치와 Ctrl+C 후 Y/Enter가 필요할 수 있는 종료·재실행 절차를 추가했다.

기존 `launch_product.py`, `Start_Evaluation.cmd`, `Start_EcoJeju.cmd`, 공통 CMD, 정식 검증기, Anchor, payload와 데이터·38개 wheel 등 변경 대상이 아닌 모든 비키 항목은 이전 ZIP과 바이트 단위 동일하다. 런처 SHA-256 `f1b047d22fdcb23e215fe11814c819f187e504c4dcaea03a26fc22e46981a8a7`, payload SHA-256 `1d22b3992d5f289be5570e8ff4baa4839147489b4d47c170769c7250fdb6ac2b`. Anchor는 참조 대상 런처·검증기·payload가 변하지 않아 기존 바이트를 유지하고 다시 검증했다. 내부 START_HERE는 배송 Manifest에 포함되므로 Manifest만 그 변경 해시로 재생성했다.

ZIP을 새 경로에 키 항목을 제외하고 실제로 추출해 문서 11개 목차, Windows 종료 안내, 배송 Manifest·런처 Anchor·wheel 38개를 검증했다. 외부 비키 54개와 중첩 ZIP/wheel 39개 CRC를 검증했다. 키 항목은 열지 않아 CRC 및 값은 NOT_VERIFIED이며 중앙 디렉터리 속성은 기존과 같다. PDF는 ZIP 및 중첩 ZIP에 포함하지 않았다. `evidence/package_audit.json` 참조.
