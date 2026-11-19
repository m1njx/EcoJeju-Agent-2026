"""JEJU DATA ATLAS native Streamlit 표시층. 엔진·결과·export를 변경하지 않는다."""
import os
from functools import partial
import pandas as pd
import streamlit as st
from phase3p import service_router as service
from .forest import BASE,COLORS,art,stylesheet,ui_state
from .editor import result_editor
from .charts import labelled_bars
from .presentation import result_table_height,show_source_context
from phase3p.provider_runtime import mode_label,selected_mode,friendly_error


def choose_example(index):
    queue_question(service.EXAMPLES[index])


def submissions():
    return getattr(service, 'submissions', None)


def question_action(key):
    coordinator = submissions()
    if coordinator is None:
        return key, queue_question
    epoch = coordinator.generation()
    return f'{key}_{epoch}', partial(queue_question, generation=epoch)


def accept_form(epoch, input_key):
    submissions().accept(epoch, st.session_state.get(input_key, ''))


def source_panel(dataset,core):
    with st.container(key='atlas_source'):
        st.subheader('이 자료의 범위')
        st.caption('자료')
        st.write('제주시 클린하우스')
        st.caption('제공판')
        st.write(dataset.metadata.version)
        st.caption('집계 단위')
        st.write('등록 행 / 수량 기록')
        st.caption('공식 승인 범위')
        st.write('GO · 고정 원본 CSV 1종')
        st.markdown(art('basalt_data.svg','basalt'),unsafe_allow_html=True)
        st.caption('등록일은 현장 실사일·현재 운영 기준일과 다릅니다.')
        st.link_button('공공데이터포털 원출처',dataset.metadata.origin)
        with st.expander('자료와 실행 안내'):
            st.write('신규 자료는 데이터셋 탐색에서 검증된 후보 지표만 분석합니다. 동일 기준의 도시 비교는 제한됩니다.' if service.multi_source_enabled() else '서귀포시는 비교 후보 메타데이터만 있으며 실제 분석 입력이 없습니다.')
            st.write(mode_label())
            st.write('기존 Live-08과 현재 실행은 구분합니다. Live는 별도 평가 승인·한도·키가 필요하며 Mock은 실제 LLM이 아닙니다.')
            st.write('지도 CRS 미확정으로 핀을 생성하지 않습니다.')


def cancel_edit():
    """미제출 초안을 마지막 결과 질문으로 되돌린다. 분석 도구는 실행하지 않는다."""
    completed=st.session_state.get('analysis')
    if completed is not None:st.session_state['question']=completed['question']
    st.session_state['editor_cancel_requested']=True
    st.session_state['editor_close_requested']=True
    # dialog가 사라지면 Streamlit이 widget state를 정리할 수 있다. 다음 열기에서도
    # 취소 전 브라우저의 임시 입력을 복원하지 않도록 별도 의도를 유지한다.
    st.session_state['editor_restore_on_open']=True


def question_panel(compact, input_key='question', *, include_cancel=True):
    with st.container(key='atlas_question'):
        st.markdown('<h3 class="question-title"><span aria-hidden="true">◉</span> 제주 데이터에 질문하세요</h3>',unsafe_allow_html=True)
        if compact:
            st.caption('입력 변경은 분석 실행 전까지 결과에 반영되지 않습니다. 뒤의 표와 다운로드는 마지막 완료 결과입니다.')
            st.text('마지막 결과 질문: '+st.session_state['analysis']['question'])
            st.caption('새 분석이 완료되면 편집 창이 닫힙니다. '+('취소하거나 다시 열면 마지막 분석 질문에서 시작합니다.' if input_key!='question' else '미제출 초안은 유지됩니다.')+' Esc로도 닫을 수 있습니다.')
        coordinator = submissions()
        epoch = coordinator.generation() if coordinator is not None else None
        form_key = f'question_form_{epoch}' if coordinator is not None else 'question_form'
        with st.form(form_key,border=False):
            st.text_area('자연어 질문',key=input_key,max_chars=1000 if service.multi_source_enabled() else 1500,height=80 if compact else 112,
                         placeholder='예: 한림읍 클린하우스 등록 건수를 알려줘.')
            st.caption('등록 현황 · 수량 기록 · 자료 품질')
            callback = {} if coordinator is None else {
                'key': f'analysis_submit_{epoch}', 'on_click': accept_form,
                'args': (epoch, input_key), 'disabled': coordinator.current() is not None,
            }
            submitted=st.form_submit_button('분석 실행',icon=':material/auto_awesome:',type='primary',width='stretch',**callback)
            if compact and include_cancel:
                st.form_submit_button('편집 취소',key='cancel_edit',on_click=cancel_edit,width='stretch')
    with st.container(key='atlas_examples'):
        st.caption('선택하면 바로 분석합니다.')
        labels=('지역별 클린하우스 등록 현황 보기','한림읍 자료에서 확인할 기록 찾기','두 도시 비교가 가능한지 확인하기')
        columns=st.columns(3)
        for i,label in enumerate(labels):
            key, queue = question_action(f'example_{i}')
            columns[i].button(label,icon=(':material/location_on:',':material/description:',':material/balance:')[i],
                              key=key,type='secondary',on_click=queue,args=(service.EXAMPLES[i],),width='stretch')
    if coordinator is not None:
        return False
    return st.session_state.pop('run_requested',False) or submitted


