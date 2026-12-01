# 실제 MAIN UI 연결

Deep Forest의 sidebar·헤더·로컬 SUIT/SUITE·SVG·질문 폼·추천 질문·Result-First canvas·표/차트·근거/Trace·다운로드·9개 상태·모바일 구조를 유지했다. 디자인 원본과 CSS/폰트/이미지를 변경하지 않았으며 Citrus 재디자인은 시작하지 않았다.

true에서만 데이터셋 탐색4종/선택 Source 현황 실행 버튼을 제공한다. 표시 Source는 raw/processed 해시·버전·라이선스·단위·날짜 의미·후보 상태를 포함한다. 새로운 지표 결과는 실제 Runtime과 연결되고 숫자/품질 집계는 실행 값에서 나온다. B지역8은 별도 버킷이며 C인구43은 사람 단위 차트다. 비교는 LIMITED 표만, 미지원은 무수치 설명과 요구별 지원 정보를 표시한다.

false는 기존 service와 표시 경로를 유지한다. true에서도 CCTV/수거함 수량 합계는 원래 Agent/완료 계약을 사용해 기능을 보존했다. 새 result 표현은 receipt에 묶이고 user question과 source/metric/filter가 어긋나면 export를 거부한다. 세션의 Feature Flag가 바뀌면 과거 result를 초기화한다.

편집 취소의 지연 콜백이 analysis 삭제 후 도착할 때 KeyError가 나는 AppTest 반례를 재현했다. 마지막 결과가 없으면 취소는 no-op으로 방어했다. 큐에 넣는 추천/선택 Source 질문은 초안과 분리했고 선택 Source와 실행 결과 Source도 대조했다. 신규 UI AppTest4 PASS에는 두 모드 상태·초안 stale 방지·오류 복구·Source 선택의 연결이 포함된다.

실제 브라우저: 요구 상태9×5해상도×2모드를 포함한114개 확인, 파일320개 검사, 최종 코드 새 세션10개 추가 확인. Source selector는 Desktop/Mobile에서 실제B Source Trace까지 확인했다. 이미지와 수치는 목업이 아닌 현재 MAIN app.py에서 캡처했다.

알려진 네이티브 제약: toolbar 작은 터치 영역·편집 팝오버 자동 닫힘·Esc 포커스·일부 네이티브 아이콘 설명은 기존 Minor다. 보조적인 취소 직후 즉시 재질의 연속 제스처 자동화는 전환 DOM/팝오버 때문에 일부 타임아웃해 전 시퀀스 자동화 보장은 UNVERIFIED로 남긴다. 이 결과를 정상 통과로 바꾸지 않았으며 기본9상태/수치/출처/다운로드 검사와 구분한다. 원래 디자인을 크게 바꿔 회피하지 않았다.

기본값은 ECOJEJU_MULTI_SOURCE_ENABLED=false다. 신규3종은 검증된 후보 지표 범위만 연결하며 공식 운영 GO는 기존 제주시20251224 CSV1종이다. 통합 자체 검증 PASS는 최종 운영·배포·제출 승인이 아니다. 새 통합 코드의 독립 Codex QA/Antigravity 검증은 PENDING_REVIEW, 신규 다중 Source Live LLM은 PENDING이다. 운영 통합 승인 상태 PRODUCTION_INTEGRATION_PENDING / MAIN_INTEGRATION_READY=false를 유지한다.
