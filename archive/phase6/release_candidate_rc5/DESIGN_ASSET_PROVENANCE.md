# 파일별 디자인 계보와 권리

기존 MAIN·RC4.1의 회화 PNG는 그대로 보존했다. 생성 모델/프롬프트/제작자/약관 적용·배포 허락은 충분히 확인되지 않아 RIGHTS_UNVERIFIED다. RC5 ZIP/PDF에는 두 PNG와 approved_reference.jpeg를 넣지 않았다. 이번에는 새로운 이미지 생성 API 호출도 없다.

실제 RC5의 대체는 기존 프로젝트 citrus_hallasan.svg/citrus_sidebar.svg다. Phase3-D.5 제작 보고와 SVG 원문으로 직접 도형 제작 기록을 확인했다. AI 코딩 지원으로 작성된 프로젝트 산출물과 외부 이미지 생성 서비스의 생성/배포 약관은 구분한다. 특정 생성 모델의 기록을 만들지 않는다. 기관 공식 심벌이나 실제 시설 지도라고 주장하지 않는다.

패키지 forest.py에서 기존 논리명 두 개를 SVG 파일에 연결하고 실제 확장자에 맞는 MIME을 사용했다. 이 표시 어댑터 외 최신 MAIN4개 UI 파일·서비스·Agent는 그대로다. MAIN 원본을 수정하지 않았다. 구체 diff는 evidence/package_asset_adapter.patch에 있다.

|파일/최종 사용 경로|RC5|제작/제공 기록|조건·결정|SHA-256|
|---|---|---|---|---|
| phase3p/static/citrus/citrus_hallasan.svg | 포함 | 프로젝트 Codex 제작 기록/직접 벡터 도형 | 프로젝트 내부 오리지널 산출물. 임의 CC/MIT 재라이선스 없음. 기관 심벌 아님. | `2ff082a399125835581d384f718ac8da21332a156babd4dcfabdf7f87a58383b` |
| phase3p/static/citrus/citrus_mark.svg | 포함 | 프로젝트 Codex 제작 기록/직접 벡터 도형 | 프로젝트 내부 오리지널 산출물. 임의 CC/MIT 재라이선스 없음. 기관 심벌 아님. | `b5c4505086476708c2f2c1945ba2333dd96d39692817a5df13331283d5cb2738` |
| phase3p/static/citrus/citrus_sidebar.svg | 포함 | 프로젝트 Codex 제작 기록/직접 벡터 도형 | 프로젝트 내부 오리지널 산출물. 임의 CC/MIT 재라이선스 없음. 기관 심벌 아님. | `9df4ab9ce10aaf62f4bc6a101bbeb79e04296fab688224b7bbd149c237e88cb4` |
| phase3p/static/fonts/SUIT-LICENSE.txt | 포함 | 원문 고지 | 폰트 원문 라이선스 고지 | `30d101ee3c35ef629d622d933d261a27b2f60223e0a3b0f36791e569c2b9daa9` |
| phase3p/static/fonts/SUIT-Regular.woff2 | 포함 | Sun typeface | SIL OFL1.1 원문 포함 | `7a1971b4e54d6d797f105f2d8ad2fc5f5d6fd532195f582d74f4403177e83185` |
| phase3p/static/fonts/SUIT-SemiBold.woff2 | 포함 | Sun typeface | SIL OFL1.1 원문 포함 | `a0ea79e549e2ef42930d16c9c5b40600132a7f3661fe0e26a84a20c2c8d182a0` |
| phase3p/static/fonts/SUITE-LICENSE.txt | 포함 | 원문 고지 | 폰트 원문 라이선스 고지 | `4511d445dd33512b573bcb7bea8a690538f46c04f3e72f002fdad7987c8286fa` |
| phase3p/static/fonts/SUITE-SemiBold.woff2 | 포함 | Sun typeface | SIL OFL1.1 원문 포함 | `df96bd67192bc813f95e85f0bd97ea7cce321c2b321203e0c1a9cd7e44128154` |
| phase3p/static/forest/atlas-mark.svg | 포함 | 프로젝트 Codex 제작 기록/직접 벡터 도형 | 프로젝트 내부 오리지널 산출물. 임의 CC/MIT 재라이선스 없음. 기관 심벌 아님. | `2b09c7d895b8f783dd0ac3f03f0e932769976ede1b74d6a9f1a1206a92374435` |
| phase3p/static/forest/basalt-seal.svg | 포함 | 프로젝트 Codex 제작 기록/직접 벡터 도형 | 프로젝트 내부 오리지널 산출물. 임의 CC/MIT 재라이선스 없음. 기관 심벌 아님. | `7cdcc9f39011cde342489926ea52e20cce35c6d7e85451f18fb8079594f7ff6b` |
| phase3p/static/forest/coastal-rule.svg | 포함 | 프로젝트 Codex 제작 기록/직접 벡터 도형 | 프로젝트 내부 오리지널 산출물. 임의 CC/MIT 재라이선스 없음. 기관 심벌 아님. | `ec2e0f1af3de06655585d3142a78bb89baf4d739c43b6e0afe671ed103e1669b` |
| phase3p/static/forest/terrain-ribbon.svg | 포함 | 프로젝트 Codex 제작 기록/직접 벡터 도형 | 프로젝트 내부 오리지널 산출물. 임의 CC/MIT 재라이선스 없음. 기관 심벌 아님. | `d840afde01afd758a4cad1324d8258a42519f1e74995eb256730d11ca083fb38` |
| phase3p/static/citrus/hero_reference_inspired.png | 제외 | UNVERIFIED | RIGHTS_UNVERIFIED | `ace1503a3bc667b0d128c5a2c56b409f0957b4d94fac602e20645a923aa109d6` |
| phase3p/static/citrus/sidebar_reference_inspired.png | 제외 | UNVERIFIED | RIGHTS_UNVERIFIED | `45abc5253d0926b113ffd8cf6683257c2ab604428f09a4ad237e0fc692a1fe70` |
| phase6/visual_reference_review/approved_reference.jpeg | 제외 | 사용자 승인 비교 자료; 원 제작자 불명 | 비교 기준으로만 사용; 파생물 배포 허가로 간주하지 않음 | `b5643885fbbe8c1cd8730aa190faf62a6d523ae3211c617a4a666b100207f2c5` |

승인 이미지와 MAIN과 RC5를 실제 열어 비교했고 screenshots/reference_main_rc5_comparison.png에 나란히 보존했다. 팔레트·브랜드·주황 강조·질문·실제 분석은 유지되지만 회화 질감·감귤 가지 레이어·돌하르방은 다르다. RC5 SVG는 더 평면적이며 데스크톱 장식의 비중도 다르다. 동일 디자인 승인이나 픽셀 일치로 표현하지 않는다. 시안의102·91 등 예시 차트값을 서비스에 복사하지 않았고 실제 원본의117·100 등 실행 결과를 사용했다.

문서 PDF에는 실제 RC5 화면만 넣었다. 내부 비교 이미지는 제출 ZIP/PDF에 들어가지 않으며, 참고 이미지의 배포 권리를 확보했다고 주장하지 않는다. 이 대체 시각의 최종 수용은 Gemini/사용자 검토 대기다.