def execute_requested(requested):
    if not requested:return
    st.session_state.pop('analysis',None)
    st.session_state.pop('input_error',None)
    if not st.session_state.get('question','').strip():
        st.session_state['input_error']='질문을 입력하거나 위 예시를 선택해 주세요.'
        st.warning(st.session_state['input_error'])
        return
    st.session_state['ui_state']='LOADING'
    with st.container(key='atlas_loading'), st.status('원본을 계산하고 연결을 확인하고 있습니다…',expanded=False) as progress:
        try:
            result=service.run_analysis(st.session_state['question'])
            selected=st.session_state.pop('queued_source_binding',None)
            if selected and selected['question']==result['question']:
                ids=[r['source_id'] for r in result.get('sources',[])] if result.get('_multi_source') else [result['data']['source_id']]
                if selected['source_id'] not in ids:raise ValueError('SOURCE_SELECTION_BINDING_MISMATCH')
            st.session_state['analysis']=result
            st.session_state['editor_revision']=st.session_state.get('editor_revision',0)+1
            for key in ('population_city','population_search'):st.session_state.pop(key,None)
        except Exception as exc:
            progress.update(label='분석을 중단했습니다.',state='error')
            st.session_state['input_error']='검증 중 문제가 발생해 분석을 중단했습니다. 질문을 다시 확인해 주세요. 상세 예외나 비밀정보는 표시하지 않습니다.'
            if isinstance(exc,service.legacy.UIError):st.session_state['input_error']=friendly_error(exc.code)
            st.error(st.session_state['input_error'])


