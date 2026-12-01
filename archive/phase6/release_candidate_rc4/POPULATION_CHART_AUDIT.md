# 인구43행 접근

phase3p/design/charts.py::population_explorer/bar_spec. 원래 실제43행 테이블을 바꾸지 않고 도시 selectbox·읍면동 검색을 탐색용으로 제공한다. 필터가 실제 분석 조건·전체 CSV에 적용된 것으로 오인하지 않도록 전체43 중 표시 수를 명시한다.43×28 높이의 스크롤 chart와 labelOverlap=False, 실제 수치 직접 라벨·tooltip·전체 원문 행 표를 제공한다.

bar_spec 테스트는 실제43행 dataset 수·높이·axis 자동생략 off·직접 값 필드를 검증했다. 브라우저에서는 전체43→한림1→검색해제43을 확인하고 같은 분석의 CSV43행을 받았다. 원본 raw oracle와7개 지표 수치 동일. 모바일에서 한 화면에43지역을 억지로 배치하지 않고 스크롤/검색/전체표/CSV로 접근한다. 수치·예측·지도는 새로 생성하지 않았다.

evidence/population_capture.json, screenshots/population_* 및 browser_main.json/population. 단일 실행 차트 탐색은 Source/Query ID·분모를 바꾸지 않는다. 렌더링은 canvas이므로 screen reader 전체 동작의 인증으로 주장하지 않는다.
