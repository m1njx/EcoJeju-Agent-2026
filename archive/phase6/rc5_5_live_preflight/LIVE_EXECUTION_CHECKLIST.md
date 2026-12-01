# 실제 Live 전 실행 체크리스트

아래는 실행 계획이며 현재 API 실행 명령이 아니다. 이번 API/인증/DNS/TLS 통신0회.

|검사|이번 상태|증거·다음 조건|
|---|---|---|
|AGENTS·최신 Gemini 판정|확인|RC5.4 FINAL_AUDIT_REPORT/status/REAL_LIVE_ENTRY_VERDICT: READY_FOR_CONTROLLED_LIVE|
|감사본 무결성|PASS|외부 verifier SHA와 application Manifest 고정,106파일 검증|
|MAIN과 감사본 코드|PASS, 배포 경로 차이 구분|10소스 대조. candidate.py의 데이터 anchor만 감사된 상대 경로용 값이며 나머지 코드 동일|
|2603 vs3753|PASS|서로 다른 count 컬럼, 같은 Source/버전/전체1,294행|
|신규 Source 해시|PASS|4 Source의 원본5·가공3파일, 재배치 메타데이터만 차이|
|7문항 Oracle·완료/다운로드|PASS, Mock 한정|7문항/35파일, normal 및 -O 의미 결과 동일|
|최신 독립 unit 재실행|PASS|23 PASS/0 FAIL/0 ERROR/0 SKIP|
|순수 사전 계획 가드|PASS|8/8 fixture; 현 계획은 예상 종료코드2로 BLOCKED|
|총16회로7문항|BLOCKED|현재 최소21회. 줄인 실행 범위 등 새 승인 계획 필요|
|신규 사용자 승인·외부 원장|미발급|원장 위치·질문 해시·만료·cap합계·원자 예약 검증 후 발급|
|키 공급 가능성|정적 확인만|기존 verifier의 LIVE+명시 승인+GRANTED 검사 후 환경 주입. 실제 키 접근/존재 확인 안 함|
|SSL 검증|코드 유지 확인|Provider default SSL context CERT_REQUIRED/check_hostname. 실제 인증서 연결 미실행|
|계정·모델 접근|UNVERIFIED|이번 인증GET/Responses 없음. 차기 승인 범위에서 확인|
|DNS/HTTPS|NOT_RUN|프로젝트 API 접근 이번 금지. 공개 Docs 열람만 별도 수행|
|Windows 실제 실행|NOT_VERIFIED|기존 정적 개선 보존, 실제 환경 미사용|
|보안 독립 QA|PENDING|통제 Live 진입 허용과 별도|

## 신뢰된 Runner와 비밀 공급

현재 기준 Runner는 `phase6/rc5_4_pre_live_stabilization/verify_application.py`다. 외부에서 신뢰한 verifier SHA `f847e2e2f74ee135452fa714e3afc7c9d1e04083479a0fb71126bbe3aa790c2a`와 Manifest SHA `8be671a7ad4df8c383876975f05a75973c1face95cc1bc5dbcd64f7c1a9a3235`를 먼저 대조한다. 둘을 같은 변조 가능한 배포 폴더에서 얻는 것만으로 외부 신뢰가 생기지는 않는다.

실제 CLI에서 `analyse`, `--provider LIVE`, `--approve-api-use`, `--evaluation-ledger`, `--approval-id`, `--multi-source`, `--question`, `--output`, `--package`, `--manifest-sha256`가 존재함을 코드로 확인했다. 현재 보고서는 실행 가능한 Live 명령을 발행하지 않는다. 모든 조건 확정 전 실행하면 안 된다.

이 Runner는 프로젝트 모듈 import 전에 전체 파일 목록/해시를 검사하며 키 파일을 읽지 않는다. LIVE+명시 승인·원장 GRANTED metadata 검사를 거쳐서만 환경 `OPENAI_API_KEY`를 자식으로 전달하고, 서비스는 정확한 질문 SHA까지 재검사한 다음 전송 직전에 원자 예약한다. OFFLINE/MOCK_LIVE에는 키를 전달하지 않는다. 승인 후 사람이 관리하는 보안 실행 환경에서 주입하는 경로를 정적으로 확인했을 뿐 실제 비밀 공급 검사는 하지 않았다.

기존 `local_run.py`의 `auth/app/dry-run`은 `.env.local`을 로딩할 수 있으므로 이번에는 어느 명령도 실행하지 않았다. 해당 로컬 개발기능을 새 격리 평가 원장의 승인·배치 한도 대신 사용하지 않는다. 키를 CLI 인자·프롬프트·파일/보고서/Trace로 전달하지 않는다. Future `.env.local` 로더 연결이 필요하면 별도 승인된 안전 래퍼를 검토하며 현재 자동 결합된 것으로 주장하지 않는다.

## 승인 이후의 순서

원본/고정 anchor 재확인 → 승인된 축소/조정 계획의 총 cap 검증 → 질문별 외부 평가 원장 등록 → 승인된 비밀 주입 → 허용된 인증 점검 → 미사용 grant/질문 해시 확인 → 요청 직전 cap/원자예약 → HTTP·usage 검증 → Tool·Source·Metric·지역·Finish·Oracle·다운로드 대조 → 하나라도 실패하면 세션 종료. 과거 ID/실패 세션 재실행 금지.

## 이번 실제 재현 명령

```sh
python3 -B -I -S phase6/rc5_5_live_preflight/tools/offline_preflight.py
python3 -B -O -I -S phase6/rc5_5_live_preflight/tools/offline_preflight.py
python3 -B -I -S phase6/rc5_5_live_preflight/tools/check_sources.py
python3 -B phase6/rc5_5_live_preflight/tools/test_plan.py
python3 -B -I -S phase6/rc5_5_live_preflight/tools/check_plan.py
```

마지막 check_plan만 기대 종료코드2(BLOCKED)이며 나머지는0이다.독립 QA23개는 공개 변수만 남긴 환경＋기존 audit_guard/sitecustomize를 PYTHONPATH 선두에 두고 pytest -p no:cacheprovider -q phase0/antigravity/reviews/phase6_rc5_4_external/tests/test_independent_rc54_qa.py 를 실행해 새 evidence/independent_rc54.xml에 저장했다.운영 원본의 캐시·증거를 갱신하지 않는다.
