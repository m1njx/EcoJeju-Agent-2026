# 독립 원본 검산

|자료/범위|값|직접 근거|
|---|---|---|
|제주시 등록/지역|1294행 /26지역|고정 CP949 CSV·Counter|
|한림읍|70행 /단지명 빈칸1|원본 행 순번43, 지역 필터|
|서귀포시|388행 /17지역|고정20240823 CSV 재계산|
|도움센터|116건 /데이터코드116|고정 공개 JSON2페이지|
|도움센터 지역|108확인 /8REVIEW_REQUIRED|현재명칭 일치만 배정|
|도움센터 운영시간|원문8종 /합116|문자열 빈도, 영업/시간평균 아님|
|제주 인구|43행|20261031 제주 읍면동 필터|
|도시 주민등록인구|제주시483966 /서귀포178151명|당월 값 합, 외국인 제외|

7개 정확한 ID는 A_TOTAL/A_BY_REGION/B_TOTAL/B_BY_REGION/B_HOURS/C_POPULATION/SOURCE_PARALLEL이다. 각각 Source·필드·계산식·정제/원본 SHA와 결합된 값을 raw_values와 대조해 일치했다. SOURCE_PARALLEL은2행 독립 현황 LIMITED이며 동등 시설 우열·합산이 아니다.

조건 누락/미지원 운영시간·면적/인구당 비율/지도/시계열은 정상 숫자로 대체하지 않았다. 품질 플래그의 좌표2·날짜1을 지도/시계열 승인으로 오인하지 않았다. 데이터 등록일·기준일·취득일·현장 관측일은 서로 다르다.

근거: scratch/clean/verification/numerical_oracle.json, multi_numerical_oracle.json, multi_cases.json 및 기본/최적화54건. 고정 원본 SHA/정제 SHA 목록은 SOURCE_AND_LICENSE_REGISTER와 DATA_LICENSE_REGISTER.json. 실제 계산은 LLM 생성 수치가 아니다.
