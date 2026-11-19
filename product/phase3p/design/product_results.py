"""제품 전용 Result-first 화면. 검증된 primary/참고 분석을 서로 구분한다."""
from pathlib import Path
import html,json
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
from phase3p import product_experience as experience
from .charts import labelled_bars,population_explorer
from .presentation import result_table_height,source_mismatch_info

LABELS={'COMPLETED':'분석 완료','LIMITED':'자료별 현황 · 직접 비교 제한','UNSUPPORTED':'요청 판단은 제공하지 않음','NEEDS_CLARIFICATION':'분석 대상 확인 필요'}
PUBLIC_COLUMNS=['도시','지역','구분','등록 행 수','수량 기록 합계','진단','값','단위','지역 확인 상태','운영시간 원문','주민등록인구(명)','기준연월','날짜 의미','원문 날짜','자료명','자료별 기준 시점','비교 범위']
def esc(value):return html.escape(str(value),quote=True)
def public_table(result):
    table=pd.DataFrame(result['tables']['rows']);columns=[c for c in PUBLIC_COLUMNS if c in table]
    out=table[columns].copy() if columns else pd.DataFrame()
    if '지역 확인 상태' in out:out['지역 확인 상태']=out['지역 확인 상태'].replace({'REVIEW_REQUIRED':'지역 확인 대기','EXACT_CURRENT_NAME_ONLY':'현재 지역명 확인'})
    if '단위' in out:out['단위']=out['단위'].replace({'source_record':'등록 행','recorded_count':'수량 기록'})
    return out

def cards(items):
    if not items:return
    st.markdown('<div class="answer-cards">'+''.join('<article class="answer-card"><p>'+esc(c['label'])+'</p><strong>'+esc(f"{c['value']:,}")+'</strong><span class="answer-unit">'+esc(c['unit'])+'</span><small>'+esc(c['detail'])+'</small></article>' for c in items)+'</div>',unsafe_allow_html=True)

def provider_panel(result,e,selected):
    actual=e['primary_provider'];chosen=experience.LABELS[selected]
    st.markdown('<div class="execution-strip"><span>선택 모드 <b>'+esc(chosen)+'</b></span><span>이번 결과 실행 <b>'+esc(actual['label'])+'</b></span></div>',unsafe_allow_html=True)
    if selected!=e['selected_at_execution']:st.info('이전 결과를 보고 있습니다. 현재 선택 모드로 다시 실행한 결과가 아닙니다.')

def usage_panel(e):
    actual=e['primary_provider']
    if actual['configured_provider']=='LIVE' and actual['provider_requests']:
        st.caption(f"이번 결과 · 실제 API {actual['actual_api_requests']}회 · 보고 토큰 {actual['total_tokens']:,} · 사용량 추정 USD {actual['usage_estimate_usd']} · 로컬 예약 USD {actual['reserved_cost_usd']}")
    elif actual['configured_provider']=='MOCK_LIVE' and actual['provider_requests']:
        st.caption(f"이번 결과 · 모의 요청 {actual['provider_requests']}회 · 모의 토큰 {actual['total_tokens']:,} · 실제 API 0회 · 실제 비용 USD 0")
    else:st.caption('이번 결과 · 실제 API 0회 · API 사용 토큰 0 · 실제 비용 USD 0')
    if e['related']:st.caption('아래 참고 등록 자료는 별도 OFFLINE 분석입니다. 원래 우열 질문의 답이나 GPT가 평가한 점수가 아닙니다.')

def source_cards(result):
    refs=result.get('sources',[])
    if not refs and result.get('data'):
        d=result['data'];refs=[{'source_label':'제주시 클린하우스','reference_time':'등록 일시 '+', '.join(d['registered_dates']),'origin':d['origin']}]
    st.markdown('<div class="answer-sources">'+''.join('<article><b>'+esc(r['source_label'])+'</b><p>'+esc(r['reference_time'])+'</p><small>제공처 공개 기록 · 날짜만으로 현재 운영 상태를 단정하지 않습니다.</small></article>' for r in refs)+'</div>',unsafe_allow_html=True)
    for n,r in enumerate(refs):
        if r.get('origin'):st.link_button(r['source_label']+' 원출처',r['origin'])

