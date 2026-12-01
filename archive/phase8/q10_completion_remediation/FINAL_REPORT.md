# ECOJEJU-AGENT — PHASE 8.13 종합 최종 보고서
## Q10 실시간 Chrome GPT LIVE 완료 실패 원인 규명 및 독립 조사

**프로젝트 루트:** `~/local-user/Datasets/Jeju_Agent_Challenge_2026`  
**보고서 경로:** `phase8/q10_completion_remediation/FINAL_REPORT.md`  
**책임:** Antigravity Engineering / Investigation Lead  
**일자:** 2026-11-19  
**최종 원인 판정:** **메커니즘 수준: `CONFIRMED`** / **원문 페이로드 수준: `LIKELY`**  
**외부 유료 API 호출:** 0건 (100% 무과금 로컬 환경 검증)  
**비밀정보 접근:** 0건 (`.env.local` 비접근)  
**기존 동결 릴리스 변경:** 0건 (완전 불변 보존)

---

## 1. 개요 및 임무 목표

Phase 8.12 실시간 Chrome GPT LIVE 평가에서 Q08(재활용 지역별 3,753개)과 Q09(종량제 지역별 2,603개)는 성공적으로 통과했으나, **Q10(`한림읍 클린하우스 재활용 수거함 수량 합계`)**은 3건의 정상 HTTP 200 응답(Seq 25, 26, 27)을 수신한 직후 제품 완료 검증 단계에서 `LEGACY_QUANTITY_COMPLETION_INVALID` 오류로 중단되었습니다.

본 Phase 8.13의 목표는 다음과 같습니다:
1. Q08/Q09(성공)와 Q10(실패) 간의 정밀 차이 분석(Differential Analysis)을 수행한다.
2. Q10의 구체적인 실패 원인을 증거 기반으로 조사하고, 판정 기준(`CONFIRMED` / `LIKELY` / `UNKNOWN`)에 따라 명확히 규명한다.
3. 추측성 변경이나 신규 기능 개발, 188 하드코딩, 잘못된 모델 응답의 맹목 승인을 엄격히 금지하고 최소 수정안을 평가한다.
4. 100% 로컬 무과금 모의 실행(Cases A~K)을 통해 실패를 재현하고 정식 검증기 및 무결성을 입증한다.
5. 총 10종의 한국어 보고 산출물을 완비한다.

---

## 2. 핵심 조사 결과 요약