def result_panel(result):
    if result.get('_multi_source'):
        from .multi_view import result_panel as multi_result_panel
        return multi_result_panel(result,question_panel,execute_requested)
    st.subheader(result['status_label'])
    st.caption('실행 상태: '+result['status'])
    st.text('분석한 질문: '+result['question'])
    if result['status']=='COMPLETED':
        st.success('실제 도구 결과와 원본 행 연결을 검증했습니다.')
    elif result['status']=='LIMITED':
        area=(result['conditions'] or {}).get('region') or '제주시'
        unavailable=[d['area'] for d in result['agent_trace']['selected_data'] if not d['available']]
        reason=('실제 입력이 없는 자료: '+', '.join(unavailable)+'. ') if unavailable else ''
        st.warning(reason+'요청한 비교·판단은 제한됩니다. 아래는 '+area+' 대안 분석입니다.')
        reasons=[e['reason'] for e in result['agent_trace']['events'] if e.get('type')=='replan']
        if reasons:st.info(reasons[-1])
    elif result['status'] in {'UNSUPPORTED','NEEDS_CLARIFICATION','BLOCKED','DATA_UNAVAILABLE'}:
        st.warning(result['limitations'][0])
        if result['status']=='UNSUPPORTED':
            st.markdown(art('coast_tangerine.svg','coast'),unsafe_allow_html=True)
            st.button('지역별 등록 현황 분석',key='recover_count',type='secondary',on_click=choose_example,args=(0,))
    else:st.error('안전한 실행 한도 또는 검증 오류로 중단했습니다. 상태: '+result['status'])
    if result['normalization']:
        st.info(result['normalization'])
        st.text('실제 Agent 전달 질문: '+result['forwarded_question'])
    show_source_context(result,service,st)
    result_editor(question_panel,execute_requested)
    output,evidence,download=st.tabs(['분석 결과','출처·실행 근거','내보내기'])
    with output:
        canvas,source=st.columns([2.2,1],gap='large')
        with source:
            _,dataset,_,core=service.load_context()
            source_panel(dataset,core)
        with canvas:
            if result['denominator_records'] is not None:
                a,b,c=st.columns(3)
                a.metric('분모 · 등록 행',f"{result['denominator_records']:,}",border=False)
                b.metric('적용 지역',(result['conditions'] or {}).get('region') or '제주시 전체',border=False)
                c.metric('계산 검증','검증 완료',border=False)
                st.caption('등록 행은 고유 시설 수가 아닙니다. 수량 합계는 현재 운영 장비 수가 아닌 원본의 기록 합입니다.')
            table=pd.DataFrame(result['tables']['rows'])
            if not table.empty:
                if '등록 행 수' in table and '구분' in table:
                    value='수량 기록 합계' if '수량 기록 합계' in table else '등록 행 수'
                    area=(result['conditions'] or {}).get('region') or '제주시'
                    prefix=area+' 대안 분석 · ' if result['status']=='LIMITED' else ''
                    title=('지역별 '+value) if (result['conditions'] or {}).get('group_by') else value
                    st.subheader(prefix+title)
                    grouped=bool((result['conditions'] or {}).get('group_by'))
                    plot=table.sort_values(value,ascending=False,kind='stable').head(8) if grouped else table
                    if grouped:
                        st.caption(f'{value} 기준 상위 {len(plot)}개 표시 · 전체 {len(table)}개 지역과 원본 참조는 아래 표에 있습니다. 분모는 선택 범위 전체입니다.')
                    labelled_bars(plot,'구분',value,unit='행' if value=='등록 행 수' else '기록',highlight=area if grouped else None)
                elif result['tables']['quality_summary']:
                    st.subheader('자료 품질 진단')
                    for unit in ('등록 행','그룹'):
                        chart=table[table['단위']==unit]
                        st.caption(unit+' 단위 · 서로 다른 통계이며 합산하지 않습니다.')
                        labelled_bars(chart,'진단','값',unit=unit,height=210)
                st.caption('전체 결과표 · 원본 행 참조 포함 · 표 안에서 스크롤할 수 있습니다.')
                st.dataframe(table,hide_index=True,width='stretch',height=result_table_height(len(table)))
            else:
                st.info('반환할 분석 표가 없습니다. 등록 현황이나 자료 품질 질문을 선택해 주세요.')
            if result['tables']['maintenance']:
                st.subheader('확인이 필요한 기록')
                st.caption('같은 원본 행에 여러 사유가 있을 수 있습니다. 후보를 자동 삭제·수정하지 않습니다.')
                st.dataframe(pd.DataFrame(result['tables']['maintenance']),hide_index=True,width='stretch',height=300)
            if result['tables']['coordinates']:
                with st.expander('좌표 수치 검사 결과',expanded=True):
                    st.caption('range_candidate는 수치 범위 후보입니다. CRS·현장 위치 확인이나 지도 사용 승인이 아닙니다.')
                    st.dataframe(pd.DataFrame(result['tables']['coordinates']),hide_index=True,width='stretch')
            st.info(service.MAP_REASON)
            with st.expander('분석 한계와 주의사항',expanded=result['status']=='LIMITED'):
                for limitation in result['limitations']:st.write('• '+limitation)
                st.caption('없는 컬럼, 시설 부족·사각지대 확정, 예측·실시간 안내·경로 최적화는 제공하지 않습니다.')
    with evidence:
        st.write('데이터 ID',result['data']['source_id'])
        st.link_button('원출처 · 공공데이터포털',result['data']['origin'])
        st.link_button('제주데이터허브 LINK 등록',result['data']['hub_url'])
        st.caption('이용조건: '+result['data']['license'])
        st.code(result['data']['sha256'],language=None)
        st.write('원문 등록일시',', '.join(result['data']['registered_dates']))
        st.write('실제 분석 조건',result['conditions'])
        with st.expander('계산 검증 Receipt'):st.json(result['verified_result_receipts'])
        st.write('실제 도구 호출·반환 상태')
        st.dataframe(pd.DataFrame(result['agent_trace']['events']),hide_index=True,width='stretch')
        for event in result['agent_trace']['events']:
            if event.get('type')=='replan':st.info('계획 변경: '+event['reason'])
        with st.expander('분석 계획 · 도구 선택 이유'):st.json(result['agent_trace']['plan'])
        with st.expander('원본 행 참조'):
            st.dataframe(pd.DataFrame(result['tables']['source_rows']),hide_index=True,width='stretch')
        with st.expander('전체 실행 Trace · 현재 승인 정보'):
            st.caption(result['trace_note']);st.json(result)
    with download:
        st.caption('현재 실행의 파일입니다. CSV는 UTF-8 BOM이며 원본 행 참조를 보존합니다.')
        labels={'analysis.csv':'분석 결과 CSV','maintenance.csv':'데이터 정비 목록 CSV',
                'plan.json':'분석 계획 JSON','trace.json':'실행 Trace JSON','summary.md':'결과 설명 Markdown'}
        blocked=result['status'] not in ('COMPLETED','LIMITED')
        if blocked:st.caption('분석 표가 없어 CSV는 헤더만 포함합니다. 실제 거절 사유와 실행 기록은 JSON·설명 파일에서 확인할 수 있습니다.')
        for filename,(mime,content) in service.exports(result).items():
            st.download_button(labels[filename],content,file_name=filename,mime=mime,
                               key='download_'+filename,width='stretch',on_click='ignore')



