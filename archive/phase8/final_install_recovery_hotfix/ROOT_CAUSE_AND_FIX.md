# 원인과 수정

독립 QA `tests/partial_install_test.py`를 별도 작업 사본에 적용해 재현했다. 제품 디렉터리가 존재해 추출 분기를 건너뛰고 `CANDIDATE_B_MANIFEST_MISSING`, 종료 2가 발생했다. `evidence/partial_install_test.json` 및 `qa_reproduction_before.py` 참고.

새 런처는 제품 디렉터리 존재만으로 정상이라고 판단하지 않는다. 정식 검증기의 정상 결과면 재설치하지 않고, 허용된 누락·해시·파일 집합 불일치일 때 새 staging을 완전히 검증한 뒤 기존 디렉터리를 `.ej-incomplete-*`로 보존하고 검증된 설치를 반영한다. 링크, 해석 불가한 검증 오류와 I/O 오류는 안전 중단한다. 실패 시 해당 staging만 정리한다. 기존 사용자 파일은 보관 사본에 남는다. 기존 손상 폴더가 관리 대상인지 완전히 판정할 수 없으므로 자동 삭제하지 않는다.

`qa_reproduction_after.py`는 실제 `main()`의 검증 단계까지 실행하며 venv 생성 직전에 중단하는 무과금 시험이다. 기존 partial.txt 보존 및 Manifest 복구를 확인했다. Windows에서는 미실행이다.
