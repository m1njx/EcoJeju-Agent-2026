# 패키지 차이 및 해시

감사 대상 최종 ZIP은 80,182,925 bytes, SHA-256 `4b0bcc86852f7d72e969afe321b50798643fb4e5e08b34c1a08615379d9b1d2a`. 기준 이전 ZIP은 `446de6584fad188d42513196d3bcd94dfaf5d10cc09e0e0430219807e0090eff`, 별도 제출 PDF는 `89ddf388f955ca764b328bb7b04c83f25140c890f6265e3045ea01c8eead5afc`와 일치한다. `evidence/package_diff.json`에 명령 결과와 README 차이를 보존했다.

키 항목을 열지 않고 전체 다른 항목을 SHA 비교한 결과 추가 `RESULTS_EXPLANATION.md` 1개, 삭제 0개, 변경 `EVALUATION_PACKAGE_README.md`, `EcoJeju_Agent_Candidate_B_2_3/START_HERE.md`, `EcoJeju_Agent_Candidate_B_2_3/DELIVERY_MANIFEST.json` 3개다. `launch_product.py`, `Start_EcoJeju.cmd`, `windows_launch.cmd`, `Start_Evaluation.cmd`, 분석 payload ZIP 및 그 내부 데이터, wheel 38개, RELEASE_ANCHOR는 동일하다. 두 README의 차이는 최상단 결과 설명자료 링크와 Ctrl+C 후 확인 메시지가 나타나는 경우 Y·Enter, 재실행·재접속·159.6초 제한 안내다.

`tests/inventory.py`, `tests/check_manifests.py` 실행: 외부 ZIP 55항목, 비밀 항목을 제외한 54개 CRC 정상, 중복·위험 경로 0, 중첩 payload 및 38 wheel 내부 CRC 정상; delivery 8개 해시 일치; Anchor의 실행 런처·검증기·115개 파일을 담은 payload SHA 및 크기와 실제 값 일치; wheel 38개 및 lock 해시 일치. ZIP 내부 PDF 0개. 관련 증거 `evidence/inventory.json`, `evidence/manifest_results.json`. 평가 키 항목은 열지 않아 항목 내용, CRC 및 동일성은 NOT_VERIFIED다. 바깥 ZIP 전체 SHA 일치는 항목 CRC를 별도로 검증했다는 뜻이 아니다.

Anchor는 내부 payload·해당 manifest·검증기·런처를 묶는 계약이며 루트 설명자료나 루트 README를 포함하지 않는다. 이번 payload·런처·검증기는 불변이므로 Anchor를 갱신하지 않은 것이 그 계약과 일치한다. `START_HERE.md` 변경은 배송 Manifest의 해시를 갱신하여 검증된다. 루트의 새로운 설명자료·README 변경과 최종 배포 단위의 무결성은 사용자 제공 **외부 ZIP SHA-256**으로 확인한다. 내부 Anchor·Manifest만으로 발행자 진위나 루트 문서 무결성이 증명되는 것은 아니다.

공식 검증 재실행: `env -i ... python3 -I -B tests/run_verifier.py`; 일반·`python -O` 모두 check-zip 종료 0과 verify 종료 0, 66/66 PASS. 상세 실행 인자 및 독립 출력 경로는 QA의 `tests/run_verifier.py`, 전체 로그는 `evidence/verifier_*`에 있다. 제품 스모크는 `tests/routing_replay.py` 및 `evidence/local_routing_and_completion_regression.json`을 참고한다.
