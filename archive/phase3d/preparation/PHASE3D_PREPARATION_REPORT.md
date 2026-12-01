# Phase 3-D PREPARATION 완료 보고

작성일: 2026-11-12. 실행자: Codex 디자인 전담. 쓰기 범위: `phase3d/preparation/`.

## 상태를 분리한 결론

| 항목 | 상태 | 근거·범위 |
| --- | --- | --- |
| 디자인 준비물 구현 | `COMPLETE_SELF_VERIFIED` | 조사·토큰·원본 SVG·정적 시안·폰트·통합 초안·검증 요청 작성 |
| 자체 검사 | `PASS` — 준비물 범위만 | `evidence/self_validation.json`, 대비·SVG·정적 Chromium 결과 |
| 실제 앱 통합 | `NOT_APPLIED` | phase3p 앱에 연결·수정하지 않음 |
| 실제 앱 브라우저/기능 검증 | `NOT_RUN_THIS_PHASE` | 이번 시안 검증을 실제 Streamlit 검사로 전용하지 않음 |
| 독립 검증 | `PENDING_REVIEW` | 실제 Antigravity 결과 미수신. 수동 검증 요청 작성 |
| Antigravity CLI 자동 위임 | `BLOCKED_NOT_ATTEMPTED` | 기존 정책에 따라 실행·재시도하지 않음 |
| 공식 데이터 게이트 | `GO_LIMITED_SCOPE_UNCHANGED` | `portal:15110514:20251224:1ae1ab16de12` 고정 CSV 1종만 |
| 보호 파일의 전체 동일성 | `OBSERVED_EXTERNAL_DELTAS` | 세션 기준 providers.py, 기존 목록 대비 외부 Playbook 보고서 차이 관찰. 수정·복구하지 않음 |
| Live LLM | `LIVE_SMOKE_TEST_PENDING` | 호출·키 변경·자동 연결 없음 |

디자인 준비물 완성과 서비스 통합·독립 감사 완료를 구분한다. `AUTO_DELEGATION_PASS`를 선언하지 않는다. 이 보고서가 데이터·Phase·배포 권한을 확장하지 않는다.

## 실제 조사와 적용

공식 GitHub 저장소 pbakaus/impeccable, nextlevelbuilder/ui-ux-pro-max-skill, anthropics/skills의 frontend-design, sun-typeface/SUIT, sun-typeface/SUITE를 조사했다. 도청의 공식 제주 서체 사용 조건과 원본 TTF도 검토했다. 고정 커밋·README·SKILL·LICENSE·NOTICE는 `evidence/sources/`, `github_sources.json`, `repository_versions.json`에 보존했다.

외부 스킬은 문서 참고로 적용했고 모두 `SKILL_NOT_EXECUTED`다. Impeccable의 과업 위계·타입 역할·실제 렌더 검토, UI/UX Pro Max의 접근성·레이블·밀도·컴포넌트 일관성, Frontend Design의 주제에서 도출한 고유 표현을 실제 토큰·목업·검사 기준에 연결했다. 전역 스킬·hook·검색 스크립트·웹 스택을 설치하지 않았다.

## 브랜드·서체·자산

콘셉트는 **JEJU DATA ATLAS / 제주의 자연을 담은 데이터 탐색 공간**이다. 화면에는 ‘제주 데이터 아틀라스’와 EcoJeju-Agent를 연결 표기했다. 오름·돌담은 작은 브랜드 기억 요소, 현무암은 출처의 보조 그림, 해안과 작은 감귤빛은 미지원 안내에 사용한다. 관광 사진·이모지 로고·과장된 지도/실시간 약속은 사용하지 않았다.

추천 서체는 **SUITE 600 + SUIT 400/600**. 공식 원본 WOFF2 3개 484,536 B와 OFL 전문을 동봉했다. 제주명조·제주고딕·제주한라산은 실제 동일 문자열 PNG 표본으로 비교했으며 대용량 TTF·재배포·변환 조건 때문에 앱 배포용으로 채택하지 않았다. 임시 제주 폰트 파일과 임베드 HTML은 최종 묶음에서 제거했다.

