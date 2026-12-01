# 실제 API 스키마

| 실제 필드 | 공식 설명 | 관찰 JSON 유형 | 결측 | 고유값 |
| --- | --- | --- | --- | --- |
| dataCd | 데이터 코드 | {'str': 116} | 0 | 116 |
| emdNm | 읍면동 명 | {'str': 116} | 0 | 27 |
| etcCn | 기타 내용 | {'str': 116} | 0 | 1 |
| instlYmd | 설치 일자 | {'str': 116} | 0 | 75 |
| laCrdnt | 위도 좌표 | {'str': 116} | 0 | 116 |
| loCrdnt | 경도 좌표 | {'str': 116} | 0 | 116 |
| operTimeInfo | 운영 시간 정보 | {'str': 116} | 0 | 8 |
| regDt | 등록 일시 | {'str': 116} | 0 | 4 |
| rnAdres | 도로명 주소 | {'str': 116} | 0 | 116 |

총116개 레코드에서 실제 필드는9개이며 모든 필드가 문자열이다. header.resultCode/resultMsg와 body.pageNo,numOfRows,totalCount,items.item으로 응답을 확인했다. 별도 센터명 필드는 없다. dataCd를 센터명으로 바꾸거나 rnAdres에서 이름을 만들어 내지 않았다. dataCd는 현재 스냅샷116개에서 고유하지만 장기 영속 ID 계약은 확인되지 않았다. 행 단위는 API가 반환한 재활용도움센터 공개 등록 레코드이며 물리시설 실사·현재 운영 여부 보장은 아니다.

독립 데이터기준일 필드는 없다. regDt는 등록일시, instlYmd는 설치일자, 파일명 UTC 시각은 취득 스냅샷이다. 명세의 실시간 제공 표기로 최신 시설 사실 여부를 보장하지 않는다. laCrdnt/loCrdnt는 실제 존재하지만 공식 CRS를 확인하지 못했으므로 BLOCKED_CRS다.
