# Phase3-D.4 제출 후보 UI 기준선

**자체 PASS_WITH_MINOR. 독립 검증 PENDING_REVIEW.** 새 디자인·데이터·Agent 기능 없이 Deep Forest를 보존하고 Minor3건의 수정 가능한 원인을 보완했다. 새 Critical/Major는 검증 범위에서 발견되지 않았다. 최종 배포/대회제출 승인 아님.

- 터치: native28×28→44×44 이상,toolbar22.39→44 이상. 일부 아이콘 설명은 프레임워크 잔여다.
- 대비: 성공16px일반텍스트4.1239→7.6820:1. LIMITED·UNSUPPORTED·빈입력안내7.2607:1. 측정본문/설명/다운로드/편집안내5:1 이상.
- 편집: native overlay로 결과밀림 해소.5해상도 문서위치변화0px·편집 서버실행0·취소Trace bytes동일. 명시실행1회계산·추천초안교체·실패 후 결과제거/재질문 정상.
- 잔여: 실행 후 자동창닫기 미지원,Esc후trigger 포커스복귀 불일관,일부native아이콘명. 추가관찰 자동닫기3건/포커스복귀3건 미충족을 그대로 보고했다. 공식API 한계에 비공개JS 해킹을 적용하지 않았다.
- 고유pytest 1158: **1154 PASS / 4 FAIL / 0 ERROR / 0 SKIP**. 기존UI9·이전MAIN28·독립QA42·신규MAIN16 통과. 기존4FAIL은 과거기대/승인시점/독립실행ID차이,과거QA 자기참조는별도보존. Mock5문항/-O6종PASS.
- 실제브라우저:5해상도×9상태45조합(LOADING5만지연fixture),편집 A~H40검사,현재실행5종×5=25파일 PASS. 추가편집Trace25개. page/console오류0·외부요청0·수평overflow0·폰트/SVG정상.
- 보존:보호6869개변경/누락0. DATA영역수정0,Agent/Registry/승인/CSV/Playbook/DESIGN/기존QA/Live증거수정0,.env내용읽기/수정0,실제API/유료0,push/제출/배포0. 공식GO1종·PlaybookPARTIAL·기존Live상태보존.

현재 버전은 독립 QA 재검증을 위한 제출 후보 기준선이며 RELEASE_BASELINE.json에 실제 코드·폰트·SVG·핵심계약 해시를 고정했다. 기존 과거 PASS를 새 수정에 전이하지 않는다. 미검증은실기기/스크린리더/IME/교차브라우저/전체접근성인증이다.

실행명령: python3 -B phase3d/polish_v3/serve_offline.py → 실제 MAIN app.py,loopback8563,키 없는오프라인. 검증 서버는수집후종료한다. 기존 일반실행은 cwd=phase3p에서 python3 -B -m streamlit run app.py(8513)다. 산출물은 FILE_INDEX.json,재감사는 QA_HANDOFF 및 ANTIGRAVITY_REVIEW_REQUEST를 따른다.
