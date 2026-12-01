# RC2 보안·파일 감사

ZIP100멤버, 압축1062596bytes/해제5263858bytes. CRC·전 멤버SHA·경로 traversal·symlink·금지 확장자·comment/extra metadata를 검사했다. 실제 API Key/Bearer/PEM·공공 API key URL·JSON credential 값 패턴 검출0이다. 실제 키를 읽어 비교하지 않았고 .env.local 내용/해시를 조회하지 않았다. 정적인 Authorization 헤더 구성 코드·환경변수명은 실제 인증헤더 값이 아니다.

운영 SQLite, 과거 유료 API 원문, 키파일/개인 인증정보, cache/venv/wheel, Playbook 원문, 불필요한 실험/대용량 QA를 ZIP에 넣지 않았다. 공개 API2페이지 body는 인증정보 없는 공식 데이터 원본이며 민감 모델 응답과 구분한다. 원본/정제 및 고정 입력 증거에 필요한 작은 QA6개 파일만 포함했다. SOURCE_REGISTRY·Metric contract·원본 행·Source/Filter/단위·Finish/CSV 검증을 유지했다.

패키지 실행기는 실제 key env를 제거하고 .env.local 읽기·외부 urllib/DNS/socket을 거절한다. SSL 검증을 해제하지 않았다. 유료/auth/승인 CLI 옵션5개는 실제 종료2로 거절했다. 승인 원장 코드는 보존하고 시험은 임시 DB만 사용했다. 원래 운영DB SHA 전후 `1739a7ab73432d2aa5a9e92554e53f351597c13000a15f760f321465d11b87ff` 동일이며 원장 등록/예약/소비0회다. Feature Flag는 자료 범위 전환이며 유료 승인 기능이 아니다.

새 venv는 system-site-packages=False/user-site=False다. 최초 공식 PyPI wheel 설치는 필요하다. 실제 추출본의 원래 프로젝트·Playbook·개발 site-packages 읽기를 의도적으로 차단하는3개 probe가 성공했고 실제 핵심 module은 추출본/venv 경로였다. 이 검사는 Python 작업 경계이며 OS 전체 샌드박스/외부 공격 전수 인증이 아니다.

보호 내용48975파일·메타데이터2396항목의 변경/삭제0. RC1/DATA/MAIN/DESIGN/QA/Playbook/기존Live/승인 원장 원본은 보존했다. 유료·공공데이터 API 호출0, Git push0, 원격배포0, 대회제출0. 실제 키 파일의 내용은 읽지 않아 내용 해시 보존 검사 범위에서 제외하고 metadata만 확인했다.

공유 대상은 submission의ZIP/PDF다. scratch와 전체 작업 폴더는 제출하지 않는다. 패턴 검사가 모든 비밀의 부재를 절대 보증하는 것은 아니다. 새 RC2 독립 감사와 Antigravity 교차 검증은 PENDING이다.
