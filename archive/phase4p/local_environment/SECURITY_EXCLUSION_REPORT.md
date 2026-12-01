# 비밀 파일 제외·권한 검증

|대상|설정/검증|
|---|---|
|파일|root/.env.local, 현재 사용자 소유·일반 파일·권한600·링크1 확인|
|Git 추가|기존 .gitignore의 .env/.env.* 규칙으로 제외. 실제 프로젝트는 Git 저장소가 아니므로 현재 index 추적 해제 작업은 없음|
|Git archive|신규 .gitattributes export-ignore. 격리 Git fixture에서 더미 .env.local을 강제추적해도 ZIP에서 제외됨을 실제 확인|
|Docker context|.dockerignore에 .env* 및 key/pem 제외 구성. 실제 Docker build는 수행하지 않음|
|제출/공유 ZIP|신규 artifacts.safe_files/create_safe_zip 공통 필터. symlink/환경파일·확장변형·key/pem·실제 env inode hardlink 제외. 격리 ZIP 검사 PASS. 실제 프로젝트 제출ZIP은 생성하지 않음|
|프로젝트 백업|동일 safe_files 정책 및 .backupignore 제공. rsync 등 외부 작업은 exclude-from 규칙을 명시적으로 사용해야 함|
|Time Machine|실제 tmutil addexclusion 성공, isexcluded=[Excluded] 확인. 로컬 로더가 파일 교체 후에도 제외를 재적용·검증하며 실패 시 중단|
|제3자 자동 백업/임의 압축기|미설정·UNVERIFIED. ignore 파일이 모든 외부 도구에 자동 적용된다고 주장하지 않음|

기존 Agent/CSV/Playbook/디자인/QA와 승인 원장은 보존했다. 비밀 파일은 해시/파일 목록 산출 대상에서도 제외하며 이번 FILE_INDEX에는 키 파일 내용/크기/해시가 없다. .env.local 자체를 복사해 만든 백업도 없다. 자격값과 헤더를 stdout/stderr/예외/Trace/보고서에 기록하지 않는다. parser/CLI 오류는 값 대신 고정 코드만 반환한다.

루트 .env.local이 현재 설정돼 있어 새 세션에서도 재입력 없이 사용된다. 파일을 덮어쓰거나 키를 새로 발급/회전하지 않았다. 이번에는 인증 GET1회만 수행했으며 인증 성공을 근거로 과거 Live 승인을 자동 실행하지 않았다.
