# 실행·경로·신호 처리

바깥 ZIP에 런처/START_HERE/검사기/외부앵커/payload만 배치한다. payload에는 시작문서·Start파일이 없으며 README는 내부 이미지임을 명시한다. Mac `.command`의 ZIP권한0755와 macOS unzip 후 직접실행을 확인했다. Finder 더블클릭 자동화는 미실행이다. `.command`는 자신의 폴더로 이동한 뒤 `python3 -I -S launch_product.py`, Windows `.cmd`는 `cd /d`와 `py -3.12 -I -S`를 사용한다. 잘못된 cd..·개발절대경로는 없다.

config_home은 /var와 /private/var 등의 기존 부모 symlink를 resolve하여 Session의 동일 경로 검사와 맞춘다. 최종 키파일 자체의 symlink 허용으로 바꾸지 않았고 Windows ACL은 유지한다. 실제 키는 읽지 않았다.

한글 raw CSV의 원본bytes/SHA는 그대로다. 패키지 사본의 물리경로만 NFC, 관련 배포 메타데이터만 경로뷰로 이관하고 PACKAGE_PATH_MAP.json에 원래 NFD경로를 기록했다. 운영/DATA 원본은 변경하지 않았다. 검사기는 실제경로를 NFC 이름에 일대일 대응해 exact-set·bytes·hash를 검증하며 충돌/누락/추가/변조를 거절한다. 프로젝트 import 전 검증·읽기전용 stage 재검사는 유지했다.

Mac SIGTERM/SIGINT 부모단독·자식소멸·포트해제·동일포트 재시작: PASS. 상세 launcher_lifecycle.json. Windows taskkill은 자신의 트리만 대상으로 하는 정적 구현이며 실제 정책/실행은 미검증이다. 기존8599/8600/8610에 신호를 보내지 않았다.
