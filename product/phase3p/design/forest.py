"""Deep Forest 표시 어댑터. 계산·실행 증거·다운로드는 service가 소유한다."""
import base64
from functools import lru_cache
import json
from pathlib import Path
import re
from .atlas import BASE,FONTS
TOKENS=json.loads((BASE/'design/forest_tokens.json').read_text(encoding="utf-8"))
# 기존 import 계약의 TOKENS는 보존한다. 현재 UI의 시각 토큰은 별도 명세로 공급한다.
ACTIVE_TOKENS=json.loads((BASE/'design/citrus_tokens.json').read_text(encoding="utf-8"))
COLORS={'brand-secondary':ACTIVE_TOKENS['colors']['secondary']}
ART={'hero_reference_inspired.png':'../citrus/citrus_hallasan.svg','sidebar_reference_inspired.png':'../citrus/citrus_sidebar.svg','atlas_symbol.svg':'atlas-mark.svg','oreum_landscape.svg':'terrain-ribbon.svg',
     'basalt_data.svg':'basalt-seal.svg','coast_tangerine.svg':'coastal-rule.svg','citrus_hallasan.svg':'../citrus/citrus_hallasan.svg','citrus_mark.svg':'../citrus/citrus_mark.svg','citrus_sidebar.svg':'../citrus/citrus_sidebar.svg'}

@lru_cache(maxsize=1)
def stylesheet():
    faces=[]
    for family,name,weight in FONTS:
        raw=(BASE/'static/fonts'/name).read_bytes()
        if raw[:4]!=b'wOF2':raise ValueError('INVALID_LOCAL_FONT')
        faces.append(f"@font-face{{font-family:'{family}';src:url(data:font/woff2;base64,{base64.b64encode(raw).decode()}) format('woff2');font-weight:{weight};font-style:normal;font-display:swap;}}")
    colors=ACTIVE_TOKENS['colors']
    if any(not re.fullmatch(r'#[0-9A-Fa-f]{6}',v) for v in colors.values()):raise ValueError('INVALID_COLOR_TOKEN')
    variables=';'.join('--forest-'+k+':'+v for k,v in colors.items())
    variables+=';--forest-max:'+str(ACTIVE_TOKENS['layout']['maxContent'])+'px'
    return '\n'.join(faces+[f':root{{{variables}}}',(BASE/'design/forest.css').read_text(encoding="utf-8")])

def art(name,kind='ornament'):
    if name not in ART or kind not in ('symbol','oreum','basalt','coast','ornament','hero'):raise ValueError('INVALID_BRAND_ASSET')
    if Path(ART[name]).suffix!='.svg':raise ValueError('UNAPPROVED_RASTER_ASSET')
    encoded=base64.b64encode((BASE/'static/forest'/ART[name]).read_bytes()).decode()
    mime='image/svg+xml'
    return f'<img class="forest-art forest-{kind}" src="data:{mime};base64,{encoded}" alt="" aria-hidden="true">'

def ui_state(result=None,*,loading=False,error=False,live_gate=False):
    if loading:return 'LOADING'
    if error:return 'ERROR'
    if live_gate:return 'LIVE_GATE'
    if result is None:return 'INITIAL'
    if result['status']=='COMPLETED':
        if result['tables']['quality_summary']:
            return 'QUALITY' if (result['conditions'] or {}).get('region') else 'GLOBAL_QUALITY'
        return 'RESULT'
    if result['status'] in ('LIMITED','UNSUPPORTED'):return result['status']
    return 'ERROR'
