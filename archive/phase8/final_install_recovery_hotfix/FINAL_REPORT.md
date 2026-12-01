# 설치 복구 최종 보고

새 비공개 실행 ZIP: `release/EcoJeju_Agent_Install_Recovery_PRIVATE.zip`  
크기: 80,173,370바이트  
SHA-256: `e96f3cf869406678b02cb455ca0fcf571a76f833bf29c86cdf9ab069abc9404f`

독립 QA의 부분 설치 반례를 Mac에서 재현해 실패 경계를 확인했고, 수정 후 실제 런처 진입 경로에서 검증된 복구와 이전 partial.txt 보존을 확인했다. 가상환경 생성 직전에 시험을 중단했으므로 그 시험은 전체 UI 부팅을 의미하지 않는다. 격리 설치 복구 조건 12개와 프로세스 강제 종료 후 재실행 시험은 Mac에서 통과했다. Windows 파일 잠금은 모의 권한 오류로 대체해 검증했으며 Windows 실기기 결과는 아니다.

정식 검증기 `verify`: 일반 66/66, `python -O` 66/66. `check-zip` 일반 및 `-O` 115파일 VALID, 배송 Manifest 검사 통과. 17개 모의 승인·중복 및 파일 무결성 회귀도 일반·최적화 모드에서 통과. 115파일 payload는 이전 버전과 바이트 동일이다. 이전 제품의 LIVE·Windows 증거는 이전 버전의 기록이다. 이번 실행에서 GPT 유료 API 호출은 0회다.

키 원문은 읽지 않았다. 키 항목 CRC 및 내용은 NOT_VERIFIED; 그 외 외부 53개 파일과 중첩 39개 압축의 CRC, 비키 파일의 기준 대조는 통과다. 제안서 PDF는 실행 ZIP에 포함하지 않았고 기존 PDF SHA-256을 재확인했다. 기존 원본 ZIP은 불변이다.

Windows의 두 CMD, Python 검색, UTF-8/CP949, NTFS ACL·실제 파일 잠금, 오프라인 wheel 설치, 평가 런처, Edge UI, 데이터 및 다운로드는 새 ZIP으로 재검증해야 한다. 새 수정의 독립 QA는 PENDING_REVIEW. 따라서 제출 가능 판정은 NOT_READY다. ZIP은 평가용 키 설정 포함 비공개 파일이므로 외부 신뢰 SHA-256을 별도 확인하고 인증된 암호화 경로로 취급한다.
