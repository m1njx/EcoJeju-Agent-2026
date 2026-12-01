# 반응형 검사와 미검증 범위

실제 Streamlit 브라우저 검증은 서버 bind 차단으로 BLOCKED다. 별도 정적 자산 Chromium도 시작되지 않았으므로 이번에 폭별 시각 PASS를 보고하지 않는다.

|폭|구현된 대응|실제 화면 결과|
|---|---|---|
|1440px desktop|최대1184px·주 열3:출처1·작은 오름·가로 top8 막대|BLOCKED|
|768px tablet|native columns·제목34px·출처 안쪽여백16px|BLOCKED|
|390px mobile|장식 hero 숨김·제목28px·질문 padding16px·하단 출처|BLOCKED|
|320px narrow|동일 mobile 규칙·긴 한국어/해시 overflow-wrap·readonly 표 내부 스크롤|BLOCKED|

정확한 native columns 접힘 시점은 Streamlit이 결정하므로 커스텀767px media query와 동일하다고 가정하지 않는다. typography/장식의 대응은 선언했으나 column DOM을 nth-child·emotion 클래스나 고정 깊이로 강제하지 않았다. 헤더는 native columns를 제거해 작은 폭에서 로고/브랜드/모드가 여러 큰 열로 쌓이는 위험을 줄였다.

서버 가능한 환경에서 각 폭의 초기·지역별 결과·한림읍 품질·LIMITED·UNSUPPORTED를 촬영하고 페이지 전체 가로 넘침, 한글 줄바꿈, 원본 해시, 탭/버튼48px 목표·focus·폼 submit, 표 내부 스크롤을 검사한다. 200% 확대·실기기·스크린리더·고대비 모드도 별도 필요하다. preparation의 정적12조합 검사는 참고 이력이며 새 앱의 결과로 가져오지 않는다.
