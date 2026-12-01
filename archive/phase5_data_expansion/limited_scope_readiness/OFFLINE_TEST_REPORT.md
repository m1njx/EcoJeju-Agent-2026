# 오프라인 테스트 결과

실제 명령: `python3 -B -m unittest discover -s phase5_data_expansion/limited_scope_readiness/tests -v`

결과: **22개 PASS**, exit code 0. 원문은 evidence/self_tests.txt, 기계판독 결과는 self_tests.json이다. 이는 DATA 자체 지표 검증이며 독립 QA 승인이 아니다.

검증 범위는 원본5개와가공/공식근거/QA고정해시, A388·17지역,B116·고유ID116·2페이지,C43·시별인구합483966/178151, B108+8대기/연동확정1, 운영시간8종/24시간3건, 출처별병렬1294/388이다. 금지/미등록지표,필수근거각각누락·위조참조,전체좌표차단/전체날짜의미차단해제,별칭자동합산,품질flag누락,인구당비율활성화를합성입력으로거부했다. 원문추적성을전수대조하고같은입력2회결과SHA일치를확인했다.

기존#31좌표/#32날짜의원문FAIL은그대로이며 원래predicate를실제입력으로재계산했다. 분류B+D/C+D와새제한계약검사의PASS를구분한다. 메모리합성입력은오류경계검사용이며실제원본/QA코드를수정하지않았다. 테스트는표준라이브러리만사용하고네트워크/키를읽지않는다.

기존DATA/최신QA고정파일173개와원본5개의해시를전후대조해모두일치했다. 공유폴더전체개수변화는판정기준이아니다. 이번출력은limited_scope_readiness/에만작성했다. 결정성해시는evidence/determinism.json,소유권/실행범위는execution_scope.json,보존결과는protected_after.json이다.

미실행: 새명세독립QA,실제MAIN adapter/E2E,공식CRS/좌표정답,날짜관계·별칭공식승인,과거경계,신규적격성·통합승인. 완료된이전독립DATA감사를이명세의독립PASS로확장하지않는다.