필수 벡터 `oreum_landscape.svg`, `basalt_data.svg`, `coast_tangerine.svg`를 직접 제작했고 추가 `atlas_symbol.svg`도 만들었다. 3종 일러스트는 640×320 viewBox, 2.4단위 선, 단색 면을 공유한다. XML·외부참조 검사와 실제 PNG 렌더를 확인했다. 외부 SVG·이미지·지도 도형을 복제하지 않았다.

핵심 토큰: Primary `#173B30`, Secondary `#27775E`, Accent `#A65317`, Background `#F5F6F2`, Surface `#FFFFFF`, Text/Dark Stone `#252E2B`, Secondary Text `#52635B`, Focus `#125A9C`. 간격 4/8/12/16/24/32/48/64px, 본문16px·캡션14px, 질문12px·버튼8px radius. 역할별 색상·상태·대비·컴포넌트 계약은 DESIGN_SYSTEM_DRAFT에 있다.

## 화면과 Anti-Slop 결과

초기 질문, 정상 분석 결과, UNSUPPORTED 3개 HTML 및 desktop/mobile PNG 6개를 제작했다. 별도로 SVG PNG3개·서체 표본1개·일러스트 갤러리1개를 만들어 최종 PNG는 11개다. 결과 수치는 기존 example_1 export의 실제 값이며 원본 CSV를 복사하거나 새 엔진 실행을 하지 않았다. 분모1,294와 상위8 막대는 fixture 출처·해시를 기록했다.

최초 렌더에서 발견한 모바일 장식 공간과 긴 전체표를 수정했다. 모바일 초기의 큰 장식을 숨겼고 표는 내부 스크롤로 제한해 출처·한계 접근 거리를 줄였다. 미지원 회복 버튼은 secondary로 정리했다. 질문만 강한 작업 면으로 두고 반복 KPI 카드·배지·그라디언트·장식 숫자를 제외했다. 최종 PNG를 직접 확인했으나 ‘AI 생성 인상 없음’ 같은 주관 판단을 자동 점수로 증명하지 않았다.

## 실제 실행과 결과

모든 명령은 프로젝트 루트에서 실행했다. 원문 수집·로컬 파일 읽기 외에 기존 앱·테스트·엔진은 실행하지 않았다.

| 명령·작업 | 실제 결과 | 증거 |
| --- | --- | --- |
| `python3 -B phase3d/preparation/tools/collect_evidence.py` | 시스템 curl의 정상 TLS 검증으로 공식 파일 확보; 폰트 원본 크기·해시·환경 기록 | downloads.json, jeju_font_inventory.json, streamlit_environment.json |
| `python3 -B phase3d/preparation/tools/build_design.py` | SVG3+심볼, 토큰, HTML3화면+갤러리·서체 표본 생성 | 해당 원본 파일, mockup_fixture.json |
| `TMPDIR="$PWD/phase3d/preparation/evidence/tmp" python3 -B phase3d/preparation/tools/render_verify.py` | 최종 종료 코드0. 대비15쌍 충족, SVG4개 구조 유효, 정적 화면12조합+CSS 확대모사1건 페이지 가로 넘침 없음 | render_verify.log, contrast_results, svg_validation, browser_results |
| PNG 직접 열람 | 초기·결과·미지원 desktop/mobile, 서체·일러스트를 확인하고 수정 | previews/와 본문 수정 기록 |
| `python3 -B phase3d/preparation/tools/finalize.py` | 문서/JSON/Python/TOML/설정 키/PNG 검사 및 최종 해시 목록 생성 | self_validation.json, FILE_INDEX.json |

최초 시도에서 Python TLS 인증서 경로 오류와 Playwright 기본 브라우저 빌드 부재가 있었다. 인증서 검증을 끄거나 브라우저를 새로 설치하지 않았다. 각각 시스템 curl의 정상 검증과 기존 설치 Chromium 실행 경로로 해결했으며 초기 오류 로그를 남겼다. 최종 사용 Chromium은 `153.0.8010.12`, 실제 Streamlit 버전은1.54.0이다.

## 기존 파일 무결성

이 에이전트의 파일 생성·수정·정리는 전용 경로 안에서 수행했다. 기존 `evidence/preservation_before.json`을 덮어쓰지 않았다. 신규 `session_baseline.json`은 작업 중 관찰을 구별하기 위한 별도 기준이다.

