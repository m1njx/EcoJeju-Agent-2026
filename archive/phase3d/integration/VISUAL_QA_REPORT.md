# 시각 QA — 실행 상태 분리

작성 2026-11-12T16:19:23.633319+09:00. 전체 시각 QA는 BLOCKED/UNVERIFIED이며 앱 화면 PASS를 선언하지 않는다.

|항목|수행·결과|
|---|---|
|실제 Streamlit 실행|시도·종료1; sock.bind PermissionError Operation not permitted|
|새 앱 browser screenshot|BLOCKED; 새 before/after 없음|
|로컬 font 파일|WOFF2 signature·동일 SHA·굵기400/600·OFL 고지 검사 PASS|
|실제 font load|앱 서버 BLOCKED. 별도 asset probe도 Chromium TargetClosedError|
|SVG|XML/viewBox·금지 태그·외부참조 검사4개 PASS, 실제 앱 렌더 미확인|
|타입·간격·색상|토큰 복사/변수 사용·대비15쌍 계산 PASS, 화면 적용/전체 대비 미확인|
|초기/정상/품질/비교/미지원|실제 app.py AppTest 실행 PASS; 픽셀·브라우저 검사 아님|
|차트 수치|실제 반환값 top8 동일·전체26행/분모 유지 PASS|
|한글 줄바꿈|keep-all/anywhere·mobile 크기 선언. 실제 화면 미확인|
|접근성|native label/form/버튼·focus-visible3px·48px 목표 선언. 키보드/스크린리더 실제 미확인|
|콘솔·네트워크/CDN|브라우저 미기동으로 UNVERIFIED. CSS에 원격 URL/@import 없음은 정적 검사 PASS|
|내보내기|5개 bytes·MIME·Trace/계획·정비 사유 보존 PASS; browser download 이벤트 미실행|

server.log와 asset_probe.json/asset_probe_error.log에 실패 증거를 보존했다. 오류를 승인·네트워크 우회로 해결하지 않았다. 대비 계산만으로 WCAG 전체 적합을 주장하지 않는다.

후속 실제 QA는 이미지4개 렌더·document.fonts에서 SUIT400/600/SUITE600 확인·native dataframe canvas의 실제 font/숫자폭·focus 및 target 크기·콘솔 오류0·외부 CDN 요청 없음·readonly 표 스크롤·내보내기 저장 후재파싱을 확인해야 한다. 차트·전체표·분모·단위가 요청 지표와 맞는지 동시에 점검한다.
