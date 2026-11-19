"""검증된 로컬 폰트·브랜드 도형·토큰만 UI에 공급한다."""
import base64
from functools import lru_cache
import json
from pathlib import Path
import re

BASE=Path(__file__).resolve().parents[1]
TOKENS=json.loads((BASE/'design/atlas_tokens.json').read_text(encoding="utf-8"))
COLORS=TOKENS['color']
ART={'atlas_symbol.svg','oreum_landscape.svg','basalt_data.svg','coast_tangerine.svg'}
FONTS=(('SUIT','SUIT-Regular.woff2',400),('SUIT','SUIT-SemiBold.woff2',600),('SUITE','SUITE-SemiBold.woff2',600))


@lru_cache(maxsize=1)
def stylesheet():
    # root cwd에서도 CDN/static 경로 오류 없이 로컬 원본을 사용할 폰트 폴백이다.
    faces=[]
    for family,name,weight in FONTS:
        raw=(BASE/'static/fonts'/name).read_bytes()
        if raw[:4]!=b'wOF2':raise ValueError('INVALID_LOCAL_FONT')
        encoded=base64.b64encode(raw).decode('ascii')
        faces.append(f"@font-face{{font-family:'{family}';src:url(data:font/woff2;base64,{encoded}) format('woff2');font-weight:{weight};font-style:normal;font-display:swap;}}")
    if any(not re.fullmatch(r'#[0-9A-Fa-f]{6}',value) for value in COLORS.values()):
        raise ValueError('INVALID_COLOR_TOKEN')
    variables=';'.join('--atlas-'+key+':'+value for key,value in COLORS.items())
    variables+=';'+ ';'.join(f'--atlas-space-{value}:{value}px' for value in TOKENS['spacing'])
    variables+=';'+ ';'.join(f'--atlas-{name}-size:{values[0]}px;--atlas-{name}-line:{values[1]};--atlas-{name}-weight:{values[2]}' for name,values in TOKENS['type'].items())
    variables+=f";--atlas-max-width:{TOKENS['layout']['maxWidth']}px;--atlas-input-radius:{TOKENS['radius']['input']}px;--atlas-panel-radius:{TOKENS['radius']['panel']}px"
    scope=f'.st-key-ecojeju_shell{{{variables};}}'
    return '\n'.join(faces+[scope,(BASE/'design/atlas.css').read_text(encoding="utf-8")])


def art(name,kind='ornament'):
    if name not in ART or kind not in ('symbol','oreum','basalt','coast','ornament'):
        raise ValueError('INVALID_BRAND_ASSET')
    content=base64.b64encode((BASE/'static/brand'/name).read_bytes()).decode('ascii')
    # 인접 텍스트가 의미를 전달하며 도형은 데이터·지도 의미가 없는 장식이다.
    return f'<img class="eco-atlas-art eco-atlas-{kind}" src="data:image/svg+xml;base64,{content}" alt="" aria-hidden="true">'
