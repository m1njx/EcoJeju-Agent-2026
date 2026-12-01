# Phase4-P0 Live LLM 연결 준비 결과

작성 2026-11-12T15:43:26.370453+09:00

**연결 준비 구현·자체 검증 완료 / READY_FOR_INDEPENDENT_REVIEW**다. 실제 API·과금 호출0회, 실제 키 조회0회이며 새 코드 독립 검증은 PENDING_REVIEW, 실제 LLM은 LIVE_SMOKE_TEST_PENDING이다. 계정 접근·모델 응답·실제 비용·지연을 검증한 것으로 표시하지 않는다.

AGENTS.md와 Phase3-P 외부 감사 PASS/271회귀·19독립·기존 Playwright10 PASS 기록을 읽었다. 공식 데이터 GO는 최신 승인 JSON의 제주시20251224 한 종이며 이전 감사의 NO_GO를 현재 상태로 재적용하지 않았다. Playbook PARTIAL과 디자인 병행 작업은 별도 보존한다.

공식 OpenAI 문서에서 모델 ID gpt-5.6-luna와 Responses function_call 형식을 확인했다. 해당 모델은 준비 후보이며 계정 접근은 미검증이다. 기존 urllib adapter를 유지하고 providers.py만 수정했다. OPENAI_API_KEY 전용 환경변수, 공식 endpoint·redirect 차단, 요청 문맥/암호화 추론 이력, call_id·자료/필터 연결, HTTP/불완전 응답/비밀 echo 중단, 누적 예산·추정 토큰·usage 숫자 집계를 보완했다. strict=false와 기존 로컬 검증 계약을 유지했다. Engine·Runtime·Metric Registry·Phase3-P UI와 디자인 영역은 수정하지 않았다.

실제 실행: 기존271 PASS, Phase3-P 외부19 재실행 PASS, 신규32 PASS. Legacy24 PASS/1 FAIL은 기존 오답을 기대하는 역사 테스트로 원문/FAIL 보존이다. 고유347개 중346 PASS·1 FAIL·0 ERROR·0 SKIP이며 신규 코드에서 예상 밖 실패는 없었다. 과거 더미 키 이름은 테스트 전용 plugin으로 매핑한 재현 조건을 명시했다. python -O 명시4검사 PASS다.

Mock은5문항 모두 실제 데이터 엔진을 사용해13회 전송으로 완료했다. 정상 전체1294·한림읍70·이름 빈칸1·서귀포 비교 제한·면적 UNSUPPORTED가 확인됐다. 미지원 문항은 로컬 지표 가드로 외부 호출0회이며 LLM의 해석 능력을 검증한 것이 아니다. Mock 예약 추정USD0.0701780는 실제 청구가 아니다. 실전 프로필은16호출·20KB입력·600출력토큰·누적 추정200,000토큰·USD0.20 예약 가드·API자동재시도0회다.

키 설정·사용자 후속 과금/전송 승인·정확한 실행 명령·비용 산정·중단 조건은 API_KEY_SETUP_GUIDE.md/LIVE_TEST_PLAN.md/COST_CONTROL_POLICY.md에 있다. 기본 live_smoke.py는 키 조회 없는 무과금 DRY_RUN이다. 승인 전 Live 실행은 하지 않는다.

남은 검증은 실제 계정 모델 접근/Live Tool Calling/청구 대조와 새 Provider 독립 감사다. 현재 Streamlit 서버가 접근 불가여서 브라우저10건 재실행은 BLOCKED이며 역사10 PASS와 분리했다. 기존 UI100개와 감사·CSV·테스트는 보존했다. Playbook/디자인 영역의 동시 해시 변화는 기록하되 작성자를 단정하지 않았다.

수정1파일: phase2p/ecojeju_agent/providers.py. 신규 코드: live_smoke.py, legacy_key_bridge.py, run_checks.py, tests/, generate_mock_evidence.py, verify_optimized.py, finalize.py. 신규 문서7종·자산 보고·상태·증거 전체는 FILE_INDEX.json을 따른다. 요청서는 ANTIGRAVITY_REVIEW_REQUEST.md이며 자동 전달/실행하지 않았다. Git push·외부 업로드·대회 제출·유료 호출은 없다. 다음은 무과금 독립 코드/프로토콜 감사 후 사용자의 명시적 범위 승인으로 별도 Live Smoke를 진행하는 것이다.
