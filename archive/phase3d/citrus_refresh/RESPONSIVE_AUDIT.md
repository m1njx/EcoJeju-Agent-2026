# 반응형 실제 검증

OFF/ON 각각1440×900,1280×800,768×1024,390×844,375×812의 실제 MAIN을 검사했다. 화면별 상태는 evidence/browser_results.json, 스크린샷은 screenshots/다. 두 모드 모두 초기/정상/품질/전체품질/LIMITED/UNSUPPORTED/ERROR/LIVE_GATE/LOADING을 확인하며, ON의 A/B/C 결과도 모든 해상도에서 검사했다.

브라우저 총 150개 화면 확인, 100개 실행의5종 다운로드 500파일이다. 정적 결과가 아니라 실제 데이터 엔진/Tool/Finish/export를 사용했다. 기본 OFF에서 새 Source를 승인된 분석 입력으로 바꾸지 않았다.

검사한 정적 렌더 표본은 문서 수평 오버플로0, SVG 깨짐0, SUIT/SUITE 로컬 로딩 정상이다. 모바일은 hero 두 열을 세로로 재배치하고 한글 어절 줄바꿈을 적용한다. chart의 정당한 내부 스크롤과 접이식 sidebar overlay는 페이지 overflow와 구분한다. LOADING은 고속 응답 프레임 병합을 피하기 위해 같은 실제 Engine에 1.5초 지연만 적용한 fixture로 관측했다.

native toolbar 작은 실제 hit 영역은 유지된 Minor다. 모든 네이티브 제어의44px 실제 hit 보증이나 전체 스크린리더 적합성 완료는 주장하지 않는다.
