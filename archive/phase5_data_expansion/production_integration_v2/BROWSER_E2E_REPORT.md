# 실제 MAIN 브라우저 E2E

주 검사 PASS: Feature Flag false/true,1440×900·1280×800·768×1024·390×844·375×812, 필수9상태를 포함한114개 화면 검사. INITIAL/RESULT/QUALITY/GLOBAL_QUALITY/LIMITED/UNSUPPORTED/LOADING/ERROR/LIVE_GATE를 각각 확인했다. 회복 초기화와 신규 A/B/C 지표는 추가 검사다.

주64실행/320파일은 실제 클릭·다운로드·파일명·CSV/JSON 내용·현재질문·HTTP MIME·응답bytes를 대조했다. 콘솔/페이지 오류0, 수평 오버플로0, SUIT/SUITE 로컬폰트 정상, 검사한 SVG 깨짐0이다. 네이티브 sidebar overlay는 모바일 탐색 UI이며 결과는 닫힌 상태의 화면도 보존했다. 기본 키보드 포커스 이동·버튼/폼 label도 확인했다.

로딩은 고속 연산에서 중간 프레임이 병합돼 초기 관측 실패를 남겼다. 결과를 고정하지 않고 같은 MAIN/실제 Engine에서1.5초 타이밍 지연만 적용한 별도 서버8663/8664로10개 조합의 실제 status widget을 관측했다. ERROR는 명시적 테스트 질문에서 예외를 주입한 UI 복구 검사이며 운영 데이터 결함으로 표현하지 않는다.

마지막 코드 새 세션은 두 모드/5해상도10개 모두 INITIAL/RESULT 렌더·오버플로·예외 검사 PASS다. Desktop/Mobile dropdown으로 B를 선택해 실제 B_BY_REGION/Source ID의 Trace를 다운로드했고, 기존 CCTV수량 합계의 추가5파일도 HTTP bytes 일치를 확인했다. evidence/final_render_checks.json 및 final_legacy_downloads/가 근거다.

도구: orca-cli 스킬을 실제 로드하고 Orca 내장 브라우저에서 MAIN 질문 입력·실행·화면 스냅샷/스크린샷을 확인했다. 일괄 E2E는 설치된 Chrome을 Playwright 격리 profile로 실행했다. 새 브라우저/외부 스크립트/전역 설정을 설치하지 않았다. 캐시 Chromium 부재로0건 실행된 초기 시도는 browser_initial_startup.json에 별도 기록했다.

보조 취소→즉시 빈 질의→초기화 연속 자동화는 기존 팝오버 닫힘/전환 DOM으로 일부 타임아웃했다. 이 전체 시퀀스는 UNVERIFIED이며 정상 통과로 계산하지 않는다. AppTest4와 주114화면·최종 새 세션 검증의 범위를 넘겨 모든 모바일 제스처를 보증하지 않는다. 기존 toolbar 작은 터치·팝오버 자동닫힘·Esc 포커스·네이티브 아이콘 설명 Minor는 남는다.

## 재현 서버

```sh
python3 -B phase5_data_expansion/production_integration_v2/serve.py false
python3 -B phase5_data_expansion/production_integration_v2/serve.py true
python3 -B phase5_data_expansion/production_integration_v2/serve.py false --loading-fixture
python3 -B phase5_data_expansion/production_integration_v2/serve.py true --loading-fixture
```

포트8661/8662(일반),8663/8664(로딩fixture), loopback만 사용한다. serve.py는 실제 키/환경파일을 읽지 않고 외부 연결·원본 쓰기를 차단한다. 테스트 후 본 작업의 서버만 종료한다. 일반 앱 실행/Feature Flag 명령은 INTEGRATION_ARCHITECTURE.md에 있다. 이번 검증은 실제 API 호출0회이며 새Source Live 성공으로 표시하지 않는다.

주 화면 증거: screenshots/false_*·true_*·release_*, orca_multi_count.png. 최종 대표 Mobile은 true_390_B_REGION.png(정상 닫힌 sidebar 결과), Desktop은 release_true_1440_RESULT.png다.
