# 패키지 무결성

새 ZIP SHA-256 `e96f3cf869406678b02cb455ca0fcf571a76f833bf29c86cdf9ab069abc9404f`, 크기 80,173,370바이트. 기준 ZIP SHA-256 `d8fe69b00818a0c221d0829214f05bdbea1f043299d60db8d74767ac1118faac` 재확인. 기존 PDF SHA-256 `89ddf388f955ca764b328bb7b04c83f25140c890f6265e3045ea01c8eead5afc` 재확인.

키 원문을 읽지 않는 방법으로 기존 ZIP의 압축 항목을 복사하고 두 비밀이 아닌 항목만 교체했다. 키 제외 53개 항목은 CRC 검사와 기준 바이트 해시 대조 통과; 중첩 ZIP·wheel 39개의 CRC 통과. 38개 wheel 유지, PDF 미포함. 키 항목의 크기·CRC 메타데이터는 같으나 키 원문을 열지 않았으므로 실제 키 내용 및 키 항목 CRC는 NOT_VERIFIED다. 전체 ZIP SHA-256을 신뢰 가능한 별도 채널에서 대조해야 하며 비암호화 비공개 ZIP을 안전하게 보관해야 한다. 증거 `evidence/package_audit.json`.
