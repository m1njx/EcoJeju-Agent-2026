# 실제 Chrome 추출본 검사

전체 매트릭스:1440×900,1280×800,768×1024,390×844,375×812. OFFLINE/MOCK_LIVE에서 Q1 안전한 우열 거절+별도 참고, Q2 LIMITED 병렬, 검증된 맥락의 날짜 설명,2024년 조건 차단, 새 대화의 무맥락 거절을 확인했습니다.1440은4종·7지표·제주시/한림 품질을 추가 검사했습니다.1440/390/375는 편집 자동복원→초안입력→취소→닫힘/원문유지→재열기→서귀포388 재실행을 실제 클릭으로 확인했습니다. 모든 크기에서 LIVE 미승인 차단을 확인했습니다.

- 실제 브라우저 동작 기록: 113건 = 5해상도 매트릭스 91건 + 최종 ZIP 재추출 22건. pytest 건수와 다른 집계입니다.
- 다운로드: 100개 결과 ×5종 = 500개. artifact별 SHA와 Source/Metric/Oracle/BOM/상태/원문을 별도 대조했습니다.
- pageerror:0, console error:0, 검사한 overflow/Streamlit exception:0.
- 경고 12966건: {"Invalid color passed for widgetBackgroundColor in theme.sidebar: \"\"": 4261, "Invalid color passed for widgetBorderColor in theme.sidebar: \"\"": 4261, "Invalid color passed for skeletonBackgroundColor in theme.sidebar: \"\"": 4261, "Unrecognized feature: 'ambient-light-sensor'.": 7, "Unrecognized feature: 'battery'.": 7, "Unrecognized feature: 'document-domain'.": 7, "Unrecognized feature: 'layout-animations'.": 7, "Unrecognized feature: 'legacy-image-formats'.": 7, "Unrecognized feature: 'oversized-images'.": 7, "Unrecognized feature: 'vr'.": 7, "Unrecognized feature: 'wake-lock'.": 7, "An iframe which has both allow-scripts and allow-same-origin for its sandbox attribute can escape its sandboxing.": 103, "`preventOverflow` modifier is required by `hide` modifier in order to work, be sure to include it before `hide`!": 24}. 기존 Streamlit sidebar theme의 빈 내부 색상, native iframe sandbox/feature, Popper modifier 경고를 반복 관측했습니다. 숨기거나 경고 수를0으로 고치지 않았습니다. 실제 UI 오류와 분리하며 독립 QA에서 재평가 가능합니다.

8660 전체 매트릭스와8661 최종 ZIP의 차이는 WINDOWS_DEPENDENCIES.md 설명서1개뿐입니다. 실행 코드·데이터·CSS·SVG·폰트 바이트가 모두 동일함을 evidence/browser_runtime_equivalence.json으로 대조했습니다. 최종 ZIP 자체는 다시 새 HOME/venv에 설치했고1440/375에서 두 모드·연도·맥락·품질·인구·다운로드·미승인LIVE를 직접 재검사했습니다. 기존 서비스 포트는 종료하지 않았습니다. 두 검사용 서버만 검사 후 종료했습니다.

브라우저는 실제 설치된 Chrome의 Playwright headless입니다. 외부 페이지 요청은 차단하고 로컬 URL만 허용했습니다. 실물 휴대전화·Safari·한글 IME·Windows GUI는 미검증입니다. 과거375px 연속 질문 timeout1회 기록도 보존하며 이번 반복 통과로 완전 해소됐다고 선언하지 않습니다. 화면은 screenshots/, 실행 원문은 tools/browser.py 및browser_final.py, 결과는 evidence/browser*_results.json에 있습니다.