def queue_question(question, *, generation=None, source_id=None):
    coordinator = submissions()
    if coordinator is not None:
        return coordinator.accept(generation, question, source_id)
    st.session_state['question']=question
    st.session_state['queued_analysis_question']=question
    st.session_state['run_requested']=True
    st.session_state.pop('show_live_gate',None)


def new_question():
    for key in ('analysis','input_error','show_live_gate','question','run_requested','queued_analysis_question','queued_source_binding','editor_cancel_requested','editor_close_requested','editor_restore_on_open'):
        st.session_state.pop(key,None)


def navigation(dataset):
    with st.sidebar,st.container(key='forest_navigation'):
        st.markdown('<div class="forest-brand">'+art('citrus_mark.svg','symbol')+'<strong>EcoJeju</strong></div><p class="forest-brand-caption">제주 데이터 아틀라스</p>',unsafe_allow_html=True)
        st.button('새 질문 시작',icon=':material/add_circle:',key='new_question',on_click=new_question,type='primary' if not st.session_state.get('analysis') else 'secondary',width='stretch')
        for i,title in enumerate(('등록 현황 탐색','한림읍 품질 점검','도시 비교 범위')):
            st.button(title,icon=(':material/bar_chart:',':material/verified_user:',':material/balance:')[i],key='nav_'+str(i),on_click=choose_example,args=(i,),type='primary' if st.session_state.get('analysis',{}).get('question')==service.EXAMPLES[i] else 'secondary',width='stretch')
        st.button('제주시 전체 품질 진단',icon=':material/fact_check:',key='global_quality',on_click=queue_question,args=('제주시 클린하우스 자료 품질 분석',),width='stretch')
        st.markdown(art('sidebar_reference_inspired.png','oreum'),unsafe_allow_html=True)
        st.caption(mode_label())
        st.caption('제주시 '+dataset.metadata.version+' · 고정 원본 CSV 1종 GO')
        configuration=service.multi_source_configuration()
        st.caption('질문 분석 범위: 다중 데이터 ON' if configuration['enabled'] else '질문 분석 범위: 제주시 단일 데이터 OFF')
        with st.expander('로컬 실행 설정'):
            st.text('앱: phase3p/app.py · PID: '+str(os.getpid()))
            st.text('데이터 모드: '+('ON' if configuration['enabled'] else 'OFF'))
            st.text('적용 변수: '+(configuration['flag_name'] or '기본값 · 환경변수 미설정'))
            st.text('설정 상태: '+configuration['setting'])
            st.caption('true만 활성화합니다. 표준 ECOJEJU_MULTI_SOURCE_ENABLED가 별칭 ECOJEJU_ENABLE_MULTI_SOURCE보다 우선합니다.')
            if configuration['setting']=='unsupported':
                st.warning('1/on 등의 값은 활성화하지 않습니다. true를 같은 실행 명령 앞에 지정해 주세요.')
        if service.multi_source_enabled():
            from .multi_view import explore
            explore(queue_question)
        st.button('Live 연결 안내',icon=':material/sensors:',key='live_gate',on_click=lambda:st.session_state.update(show_live_gate=True),width='stretch')
        st.link_button('데이터 원출처',dataset.metadata.origin,icon=':material/database:',width='stretch')


def sync_session_mode(provider_mode,enabled):
    if st.session_state.get('active_provider_mode',provider_mode)!=provider_mode:new_question()
    st.session_state['active_provider_mode']=provider_mode
    if st.session_state.get('active_multi_mode') is not None and st.session_state['active_multi_mode']!=enabled:new_question()
    st.session_state['active_multi_mode']=enabled