def body(result,e,service):
    display=e['related'] or result;table=public_table(display);mid=display.get('metric_id')
    st.subheader('분석 요약')
    st.write(e['explanation']['headline'])
    for sentence in e['insights']:st.markdown('<p class="answer-insight">'+esc(sentence)+'</p>',unsafe_allow_html=True)
    if not e['insights']:st.write(e['explanation']['available'])
    if mid=='SOURCE_PARALLEL':
        st.subheader('기준 시점과 자료 정의를 함께 읽기')
        metadata=display['comparison_metadata'];rows=[]
        for r in metadata['sources']:
            rows.append({'자료':r['city']+' 클린하우스','등록 기록(행)':r['registered_records'],'기준 날짜':r['reference_date'],'날짜의 의미':r['date_kind'],'원문 지역(개)':r['region_count']})
        st.dataframe(pd.DataFrame(rows),hide_index=True,width='stretch',height=result_table_height(len(rows)))
        st.write('두 자료 모두 제공처에 수록된 등록 기록입니다. 수록 기준·컬럼 구조가 달라 동일한 시설 모집단의 규모나 환경 관리 성과 차이로 해석할 수 없습니다.')
        cols=st.columns(2)
        for col,ref in zip(cols,metadata['sources']):
            with col,st.container(border=True):
                st.markdown('**'+ref['city']+' 자료에 있는 항목**')
                st.write(' · '.join(ref['columns']))
        st.caption('같은 이름의 열이 있더라도 의미·단위·관측 기준이 동일하다고 확인한 것은 아닙니다. 각 도시의 지역 분포는 아래 후속 질문으로 따로 분석할 수 있습니다.')
    elif not table.empty:
        if mid=='C_POPULATION':population_explorer(table)
        elif mid=='B_HOURS':
            st.subheader('운영시간 표기의 분포');labelled_bars(table,'운영시간 원문','등록 행 수');st.caption('원문 표기별 등록 기록입니다. 영업시간 길이나 현재 운영 여부를 계산한 것이 아닙니다.')
        elif display['tables']['quality_summary']:
            st.subheader('확인이 필요한 기록')
            for unit in table['단위'].unique():
                subset=table[table['단위']==unit];st.caption(str(unit)+' 단위 · 다른 통계와 합산하지 않습니다.');labelled_bars(subset,'진단','값',unit=unit,height=190)
        elif '구분' in table and '등록 행 수' in table:
            value='수량 기록 합계' if '수량 기록 합계' in table else '등록 행 수'
            st.subheader('등록 기록의 지역별 분포' if len(table)>1 else '계산 결과')
            plot=table.sort_values(value,ascending=False,kind='stable').head(8)
            if len(table)>8:st.caption(f'전체 {len(table)}개 항목 중 등록 기록 상위 8개 표시 · 전체 자료는 아래 표와 CSV에서 확인할 수 있습니다.')
            labelled_bars(plot,'구분',value,unit='행' if value=='등록 행 수' else '기록')
        st.subheader('결과표');st.dataframe(table,hide_index=True,width='stretch',height=result_table_height(len(table)))
    if display.get('sources') or display.get('data'):
        st.subheader('참고 분석의 자료 출처' if e['related'] else '자료 출처');source_cards(display)
    if service.multi_source_enabled():
        selected=st.session_state.get('multi_catalogue_source')
        actual=[r['source_id'] for r in display.get('sources',[])]
        if selected and actual and selected not in actual:
            names={s['source_id']:s['name'] for s in service.catalogue()}
            if selected in names and all(s in names for s in actual):st.info('현재 탐색 자료와 이번 질문에 사용된 자료가 다릅니다.\n\n탐색: '+names[selected]+'\n\n분석: '+' · '.join(names[s] for s in actual)+'\n\n질문에 지정한 시설과 지역에 맞춰 분석했습니다. 탐색 선택이 질문의 조건을 바꾸지 않습니다.')
    x=e['explanation']
    with st.expander('해석할 수 있는 범위와 추가로 필요한 자료',expanded=result['status'] in ('LIMITED','UNSUPPORTED')):
        if e['cards']:st.write(x['why'])
        st.write(x['available'])
        if x['needed']:
            st.markdown('**추가로 확보해야 하는 자료**')
            for item in x['needed']:st.write('• '+item)
        if display.get('metric_id','') and display['metric_id'].startswith('B_'):
            c=display['quality_counts'];st.write(f"지역 확인 {c['current_name_match']}행 / 확인 대기 {c['region_review']}행. 미확정 행은 특정 지역에 배정하지 않습니다.")
            st.caption('좌표 검토·날짜 의미 검토가 남아 있어 지도·거리·날짜별 변화를 제공하지 않습니다.')
        st.caption('등록 행은 고유 시설 수나 현재 운영 수를 보장하지 않습니다. 확인되지 않은 인구당 비율·시설 부족도·미래 예측은 제공하지 않습니다.')