보고 작성 시 세션 기준 695개 파일 중694개는 동일했고 `phase2p/ecojeju_agent/providers.py` 1개 해시가 달랐다. 기존에 주어진 목록1396개와 비교하면 providers.py와 외부 Competition_Playbook_v4의 보고서31개를 합쳐32개 차이가 관찰됐다. 과거 기준의 생성 시점·동시 작업 작성자는 이 대조만으로 판단할 수 없다. 해당 내용·감사 판정은 수정하지 않았고 자동 복구도 하지 않았다.

따라서 ‘프로젝트 전체가 작업 전과 완전히 동일하다’고 선언하지 않는다. 최종 관찰값은 `evidence/preservation_comparison.json`이 우선한다. 세션 기준에서 phase3p UI, AGENTS.md, 데이터 승인 파일·원본 데이터의 차이는 관찰되지 않았다. 원본 CSV·Playbook을 data/raw로 복사하지 않았다.

추가로 최종 대조 시 `phase4p/readiness/` 아래 신규 파일들이 관찰됐다. 이 디자인 에이전트가 생성한 파일이 아니며 내용·권한·검증 판정을 대신 평가하지 않았다. 경로 목록은 `session_added_outside_write_root`에 보존했고 해당 경로에 쓰거나 정리하지 않았다.

## BLOCKED / UNVERIFIED / 미실행

- `BLOCKED_NOT_ATTEMPTED`: Antigravity CLI 자동 호출. 수동 요청 파일만 생성했다.
- `SKILL_NOT_EXECUTED`: 외부 디자인 CLI·검색·detector. 문서 기반 원칙 적용은 수행했다.
- `UNVERIFIED`: 제주 폰트 바이너리의 앱 동봉·형식 변환 조건, 추천 WOFF2의 OpenType 테이블 상세(Brotli 확장 부재), 전체 확장 한글·모든 OS 숫자 shaping.
- `NOT_RUN`: 실제 Streamlit 브라우저·기능 회귀, 실제 브라우저 확대·스크린리더·실기기 터치·저사양 성능 벤치마크. 200% CSS zoom 모사와 폭별 레이아웃만 확인했다.
- `PENDING_REVIEW`: 디자인 독립 검증. 새 요청은 ANTIGRAVITY_REVIEW_REQUEST.md에 있으며 실제 응답은 아직 없다.
- 상표 유사성 전수 조사·이름 등록 검토, 어두운 테마, LIMITED 별도 렌더 시안은 미수행이다. LIMITED 통합 동작은 문서로 명세했다.

유료 API/LLM 호출0, Git push0, 대회 제출0, 인증정보 변경0, 프로젝트 데이터 외부 업로드0. 공개 출처 읽기와 공식 폰트 다운로드만 수행했다.

## 산출물 목록과 MAIN 인수인계

필수 보고서11개: DESIGN_RESEARCH, CURRENT_UI_CRITIQUE, BRAND_DIRECTION, FONT_COMPARISON, LICENSE_REGISTER, ILLUSTRATION_CONCEPTS, DESIGN_SYSTEM_DRAFT, WIREFRAME_SPEC, ANTI_SLOP_REVIEW, STREAMLIT_INTEGRATION_PLAN, 본 보고서. 여기에 FILE_INDEX.json, 수동 독립 검증 요청, tokens JSON/CSS, SVG4개, WOFF2 3개+OFL2개, 정적 HTML5개+CSS1개, PNG11개, 통합 TOML/CSS 초안, 수집·제작·렌더·최종 검사 스크립트와 증거가 있다. 전체 실제 경로·바이트·SHA-256은 FILE_INDEX가 정본이다. manifest 자신의 해시는 순환 참조를 피하기 위해 최종 응답에 별도로 기록한다.

MAIN은 `mockups/index.html`과 PNG에서 방향을 검토하고 STREAMLIT_INTEGRATION_PLAN의 파일별 제안에 따라 테마→폰트·심볼→레이아웃 순으로 적용한다. `integration/`는 병합 재료이며 그대로 복사해 전체 설정을 덮어쓰지 않는다. `assets/fonts/`의 권리 고지를 유지하고 제주 폰트·연구 원문은 앱 static에 옮기지 않는다. 기존 엔진·상태·분모·Trace·export 의미는 유지한다. 실제 통합 후 기존 기능 테스트와 실제 브라우저 접근성 검증, 수동 Antigravity 독립 검증이 남아 있다.
