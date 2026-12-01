# 실제 RC5 브라우저

새 ZIP 추출본을 새 venv에서 외부 검사기 `app`으로 검증 후 기동했다. OFF8911/ON8912이고, 시작 로그에 VERIFIED_BEFORE_PROJECT_IMPORT·동일 Manifest SHA·검증104파일이 있다. 기존8501 등 다른 서버를 RC5로 오인하지 않았다. 검사 종료 후 이번 서버/탭만 정리했다.

1440×900·1280×800·768×1024·390×844·375×812, OFF/ON의62개 화면/편집10개/실제HTTP170개 검증 통과. 인구43지역 검색43→1→43, 질문 수정·취소·자동 닫힘, 정상/품질/LIMITED/UNSUPPORTED·데이터 탐색·출처·다운로드를 확인했다. 별도 UX8개와 오류/복구4시나리오도 통과했다. 화면 수평 넘침·page/console오류·폰트/이미지 로딩 실패0이다.

현재 MAIN의 활성 이관 Chrome39개도 별도8921/8922에서 통과했다. 이 관측 하네스는 ZIP에 넣지 않았다. 실제 RC5와 MAIN 검증의 목적·위치를 구분한다. SVG 대체 때문에 회화·돌하르방이 다르며 참고 이미지와 픽셀 일치/최종 시각 재승인은 주장하지 않는다.

375px에서 이번 연속 질문/오류 복구가 통과해도 과거 timeout 1회를 완전히 해결했다는 뜻은 아니다. 실기기·한글 IME·스크린리더·장시간 부하·다른 OS는 PENDING이다. 768px 좁은 출처 카드·일부 원문 코드 등 기존 Minor도 유지한다. 프로그램으로 Chrome을 조작한 viewport 검사 범위를 넘는 PASS를 선언하지 않는다.

증거: browser_rc5.json/log·ux_browser.json·error_download_browser.json·package_false/true_launch.json·process_cleanup.json, screenshots/의 실제 RC5 화면과 내부 참고 비교.
