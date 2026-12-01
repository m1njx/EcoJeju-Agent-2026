# 원본 보존 결과

**PASS.** 시작 시점의 내용 66,610개 파일과 별도의 symlink/비밀 가능 파일 metadata를 종료 시점과 비교했다. 파일/metadata의 변경·누락·추가가 모두0이다. RC1/RC2 전체·운영 MAIN·DATA·기존 QA·디자인·Playbook·기존 Live/승인 증거를 원래대로 유지했다. 기존 원장에 쓰지 않았다.

실제 키 가능 파일은 내용을 읽거나 해시하지 않고 이름·크기·mtime/권한 또는 symlink 대상만 확인했다. 원본에 chmod·복구·삭제를 하지 않았다. 읽기로 바뀔 수 있는 atime은 내용 변경 판정에 사용하지 않았다. 해시 검증은 이번 시작과 종료 사이의 보존 증거이며 과거 변경 주체나 출처 인증을 소급 증명하지 않는다.

명령: `python3 -I -B phase6/release_candidate_rc3/tools/preserve_originals.py before` 및 `after`. before는 이미 생성되어 재실행/덮어쓰기를 거절한다. 전체 목록은 evidence/originals_before.json, 차이는 originals_after.json, 핵심7개 ZIP/PDF/Manifest/승인 원장 SHA는 key_artifact_preservation.json이다.
