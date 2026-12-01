# 데이터·5종 다운로드 정합성

공개 고정 원본4종과 정제결과는 변경하지 않았다. 제주시1294/26·한림70/빈칸1·서귀포388/17·도움센터116=108확인+8REVIEW_REQUIRED·인구43 및 도시합483966/178151을 배포검증/Chrome CSV로 대조한다. 종량제2603·재활용수거함3753은 별도원본컬럼 합이다. 독립CSV/가공본 파싱과 원본·정제9파일bytes 대조는 evidence/data_oracle.json에 보존했다. 기존7지표 ID와Source 대응을 유지한다.

실제다운로드 93세트/465파일. analysis.csv·maintenance.csv·plan.json·trace.json·summary.md를 각각 클릭해 저장하고 비어있지 않음·UTF-8/BOM·CSV수식방어·JSON파싱·원문·상태를 재검사했다. 주검사별수치·Source/Metric/Finish·Provider모의표시는 browser_results_*와 다운로드 파일SHA에 연결한다. 새질문이 과거파일을 섞지 않는지 원문대조한다. 긴비교는 실제 두Source의 날짜·컬럼을 summary와Trace에 보존하며 LIMITED다. 미지원은 정상계산행을 만들지 않는다.

새제작 실제API0회. 과거Live7문항 증거를 복사해 새결과라고 표시하지 않았다. 키/인증헤더/원장/센터비공개원본은 배포하지 않는다.
