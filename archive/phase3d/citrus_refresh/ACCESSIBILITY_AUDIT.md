# 대비 및 접근성

일반 텍스트4.5:1, 큰 글자3:1을 기준으로 토큰과 실제 렌더링을 검사했다.

| 토큰 조합 | 명도 대비 |
| --- | --- |
| text / background | 11.193:1 |
| text / surface | 11.96:1 |
| muted / sourceSurface | 5.323:1 |
| primary / background | 5.27:1 |
| accent / background | 4.577:1 |

실제 OFF/ON·Desktop/Mobile·INITIAL/RESULT/LIMITED/UNSUPPORTED 총 16개 표본, 720개 표시 텍스트 측정은 FAIL0이다. 색상·부모 배경·opacity·글자 크기/굵기를 기록했다. placeholder도 측정했다. 초기 3건은 opacity0/0.33인 전환 중 표본이었으므로 stale DOM/애니메이션 종료 후 다시 측정했으며 초기 증거도 보존했다. 배경으로 숨은 텍스트를 실제 대비 성공으로 세지 않았다.

상태는 색뿐 아니라 COMPLETED/LIMITED/UNSUPPORTED 및 설명·아이콘으로 구분한다. 제목/폼 label/버튼명은 기존 실제 Streamlit 접근성 구조를 유지하고 keyboard Tab 및 focus-visible을 확인했다. 오렌지는 장식에만 쓰고 작은 글씨에는 짙은 accent를 쓴다. 차트 기본 녹색은 white 배경과3:1을 넘는다.

검증 범위는 대비와 기본 키보드/label/표시 구조다. 전체 WCAG AA 인증, 모든 screen reader 조합, native toolbar 실제44px hit를 주장하지 않는다. 기존 native toolbar·popover 자동 닫힘·Esc 후 BODY focus·일부 icon 설명 Minor는 유지된다.
