"""검증된 결과표만 시각화한다. 표시 숫자·라벨을 직접 결과에서 만든다."""
import altair as alt
import pandas as pd
import streamlit as st
from .forest import COLORS

def bar_spec(table,category,value,*,unit='행',highlight=None,height=None):
    data=table.copy()
    if data.empty:return None
    data['표시값']=data[value].map(lambda x:f'{int(x):,} {unit}')
    y=alt.Y(category+':N',sort=None,title=None,axis=alt.Axis(labelOverlap=False,labelLimit=180,labelPadding=8))
    x=alt.X(value+':Q',title=unit,scale=alt.Scale(domain=[0,max(float(data[value].max())*1.24,1)]),axis=alt.Axis(format=',d',tickCount=4,grid=True))
    base=alt.Chart(data).encode(y=y,x=x,tooltip=[alt.Tooltip(category+':N',title='구분'),alt.Tooltip(value+':Q',title=unit,format=',d')])
    color=alt.condition(alt.datum[category]==highlight,alt.value('#C86D12'),alt.value(COLORS['brand-secondary'])) if highlight else alt.value(COLORS['brand-secondary'])
    bars=base.mark_bar(cornerRadiusEnd=3,size=18).encode(color=color)
    labels=base.mark_text(align='left',baseline='middle',dx=6,color='#263B33',fontSize=12).encode(text='표시값:N')
    return (bars+labels).properties(height=height or max(160,len(data)*28)).configure_view(stroke=None).configure_axis(labelFont='SUIT',titleFont='SUIT',labelColor='#263B33',titleColor='#53665B')

def labelled_bars(table,category,value,**options):
    chart=bar_spec(table,category,value,**options)
    if chart is not None:st.altair_chart(chart,width='stretch')

def population_explorer(table):
    st.subheader('읍면동별 주민등록인구')
    cols=st.columns([1,1.4])
    city=cols[0].selectbox('인구 차트 도시',['전체',*list(dict.fromkeys(table['도시']))],key='population_city')
    search=cols[1].text_input('인구 차트 읍면동 검색',key='population_search',placeholder='예: 한림읍')
    selected=table if city=='전체' else table[table['도시']==city]
    if search.strip():selected=selected[selected['지역'].str.contains(search.strip(),regex=False)]
    st.caption(f'전체 {len(table)}개 행정구역 중 {len(selected)}개 표시 · 도시/검색은 차트 탐색용이며 분석 조건과 전체 CSV를 바꾸지 않습니다.')
    if selected.empty:st.info('검색한 지역이 없습니다. 검색어 또는 도시를 바꿔 주세요.')
    else:
        plot=selected.assign(표시지역=selected['도시']+' '+selected['지역'])
        with st.container(height=540,border=True):labelled_bars(plot,'표시지역','주민등록인구(명)',unit='명',height=max(160,len(plot)*28))
    st.caption('모든 행정구역은 스크롤 차트·검색·아래 전체 표·CSV에서 확인할 수 있습니다. 외국인을 제외한 당월 인구이며 시설당·인구당 비율은 계산하지 않습니다.')
