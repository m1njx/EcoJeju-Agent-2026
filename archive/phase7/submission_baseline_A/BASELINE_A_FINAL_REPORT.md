# Submission Baseline A 동결 최종 보고

**백업 확보: FROZEN_VERIFIED**. Gemini가 READY_FOR_USER_TESTING으로 인수한 RC6.1의 실제 실행 ZIP과14쪽 기획 PDF를 바이트 그대로 복사했다. 원본 및 이전 RC는 수정하지 않았다. Phase7.3/7.4의 MAIN 개선은 자동 반영하지 않았으며, 런타임 ZIP을 새로 빌드하지 않았다.

| 기본 보관본 | 크기(bytes) | SHA-256 | 원본과 일치 |
|---|---:|---|---|
| `submission/EcoJeju_Agent_RC6_1.zip` | 1,086,920 | `a28bf8b79bcafdd794900faa37a1b6ad59b4af5d5342a9a513262b280f76e619` | YES |
| `submission/EcoJeju_Agent_RC6_1_proposal.pdf` | 226,062 | `183328181fc7dd9bc2da09b3eaea53638938fd6f845fb207a426227656037413` | YES |

동결 시각: 2026-11-17T20:08:09.988777+09:00. 제출 마감은 사용자 지정 **2026-11-20 10:00 KST**로 기록했다. 마감이 자동 제출 권한을 부여하지 않는다.

## 실제 실행 검증

- 백업 ZIP을 새로운 임시 경로에 풀고, 안내된 `python3 -I -S launch_product.py --port 8650 --no-browser --no-live-api`를 실행했다. 새 HOME·새 `venv_rc6_1`을 만들었고 고정 의존성36개를 PyPI HTTPS로 설치했다. 최초 설치에 네트워크가 필요하며 wheelhouse가 없어 완전 오프라인 최초 설치를 주장하지 않는다.
- 배포 파일106개를 프로젝트 코드 import 전에 검증하는 기존 경로를 그대로 사용했다. 검사기/앵커/payload의 외부 기준을 기존 QA 해시와 대조했다. 같은 ZIP/JSON만으로 배포자 진위나 전자서명을 보장하지 않는다.
- 새 venv의 배포 검사 **54 PASS / 0 FAIL / 0 ERROR / 0 SKIP**. 기존5문항·7개 지표·출처·완료 계약·안전한 거절·승인/비용 음성 fixture를 포함한다.
- 실제 Chrome **34기록**, Desktop1440×900·Mobile375×812. OFFLINE/Mock,4종 자료·7개 지표, Source/Metric/Finish, 병렬 LIMITED, 미지원 면적, 미승인 LIVE 차단·OFFLINE 복구를 검증했다. **다운로드160파일**을 직접 수신하여 질문·수치·출처·상태·BOM·CSV 수식 방어를 확인했다. 콘솔/페이지 오류0, 검사 화면의 수평 overflow0이다. 기존 독립 QA의5폭 검사는 역사적 근거이며 이번 신규 검사는2폭이다.
- 전용8650 서버는 검증 후 자신의 프로세스만 정상 종료했다. 기존8599/8600/8610/8616/8636/8646은 종료하지 않았다. 원본 보호 대조 **PASS_EXISTING_ORIGINALS_WITH_CONCURRENT_QA_ADDITIONS**이며 새 MAIN 기능 수정0, 실제 OpenAI/공공데이터 API0, 운영 원장 변경0, 키/.env.local 내용 조회0, Git push·배포·제출0이다.

보존 모니터는 새 독립 QA 경로 phase0/antigravity/reviews/phase7_4_final_external/에59개 파일이 추가된 것을 감지했다. 원래95,589개 파일의 변경/삭제와 비밀파일 메타데이터 변경은0이다. 원시 모니터의 UNEXPECTED_CHANGES_OBSERVED를 지우지 않고 preservation_assessment로 외부 QA 추가를 구분했다. 새 QA 결과를 Baseline A의 코드·문서 선택에 자동 반영하지 않았다.

## PDF 및 문서

기본14쪽 PDF를 전 페이지 렌더링·검수했다. 한글·이미지·표의 유실/페이지 밖 문자0. 4종 자료·Agent·Tool Calling·과거7문항 Live와 최신 제품 미실행·Windows/키 설정 요약을 확인했다. 상세 설치·서버 키 설정은 실제 ZIP의 START_HERE와 일치하는 reference_docs에 보존했다. 원본14쪽의 제작 당시 ‘제품 QA 대기’와 일부 포괄적인 품질 설명은 PDF_AUDIT에 보충했으며 원문을 소급 수정하지 않았다.

향후 비전이 일반적인 데이터 확장 원칙에 머물러 있어 **별도15쪽 문서 후보 R1**을 만들었다. 현재 기능과 지도/주변 탐색/지자체 안내/뉴스·영상/주민 참여 계획을 구분하고 전15쪽을 렌더링·자체 검수했다. 원본14쪽 PDF가 계속 기본본이다. 후보는 `candidates/`에만 있고 독립 QA **PENDING_REVIEW**이며, 독립 QA·사용자 선택 전에는 기본본을 대체하지 않는다. 실행 ZIP은 후보 PDF 제작 중에도 변경하지 않았다.

## 제출 상태

**SUBMISSION_READINESS = NOT_READY**. Windows 실환경 NOT_VERIFIED, 기존 보안 Major2건의 독립 해소 확인 미완료(PENDING/제출 게이트상 미해결), 최신 제품 GPT Live 종단 미검증, 평가 전용 키 제공 준비, 사용자 최종 제출 승인이 남아 있다. 기존7문항 Live PASS를 새 제품 전체의 실제 Live PASS로 전용하지 않았다.

복사 문서/데이터·의존성 명세는 reference_docs, 실행 증거는 evidence, 실제 화면은 screenshots, 전페이지 검수 이미지는 pdf_pages에 있다. BASELINE_A_MANIFEST와 SHA256SUMS로 파일을 대조할 수 있다. 이번 작업은 Baseline A 확보에서 종료하며 추가 기능 개발로 넘어가지 않는다.
