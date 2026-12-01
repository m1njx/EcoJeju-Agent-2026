# 실제 사용 자산·공식 이용조건·대회 요건

확인일2026-11-15. 이 확인은 최종 제출 권한/법률 판단을 임의로 승인하는 절차가 아니다. SECURITY_QA_PENDING도 별도 유지한다.

|항목|실제 확인한 근거/범위|상태|
|---|---|---|
|회화 PNG2종|실제 MAIN 파일 hash·크기·메타 key 확인. visual_reference_review/PROGRESS_REPORT는 승인 그림에 맞춰 새로 생성했다고 기록. PNG에는 생성 모델·prompt·권리 메타가 없음. 같은 폴더의 manifest/코드는 배치·복사만 증명|GENERATION_ACCOUNT_PARTIAL / REDISTRIBUTION_RIGHTS_PENDING|
|AI 생성 경위|기존 생성 보고에 기반한 초안을 재사용했다는 사실, 신규 생성/이미지 API0. 생성자·서비스·모델·약관 적용 시점·권리자의 배포 진술은 확보되지 않음|PENDING. 특정 AI 서비스의 약관을 추정 적용하지 않음|
|서귀포15056472|공식 상세 페이지에서 제공기관·CSV·이용허락범위 제한 없음을 재확인. 분석은 고정20240823·SHA31b421...의388행/17지역만 사용|공개 이용조건 확인 / 대회 필수 인정 PENDING|
|도움센터15109194|공식 상세 페이지의 이용허락범위 제한 없음·기관/필드 확인. 현재 입력은 기존 고정 공개 JSON2페이지116건. 이번에 API endpoint 호출/재수집 없음|공개 이용조건 확인 / 인증 API 재호출·대회 적격성 승인과 별도|
|인구3033254|행안부 공식 포털 상세: 월말 주민등록인구·외국인 제외·이용허락범위 제한 없음. 고정20261031의 제주43행 사용|공개 이용조건 확인 / 경계·인구당 비율·필수 자료 인정은 승인하지 않음|
|기존 제주시 GO|DATA_APPROVAL_CURRENT.json·Dacon 사용자 전달5항목·허브1335→포털15110514 기존 LINK 증거|한정GO 유지. 문의 URL/ID 미제공 한계 유지|
|허브/대회 규정|허브 상세 현재 웹 도구 접근 불가. 기존 LINK 증거는 재사용하되 신규3종의 허브 등록·필수 인정으로 확대하지 않음|신규3종 필수 인정 및 제출자 확인 PENDING|
|SUIT/SUITE|로컬 WOFF2·OFL1.1 전문·공식 저장소 계보 확인. 실제 폰트 내용 변경/신규 다운로드 없음|기존 고지·라이선스 포함 조건 유지|
|Playbook|기존 사용 명세: 과거 선택적 검산 DataContract/profile_frame/validate_contract/finite_report. 현재 MAIN Runtime import에는 강한 의존 없음. RC4 payload에 외부 Playbook 코드0. 저작권자/명시 라이선스 미확인|동봉 BLOCKED_RIGHTS_LICENSE_UNVERIFIED. 사용 고지·출처 유지|
|최초 설치|pinned requirements, 설치 완료 clean_venv와 기존 개발 테스트 환경 재사용. wheelhouse/신규 설치 미수행|PyPI 또는 사전 의존성 필요. 완전 오프라인 최초 설치 PASS 아님|
|모바일/IME|Chrome viewport375/390 등의 프로그램 입력·렌더링만 검증. 실제 전화기·한글 조합 입력기는 미검증|PENDING|

공식 재확인 출처: [서귀포](https://www.data.go.kr/data/15056472/fileData.do), [도움센터](https://www.data.go.kr/data/15109194/openapi.do), [주민등록인구](https://www.data.go.kr/data/3033254/fileData.do), [포털 이용정책](https://www.data.go.kr/ugs/selectPortalPolicyView.do). 현재 상세 페이지 조회와 고정 원본 버전·정제 해시 검증은 구별했다. ‘이용허락범위 제한 없음’을 임의의 CC/MIT 라이선스나 대회 필수 인정으로 바꾸지 않았다. 추가 공개·재배포·외부 제출은 수행하지 않았다.

상세 계보 evidence/artwork_provenance.json, 기존 data_governance/dacon_reply_20261112/PLAYBOOK_SUBMISSION_SPEC.md·phase5_data_expansion/LICENSE_AND_USAGE.md·공식 download metadata를 참조한다. 권한 미확정 자산을 허용됐다고 추정하지 않고 RC5 제작·최종 제출 전에 확인한다.