def render(result,service,question_panel,execute_requested,result_editor,selected,question_action):
    e=st.session_state.get('product_experience')
    st.markdown('<span id="ecojeju-result-start"></span>',unsafe_allow_html=True)
    try:experience.validate(result,e or {})
    except Exception:
        st.warning('이 결과의 실행 근거를 다시 확인해야 합니다. 같은 질문을 다시 실행해 주세요. 확인되지 않은 수치나 다운로드는 제공하지 않습니다.')
        key,queue_question=question_action('experience_retry')
        st.button('이 질문 다시 실행',key=key,on_click=queue_question,args=(result['question'],));return
    display=e['related'] or result
    metadata=display.get('comparison_metadata')
    title=(' · '.join(r['city'] for r in metadata['sources'])+(' 관리 수준 검토' if e['related'] else ' 등록 기록')) if metadata else '질문한 자료의 분석 결과'
    st.markdown('<div class="answer-heading"><span class="answer-kicker">ECOJEJU · ANALYSIS STUDIO</span><h2>'+esc(title)+'</h2><span class="answer-state '+esc(result['status'].lower())+'">'+esc(LABELS.get(result['status'],'실행 상태 확인'))+'</span></div>',unsafe_allow_html=True)
    st.text('분석한 질문: '+result['question']);st.caption('실행 상태: '+result['status'])
    provider_panel(result,e,selected)
    if e['related']:st.markdown('**참고 등록 자료 · 환경 관리 평가가 아닙니다**')
    cards(e['cards'])
    usage_panel(e)
    if not e['cards']:st.write(e['explanation']['why'])
    result_editor(question_panel,execute_requested)
    output,evidence,download=st.tabs(['분석 결과','출처·실행 근거','내보내기'])
    with output:
        body(result,e,service)
        st.subheader('다음에는 이렇게 물어보세요')
        st.caption(e['explanation']['next'])
        for n,s in enumerate(e['suggestions']):
            with st.container(border=True):
                key,queue_question=question_action('followup_'+str(n))
                a,b=st.columns([4,1]);a.markdown('**'+s['label']+'**');a.caption(s['question']);b.button('분석하기',key=key,on_click=queue_question,args=(s['question'],),width='stretch')
    with evidence:
        st.subheader('이번 결과와 참고 분석의 실행 근거')
        st.json({'primary_id':experience.identity(result),'selected_at_execution':e['selected_at_execution'],'actual_execution':e['primary_provider'],'related_role':e['related_role']})
        if service.multi_source_enabled():
            try:notice=source_mismatch_info(st.session_state.get('multi_catalogue_source'),result,service.catalogue())
            except Exception:notice='탐색 자료의 표시 정보를 확인할 수 없습니다. 아래 실제 실행 출처를 확인해 주세요.'
            if notice:st.info(notice)
        if result.get('_multi_source'):trace=result['trace']
        else:trace=result['agent_trace']
        with st.expander('원래 질문의 의도·도구·출처 · 원문 Trace',expanded=True):st.json(trace)
        if e['related']:
            st.caption('아래 결과는 원래 질문을 바꾼 답변이 아닙니다. 별도 질문으로 실행한 참고 자료입니다.')
            with st.expander('별도 참고 분석 · OFFLINE Trace'):st.json(e['related']['trace'])
        st.caption('기술용 식별자·품질 플래그·원본 행 참조는 Trace와 구조화된 다운로드에 보존합니다.')
    with download:
        st.caption('현재 질문의 5종 파일입니다. 분석 CSV는 원래 질문에 답한 표입니다. 지원하지 않는 우열 질문의 CSV에는 숫자 행을 만들지 않으며, 별도 참고 자료는 Trace·요약에서 구분합니다.')
        try:files=experience.exports(result,e)
        except Exception:st.error('현재 결과의 실행 근거를 확인하지 못해 다운로드를 차단했습니다. 같은 질문을 다시 실행해 주세요.');return
        labels={'analysis.csv':'분석 결과 CSV','maintenance.csv':'데이터 정비 목록 CSV','plan.json':'분석 계획 JSON','trace.json':'실행 Trace JSON','summary.md':'결과 설명 Markdown'}
        for name,(mime,data) in files.items():st.download_button(labels[name],data,file_name=name,mime=mime,key='download_'+name,width='stretch',on_click='ignore')
    if st.session_state.pop('product_scroll_to_result',False):
        # 앱이 소유한 표준 anchor만 사용한다. Streamlit 비공개 DOM/포커스 API는 쓰지 않는다.
        components.html("<script>/*"+e['presentation_id']+"*/(()=>{let n=0;function go(){const e=parent.document.getElementById('ecojeju-result-start');if(e)e.scrollIntoView({behavior:'smooth',block:'start'});else if(++n<8)setTimeout(go,80)}setTimeout(go,300)})()</script>",height=0,tab_index=-1)
