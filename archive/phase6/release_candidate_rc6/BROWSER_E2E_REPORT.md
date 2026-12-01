# 실제 Chrome E2E

Google Chrome157.0.8103.51 / Playwright. 최종 실행 Manifest `cac74fb8c16be058168b39faa9945ab4e5b9e0a8c1bcb580e1def882e1622529`. 8611=다중자료,8612=기존단일,8613=사용자outerZIP 청정런처, 모두 127.0.0.1 및 실제유료금지 QA프로필이다. 기존8599/8600은 건드리지 않았다.

주검사 완료폭 [1440, 1280, 768, 390, 375], 기록 82개. 1440×900에서12질문×OFFLINE/MOCK, 나머지1280×800/768×1024/390×844/375×812에서6질문×2모드, 각폭미승인Live차단/Provider복구·기록복원2항목이다. 보충기록 19개는 단일모드2Provider×기존5문항,outer런처실행,375/390취소각3회+동일질문재실행이다. 실제 query records/다운로드를 JSON으로 남겼다.

검사: 실제 Source/Metric/Finish/원문질문/수치와 CSV,질문 간 분리,페이지JS예외/깨진그림/수평overflow0,태블릿·모바일sidebar,Native Dialog제출/취소,Live미승인차단,오류후Offline복구/결과복원. 스크린샷은 screenshots에 실제 추출본을 저장했다. console 경고는 숨기지 않았고 원시 browser_supplement.json에 남겼다. Streamlit 내부색상/자동화 경고와 pageerror를 구분한다. 콘솔경고0 또는 실Safari/실기기/IME전수검증PASS라고 주장하지 않는다.

초기Dialog실패로그와 선택자오류/이전Manifest중간시도는 evidence에 별도 보존하고 최종Manifest PASS만 집계했다. 실제 LLM 유료 활성화 버튼은 누르지 않았으며 HTTP200만으로 E2EPASS라고 판단하지 않았다.


## 최종 빌드 보완과 범위

반복 script rerun에서 초기화 함수 참조가 누적되지 않도록 원래 함수를 한 번만 고정했다. 2,500회 재바인딩 후 원래 초기화가 정확히 한 번 호출되는 신규 회귀를 추가했다. 최종 단위42/42, 최적화반복42/42와 최종 Manifest의 Chrome101흐름을 확인했다. 기존248개 활성 회귀가 다루는 원본 엔진/기존 UI 파일은 수정하지 않았으며 전체 역사적 테스트를 모두 PASS라고 합산하지 않는다.

중간 빌드의5개Chrome 동시부하에서30/90초 timeout,취소41.5/73.1초를 관측했다. 최종 단일순차 검사와 구분한다. Provider 전환은 기존textarea 존재가 아니라 실제 backend 헤더 갱신을 기다린 뒤 입력하도록 드라이버를 고쳤다. 초기 실패로그/해시/파일을 pre_reset_idempotence 및 각 로그에 보존했다. 최종 빌드의 다중 사용자 동시성능은 미검증이다.
