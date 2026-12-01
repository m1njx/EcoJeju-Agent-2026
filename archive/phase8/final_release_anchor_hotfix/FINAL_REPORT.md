# RELEASE_ANCHOR 최종 수정 보고

신규 실행 ZIP: `release/EcoJeju_Agent_Anchor_Repaired_PRIVATE.zip`  
크기 80,173,417바이트  
SHA-256 `f651201f2f1b9dc8c2f9477be023b34f9f14dd7dcf468a2fc344f592f9d1bd13`

원인은 부분 설치 복구 런처를 수정한 뒤 배송 Manifest만 갱신하고 이전 Anchor의 런처 해시 갱신을 누락한 것이다. 실제 런처는 기존 승인 사본 및 독립 QA가 확인한 diff와 완전히 같았다. 변경 파일은 Anchor와 배송 Manifest 두 개다. 실제 런처·Manifest·Anchor의 런처 SHA-256은 모두 `0ade2429f5fd43f79833d13688b0a9da7d6da53aa6f16926addf1c93e4ae7bd3`. Anchor는 Manifest 안의 항목이므로 Anchor를 먼저 고정하고 Manifest를 갱신한 뒤 ZIP에서 모두 재대조했다.

정식 검증기 일반 및 `python -O`는 각각 66/66 통과했고 check-zip은 115파일 VALID다. Mac에서 QA-820-01 반례 및 정상 재실행을 포함한 설치 복구 12항목, 실제 런처 경로에서 부분 파일 보존을 확인했다. Q08→Q09→Q10, Q10→인구, Q03→Q06 및 완료 계약·허위 999·다운로드, 모의 승인·중복/보안 회귀가 통과했다. `evidence/` 참조. Windows 파일 잠금은 모의 시험이고 Windows 실기기 확인은 아니다.

비키 항목 53개 및 중첩 압축 39개 CRC 통과, wheel 38개 및 CMD 보존, ZIP 내부 PDF 0건. 키 원문을 읽지 않았으므로 키 항목 CRC는 NOT_VERIFIED이며 평가 키 사용 가능성도 이번에 재확인하지 않았다. 실제 유료 API 요청 0회. 이전 ZIP과 PDF는 변경하지 않았고, PDF SHA-256 `89ddf388f955ca764b328bb7b04c83f25140c890f6265e3045ea01c8eead5afc`를 확인했다.

독립 Codex QA는 PENDING_REVIEW이며 그 완료 전 USB 폴더는 만들지 않았다. Windows 실기기는 WINDOWS_RETEST_PENDING이며 대회 제출은 수행하지 않았다. 다음 절차는 `CODEX_QA_HANDOFF.md` 참고.