### 2.1 실패 메커니즘의 규명 (`CONFIRMED`)
- **Q08/Q09:** 전체 26개 읍면동 집계로서 도구 결과에 제주시 전체 합계 스칼라가 존재하지 않고 "그룹별 사실(Facts)"만 26개 제공됩니다. 시스템 프롬프트의 지시(`"그룹별 facts를 claims로 열거하지 않는다. finish_claims 참조 하나만 finish에 복사한다"`)에 따라 모델이 주어진 참조(`payload.record_count = 1294`)를 그대로 복사 제출하여 성공했습니다.
- **Q10:** 한림읍 단일 필터 집계로서 도구 결과의 사실(Facts)에 질문의 직접적인 정답인 **`수량 기록 합계: 188`**이 단일 스칼라로 노출됩니다. 그러나 런타임 완료 참조(`finish_claims`)는 데이터 연계 증거 경로인 **`payload.record_count = 70`**만을 허용하고 있습니다.
- 사용자가 "수량 합계"를 질문했기 때문에, LLM은 인지적 충돌을 겪으며 의미적 정답(188)을 클레임(`value: 188` 또는 `payload.sum`)하려 시도했습니다.
- 검증기([validation.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/workcopy/payload/EcoJeju_Agent_Candidate_B/phase2p/ecojeju_agent/validation.py#L48-L60))는 `record_count`의 실제 값인 70과 클레임 값 188의 불일치, 또는 미허용 경로(`payload.sum`)로 인해 `UNSUPPORTED_CLAIM` 예외를 발생시켰습니다.
- 상위 서비스([multi_service.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/workcopy/payload/EcoJeju_Agent_Candidate_B/phase3p/multi_service.py#L145-L150))는 타임아웃을 제외한 모든 비정상 상태 코드를 단일 에러인 `LEGACY_QUANTITY_COMPLETION_INVALID`로 매핑하여 세션을 `HALTED` 시켰습니다.

### 2.2 원문 페이로드 수준 판정 (`LIKELY`)
- Phase 8.12는 비진단 프로덕션 빌드였기 때문에 Seq 27의 HTTP 응답 원문 JSON 문자열이 디스크에 기록되지 않았습니다.
- Seq 27의 토큰 크기가 52토큰으로 Phase 8.8 성공 시의 56토큰(119자) 대비 약 4토큰 차이가 관측된 바, `finish` 클레임의 특정 변형(경로 변경 또는 필드 생략/값 변형)이 발생했음이 가장 유력(`LIKELY`)하나, 단일 문자열로 단정할 수는 없습니다.
- 따라서 원인 판정은 **메커니즘 수준: `CONFIRMED`**, **원문 페이로드 수준: `LIKELY`**로 이원화하여 과학적 정직성을 확보했습니다.

---

## 3. 로컬 재현 검증 결과 (Cases A ~ K)

[reproduce_all_cases.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/tools/reproduce_all_cases.py)를 통해 총 11가지 시나리오를 검증했습니다:

1. **Case A (Phase 8.8 정상 복사):** `value: 70` 제출 시 `status: COMPLETED`, `completion_valid: true` (성공).
2. **Case B (수량 정답 188 클레임):** `value: 188` 제출 시 `UNSUPPORTED_CLAIM` 발생 -> `LEGACY_QUANTITY_COMPLETION_INVALID` (정확히 재현).
3. **Case C (임의 경로 `payload.sum` 생성):** `path not in CLAIM_PATHS`로 인해 `UNSUPPORTED_CLAIM` 발생 -> 동일 에러 매핑.
4. **Case D (그룹 경로 `payload.groups[0].sum` 생성):** 미허용 경로로 동일 에러 매핑.
5. **Case E (빈 클레임 `claims: []`):** 요소가 없어 통과 (`COMPLETED`).
6. **Case F (`result_id` 생략 클레임):** 값 일치 시 통과 (`COMPLETED`).
7. **Case G (Step 2에서 `group_by='읍면동 명'` 제안):** 2단계에서 `INTENT_MISMATCH`로 즉시 중단되어 `calls: 2`로 끝남 -> Phase 8.12의 3건 호출 사실과 달라 배제됨.
8. **Case H (Step 2에서 `query` 제안):** 재계획 루프로 진입하나 완료 불가 -> Phase 8.12 토큰과 달라 배제됨.
9. **Case I (Step 3에서 `aggregate` 반복):** 추가 호출(4회차)이 필요하므로 Phase 8.12의 3회 단독 종료 사실과 달라 배제됨.
10. **Case J (토큰 차이 정밀 분석):** 56토큰 vs 52토큰 간의 페이로드 길이 및 토큰 축약 분석 완료.
11. **Case K (핵심 문항 전수 회귀 검증):** OFFLINE 코어 11문항 100% 통과, MockLive 시퀀스 분리 검증 완료.

---

## 4. 정식 패키지 검증기 및 무결성 결과

[verify_release.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/verify_release.py)를 `python3 -I -S` 및 `python3 -I -S -O` 환경에서 독립 검증했습니다:
```json
{"status": "VALID", "files": 115, "manifest_sha256": "dcd483e8b0a9743622f7b6f87b55df7cb592d2973f50f31e7567f69732c516ac", "project_modules_imported": false}
```
두 모드 모두 115개 파일 전수 VALID 판정을 획득했습니다.

---

## 5. 최종 결론 및 권고사항

1. **추측성 코드 수정 금지:**
   - 보존된 증거만으로는 Seq 27의 원문 응답 바디를 100% 특정할 수 없으므로, 비진단 상용 코드에 임의의 추측성 패치를 적용하지 않고 불변 보존합니다.
2. **진단 저널 활성화 하에서의 제어된 실시간 재시험(Controlled Diagnostic Retest) 권고:**
   - [LIVE_RETEST_PLAN.md](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/LIVE_RETEST_PLAN.md)에 따라 Q10 단 1문항에 대해 안전한 진단 로깅(20단계 저널) 하에서 최대 3회 API(약 USD 0.015)의 제어된 재실행을 수행합니다.
   - 포착된 원문 응답 바디를 육안 확인한 후, 필요 시 [MINIMAL_FIX_REPORT.md](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_completion_remediation/MINIMAL_FIX_REPORT.md)의 후보 4(Provider 지침 및 finish 도구 설명 명확화)를 1회 최소 패치하여 최종 제품 무결성을 완성하는 것이 최선의 경로입니다.
