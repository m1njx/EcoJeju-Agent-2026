# 실제 MAIN 브라우저 E2E

Orca CLI 스킬의 버전별 브라우저 가이드를 읽고 내장 브라우저에서 실제 MAIN을 열어 질문·결과를 확인했다. 일괄 E2E는 기존 설치 Chrome + Playwright 격리 profile을 사용했다. 외부 browser/전역 설정을 설치하지 않았다. page 요청은 loopback만 허용하고 서버는 외부 연결·원본 쓰기·.env.local 접근을 차단했다.

실제 결과: 150개 상태 화면, 100개 실행, HTTP 다운로드 500개 파일. 콘솔·page error는 0건이다. CSV/JSON/Markdown의 파일명/MIME/bytes/현재 질문/출처·계산/수식 주입 방어를 확인했다. 9개 UI 상태와 7개 신규 지표, 기존 단일 모드를 함께 확인했다. B108+8 및 미확정 좌표/날짜, C인구 단위, SOURCE_PARALLEL LIMITED 제약은 유지한다.

```sh
python3 -B phase3d/citrus_refresh/serve.py false
python3 -B phase3d/citrus_refresh/serve.py true
python3 -B phase3d/citrus_refresh/serve.py false --loading-fixture
python3 -B phase3d/citrus_refresh/serve.py true --loading-fixture
python3 -B phase3d/citrus_refresh/browser_e2e.py
python3 -B phase3d/citrus_refresh/accessibility_probe.py
```

포트8671/8672/8673/8674는 이번 시험 전용이다. 오류는 명시적 `통합검증용 오류 fixture`에서만 주입하며 실제 운영 데이터 오류라고 주장하지 않는다. 로딩은 실제 Engine 계산 앞1.5초 지연 fixture로 관측한다. 이전 supplementary 연속 편집 자동화의 미검증 이력은 보존하며 이번 표본을 모든 제스처 보증으로 확대하지 않는다.
