# 실제 Chrome·모바일 E2E

Chrome Playwright, 1440×900/1280×800/768×1024/390×844/375×812, OFFLINE 및 Mock. 상태 **PASS**, 질문 주검사 기록 **95**, 최종 시간 가드 보강 **10**기록. 각 해상도는 독립된 로컬 가드 서버8641~8645를 사용했으며, 외부 호스트를 브라우저와 Python 양쪽에서 차단했다. 기존8599/8600/8610/8616/8636은 중단하지 않았다.

모든 폭에서 Q1/Q2/맥락 있는 A·C/연도 혼합/새 대화 후 맥락 없는 요청·빈 Source를 확인했다.1440에서는 A–J 원문을 두 모드로 검증하고 맥락 B/C/D/I 및 단독4종 자료·한림품질을 추가했다. 선택 LIVE에서 이전 OFFLINE 이력 표시 및 미승인 LIVE 차단은 provider_guard_browser.json으로 확인한다. 최종 result-first 상단/한글 서체 화면은 final_visual.json의5폭15기록으로 별도 확인한다. 편집 취소/재열기/다음 실행은 editor_probe.json의3폭 독립 실제 클릭 검사로 보완한다. 다운로드는 모든 질문에서5종을 실제 수신했다.

매 기록은 원본 질문·Provider·Status·Metric·맥락 Trace·수치·Source/다운로드 SHA와 연결한다. 단,1440의 CONTEXT_C가 모드별로 두 번 실행되며 같은 저장 경로를 재사용한2기록은 이전 파일이 마지막 실행 파일로 대체됐다. 초기 관찰·ID/해시는 원문에 남겼고 retention_note.json에 명시했다. 이2건은 고유 태그로 실제 재실행해 matrix_retention.json에 신규ID/전체파일을 보존했다. 이전 Trace를 복원하거나 다른 ID의 결과를 과거 증거로 대체하지 않았다. 수평 overflow 및 stException을 검사하며 콘솔 오류/페이지 오류는 통과 조건에서0이어야 한다. iframe/빈 테마/Popper 경고는 숨기지 않고 console_warning_counts.json에 수집했다. 경고가 없었다거나 브라우저 보안 전수 검증이 끝났다고 주장하지 않는다.

초기 직렬 드라이버는 새 대화 클릭 직후 이전 화면을 재사용해 Dialog 열기를 너무 일찍 검사했다. notRunning 순간만 기다리는 대신 새 입력창 표시·이전 결과 제거라는 구체적 전환 완료 조건을 기다렸다. 그 실패 기록은 before_driver_wait/serial_pre_split 파일에 남겼다. 검증 목적을 삭제하거나 강제 클릭하지 않았다. 해상도별 병렬 서버는 테스트 처리 시간을 줄이기 위한 격리이며 결과는 matrix_*.json으로 구분된다.

수정 전 비교는 수정 전 before.json의13문항 실제 엔진 결과와 독립 QA 원본 화면 복사(qa_before_*), 성공한 초기 실제 화면을 사용한다. MAIN 파일 변경 이후 새 Streamlit 세션에 이전 캐시 모듈과 새 스크립트가 혼재한 before 반복 시도는 신뢰한 전후 증거로 쓰지 않았다. before_browser_limitations.json에 미완료 사실을 남겼다.

실제 모바일 기기·Safari 전수·한글 IME·스크린리더 전수·Windows 런타임은 미검증이다. 실제 유료 LLM은 이 브라우저 검사에서 실행하지 않았다.