def main():
    st.set_page_config(page_title='제주 데이터 아틀라스 · EcoJeju-Agent',
                       page_icon=str(BASE/'static/citrus/citrus_mark.svg'),layout='wide')
    st.markdown('<style>'+stylesheet()+'</style>',unsafe_allow_html=True)
    try:registry,dataset,current,core=service.load_context()
    except Exception:
        st.error('승인된 데이터의 무결성을 확인할 수 없어 분석을 중단했습니다. 원본·승인 manifest를 확인해 주세요.')
        st.stop()
    enabled=service.multi_source_enabled()
    try:provider_mode=selected_mode()
    except service.legacy.UIError:
        st.error('Agent Provider 설정이 올바르지 않습니다. OFFLINE / MOCK_LIVE / LIVE를 사용해 주세요.');st.stop()
    sync_session_mode(provider_mode,enabled)
    navigation(dataset)
    coordinator = submissions()
    if coordinator is None and st.session_state.pop('run_requested',False):
        queued=st.session_state.pop('queued_analysis_question',None)
        if queued is not None:st.session_state['question']=queued
        st.session_state.pop('show_live_gate',None)
        execute_requested(True)
        if getattr(service,'result_first_enabled',False):st.rerun()
    with st.container(key='ecojeju_shell'):
        with st.container(key='atlas_header'):
            st.title('제주 데이터 아틀라스 · EcoJeju-Agent')
            st.caption('Jeju Citrus & Forest · '+mode_label())
            if enabled:st.caption(getattr(service,'scope_caption','다중 데이터 검증 모드 ON · 신규 3종은 후보 지표에 한정 · 운영·배포 승인 및 신규 Live 검증 대기'))
        result=st.session_state.get('analysis')
        error=st.session_state.get('input_error')
        gate=st.session_state.get('show_live_gate',False)
        st.session_state['ui_state']=ui_state(result,error=bool(error),live_gate=gate)
        if coordinator is not None and coordinator.current() is not None:
            service.render_progress()
        elif gate:
            st.header('Live 연결은 별도 승인이 필요합니다.')
            st.info('기존 Live-08은 과거 검증입니다. 현재 Live는 별도 평가 승인·전용 원장·호출/비용 가드를 요구합니다. 개발 키 파일과 운영 승인 원장은 사용하지 않습니다. Mock Live는 외부 호출이 없습니다.')
            st.button('오프라인 분석으로 돌아가기',key='return_offline',on_click=lambda:st.session_state.pop('show_live_gate',None))
        elif result:result_panel(result)
        else:
            if error:st.warning(error)
            with st.container(key='atlas_intro'):
                st.markdown('<div class="citrus-hero-copy"><h2>제주의 데이터를, <span class="citrus-emphasis">더 정확하고 쉽게</span> 읽는 방법.</h2><p>공개 기록을 계산하고, 출처와 분석할 수 있는 범위를 함께 확인합니다.</p></div>'+art('hero_reference_inspired.png','hero'),unsafe_allow_html=True)
            requested=question_panel(False)
            if requested:
                execute_requested(True)
                st.rerun()
            chart,source=st.columns([2.2,1],gap='large')
            with source:source_panel(dataset,core)
            with chart,st.container(key='atlas_catalogue'):
                st.subheader('제주시 기록 한눈에')
                if error:
                    st.info('입력을 확인한 후 다시 분석해 주세요. 이전 결과는 표시하지 않습니다.')
                else:
                    try:
                        # 초기 화면 미리보기는 항상 로컬. Live를 선택해도 자동 과금하지 않는다.
                        overview=service.legacy.run_analysis(service.EXAMPLES[0])
                        table=pd.DataFrame(overview['tables']['rows'])
                        st.caption(f"{overview['denominator_records']:,} 등록 행 / {len(table)}개 지역 · 카탈로그 미리보기 계산")
                        if not table.empty:
                            plot=table.sort_values('등록 행 수',ascending=False,kind='stable').head(8)
                            labelled_bars(plot,'구분','등록 행 수',highlight='한림읍')
                        st.caption(getattr(service,'preview_caption','상위 지역 미리보기입니다. 입력한 질문의 분석 결과가 아닙니다. 등록 행은 고유 시설 수가 아닙니다.'))
                    except Exception:
                        st.warning('카탈로그 미리보기를 계산하지 못했습니다. 질문을 다시 실행하거나 원본·승인 정보를 확인해 주세요.')
        with st.container(key='atlas_footer'):
            st.caption('공개자료의 기록과 한계를 함께 읽는 공간')
            with st.expander('검증·실행 상태'):
                st.write('공식 데이터 GO: 제주시20251224 고정 CSV 1종. 이번 MAIN 디자인 독립 검증 PENDING_REVIEW.')
                st.write('기존 분석·Live-08 독립 감사 기록은 보존합니다. Playbook 자산 상태 PARTIAL. Antigravity 교차 검증 PENDING_REVIEW.')
                st.write(mode_label()+' · 실제 신규 Live 검증은 PENDING입니다. 좌표계 미확정으로 지도 핀을 생성하지 않습니다.')
