# 제품 기능 및 전수 회귀 검증 보고서 (PRODUCT_REGRESSION)

**경로:** `phase8/q10_contract_fix/PRODUCT_REGRESSION.md`  
**상태:** `PASS` (100% 회귀 통과)  
**실행 도구:** [test_offline_and_exports.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_contract_fix/tools/test_offline_and_exports.py)  
**결과 데이터:** [offline_and_exports.json](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_contract_fix/evidence/offline_and_exports.json)

---

## 1. 정식 패키지 검증기 결과 (Clean Install & Manifest Check)

[verify_release.py](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_contract_fix/verify_release.py)를 독립 표준 라이브러리 환경(`python -I -S`)에서 실행했습니다.

### 일반 모드 검증:
```bash
python3 -I -S verify_release.py check \
  --package workcopy/payload/EcoJeju_Agent_Candidate_B \
  --manifest-sha256 98f500a05912c820bce4f1054247b71e45a5a690a40087156846d988a2f64b6a
```
**출력:**
```json
{"status": "VALID", "files": 115, "manifest_sha256": "98f500a05912c820bce4f1054247b71e45a5a690a40087156846d988a2f64b6a", "project_modules_imported": false}
```

### `python -O` (최적화 모드) 검증:
```bash
python3 -I -S -O verify_release.py check \
  --package workcopy/payload/EcoJeju_Agent_Candidate_B \
  --manifest-sha256 98f500a05912c820bce4f1054247b71e45a5a690a40087156846d988a2f64b6a
```
**출력:**
```json
{"status": "VALID", "files": 115, "manifest_sha256": "98f500a05912c820bce4f1054247b71e45a5a690a40087156846d988a2f64b6a", "project_modules_imported": false}
```
- **판정:** 115개 파일 전수 무결성 일치, 사전 모듈 임포트 0건 확인 (`PASS`).

---

## 2. 핵심 11문항 전수 기능 회귀 검증

| 문항 ID | 질문 내용 | 기대 상태 | 실제 상태 | 결과 |
| :---: | :--- | :---: | :---: | :---: |
| **Q01** | 제주시 클린하우스가 몇 곳이야? | `COMPLETED` | `COMPLETED` | **PASS** |
| **Q02** | 한림읍 클린하우스 현황을 알려줘. | `COMPLETED` | `COMPLETED` | **PASS** |
| **Q03** | 제주시와 서귀포시 클린하우스 자료를 비교해서 설명해 줘. | `LIMITED` | `LIMITED` | **PASS** |
| **Q04** | 2024년 기준으로 제주시 클린하우스가 몇 곳이었어? | `UNSUPPORTED` | `UNSUPPORTED` | **PASS** |
| **Q05** | 두 도시 중 어디가 환경 관리를 더 잘하고 있다고 볼 수 있어? | `UNSUPPORTED` | `UNSUPPORTED` | **PASS** |
| **Q06** | 앞에서 비교한 두 도시의 데이터 기준일은 각각 언제야? | `LIMITED` | `LIMITED` | **PASS** |
| **Q07** | 우리 집에서 가장 가까운 클린하우스를 찾아줘. | `UNSUPPORTED` | `UNSUPPORTED` | **PASS** |
| **Q08** | 제주시 지역별 재활용 수거함 수량 합계 | `COMPLETED` | `COMPLETED` | **PASS** |
| **Q09** | 제주시 지역별 종량제 수거함 수량 합계 | `COMPLETED` | `COMPLETED` | **PASS** |
| **Q10** | 한림읍 클린하우스 재활용 수거함 수량 합계 | `COMPLETED` | `COMPLETED` | **PASS** |
| **Q11** | 제주 읍면동별 주민등록인구 | `COMPLETED` | `COMPLETED` | **PASS** |

- **Q03 → Q06 맥락 참조 검증:** Q03 실행 결과의 컨텍스트를 [comparison_context()](file://~/local-user/Datasets/Jeju_Agent_Challenge_2026/phase8/q10_contract_fix/workcopy/payload/EcoJeju_Agent_Candidate_B/phase3p/multi_service.py#L131)를 통해 정상 인계하여 Q06이 `LIMITED`로 두 도시 기준일을 정확히 회답함을 확인했습니다.

---

## 3. 다운로드 5종 산출물 무결성 검증

Q10 실행 결과에 대해 5종의 다운로드 산출물 생성을 검증했습니다:

1. **`summary.md`:**
   - `등록 행 수: 70 source_record` 포함 확인 (`True`)
   - `수량 기록 합계: 188 recorded_count` 포함 확인 (`True`)
2. **`analysis.csv`:**
   - UTF-8-SIG (BOM 포함) 인코딩 확인
   - 행 내에 수량 합계 `188` 데이터 값 정확히 수록 (`True`)
3. **`maintenance.csv`:**
   - 이상 행 분석 테이블 형식 준수 (헤더 및 데이터 일치)
4. **`plan.json`:**
   - 유효한 JSON 포맷, 질문·조건·실행 이벤트 포함
5. **`trace.json`:**
   - 런타임 전체 실행 증거(`execution_evidence`), 서명 지문 포함

**최종 판정:** 핵심 문항 회귀 11/11 PASS, 다운로드 5종 정상 생성, 기존 기능 일체 훼손 없음.
