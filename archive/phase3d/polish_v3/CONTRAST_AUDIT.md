# 실제 텍스트 대비

성공 안내는 SUIT16px 일반 텍스트다. 수정 전 rgb(21,130,55)와 합성 배경[222,240,224.4]에서4.1239:1. 수정 후 글자#155332/불투명 배경#E1F0E4에서7.6820:1. 라벨·상태값·문장으로 의미를 전달하며 색상만 사용하지 않는다.

공식 테마 green/yellow/blue/red TextColor·BackgroundColor를 설치된1.54의 config option 목록으로 확인 후 사용했다. CSS alert 내부 구조를 덮어쓰지 않았다. Deep Forest의 폰트·레이아웃·브랜드색·원본 자산은 보존했다.

| 실제 샘플 | 최저 합성 대비 | 일반 텍스트4.5 기준 |
|---|---:|---|
| success | 7.6820:1 | PASS |
| limited | 7.2607:1 | PASS |
| unsupported | 7.2607:1 | PASS |
| error | 7.2607:1 | PASS |
| caption | 5.5946:1 | PASS |
| download | 5.5946:1 | PASS |
| editor | 5.5946:1 | PASS |

40개 안정 UI 상태·해상도 조합의 표시된 p·제목 샘플에서4.5 미만0, 최저5.053:1. 다운로드/편집 portal은 별도 실제 탭에서3해상도 측정했다. 브라우저 computed color, 조상 배경 알파 합성 및 opacity를 sRGB 상대휘도로 계산했다. 원시 값은 browser_results.json·contrast_extra.json·contrast_summary.json. 이전 LIMITED/UNSUPPORTED 배너 대비는 별도 실측하지 않았으므로 임의의 전후 수치를 만들지 않았다. 빨간 오류색은 TOML 색상 수학 검증5:1 이상이며 실제 브라우저 ERROR는 빈 입력의 노란 안전 안내였다.

기준: [W3C Contrast Minimum](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)의 일반 텍스트4.5 기준을 사용했다. [Streamlit 공식 테마 설정](https://docs.streamlit.io/develop/api-reference/configuration/config.toml)을 참고하고 실제 설치 옵션을 대조했다. 모든 canvas 축·힌트·보조기기·WCAG 전체 인증을 완료했다고 주장하지 않는다.
