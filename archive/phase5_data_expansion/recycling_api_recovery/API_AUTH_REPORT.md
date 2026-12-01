# Phase 5-B 인증 복구

수집·정제·자체 검증 판정: PASS. 독립 검증: PENDING_REVIEW. 신규 데이터 승인: CANDIDATE_DATA. 기존15110514 고정 CSV의 제한된 GO와 MAIN 미통합 상태를 유지한다.

[공식 명세](https://www.data.go.kr/data/15109194/openapi.do)의 현재 HTML과 내장 Swagger를 evidence/15109194_page.html,swagger.json에 보존했다. 공식 ID15109194, 제공기관 제주시, HTTPS Endpoint는 `https://apis.data.go.kr/6510000/recycleCenterService/getRecycleCenterList`다. 필수변수 serviceKey, 선택변수 pageNo,numOfRows,emdNm이다. 전체 조회를 위해 emdNm 필터를 보내지 않았다. 명세는 JSON을 선언하고 실제 응답도 UTF-8 JSON이었다. 수집기는 XML도 판별하며 XML 원문을 JSON으로 바꿔 원본으로 저장하지 않는다.

인증정보는 이번 허용 범위의 프로젝트 .env.local에서 DATA_GO_KR_SERVICE_KEY 할당만 프로그램 내부에서 읽었다. 전체 환경 로딩·환경변수 나열·키 평문 출력·OPENAI_API_KEY 사용은 없다. Encoding 키라면 percent-decoding을1회 적용한 뒤 urlencode를1회 적용한다. unquote_plus를 쓰지 않아 원문+를 공백으로 변형하지 않는다. 키를 명령 인자에 넣지 않고 curl 설정 stdin으로 전달하며 인증 URL·curl stderr는 로그에 기록하지 않는다.

첫 요청 pageNo1,numOfRows100에서 HTTP200/resultCode00과100개 레코드를 확인했다. 두 번째 요청 pageNo2에서16개를 수신해 총116개를 완성했다. 재시도0회, 오류0회다. 서비스가 반환한 정상 응답은 이 키로 현재 이 API를 호출할 수 있다는 실증이다. 사용자 전달 활용신청 완료와 일일10,000회 제한은 사용자 확인 정보이며 계정 승인 화면이나 잔여 quota는 직접 조회하지 않았다. 공식 명세에 numOfRows 최대값은 없어100을 요청했고 응답100을 확인했다. 이를 서비스의 공식 최대값으로 단정하지 않는다.

이전 code30은 당시 사용한 별도 환경변수 DATA_GO_KR_API_KEY 요청의 등록되지 않은 서비스키 오류였다. 이번에는 사용자가 지정한 DATA_GO_KR_SERVICE_KEY와 활용신청 완료 이후 호출로 복구됐다. 이전 값과 이번 값을 비교하거나 재출력하지 않았으므로 과거 문제를 이중 인코딩·키 불일치·승인 전파 지연 중 하나로 단정할 수 없다. 확인 가능한 결론은 현재 정상 인증 성공이다.

이번 API 자체 한도100회 중2회 사용. 페이지 사이 약1초 간격. 일시적 네트워크/429/5xx는 최대2회 추가 재시도,401/403·인증코드30/33은 즉시 중단하도록 구현했다. 실제 이번 수집에서는 재시도가 필요하지 않았다. 완성 manifest가 있으면 재실행 시 해시 확인 후 네트워크 호출을 생략한다.
