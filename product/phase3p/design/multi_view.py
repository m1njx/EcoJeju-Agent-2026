"""Deep Forest 다중 출처 결과 표시. 수치는 service 검증 결과만 사용한다."""
import pandas as pd
import streamlit as st
from phase3p import service_router as service
from .forest import COLORS,art
from .editor import result_editor
from .charts import labelled_bars,population_explorer
from .presentation import assessment_display,result_table_height,show_source_context

SOURCE_QUESTIONS={
 '15110514':'제주시 클린하우스 지역별 등록 현황',
 '15056472':'서귀포시 지역별 클린하우스 등록 현황',
 '15109194':'지역별 재활용도움센터 현황',
 '3033254':'제주 읍면동별 주민등록인구',
}

def queue_selected_source(queue_question, bind_source=False):
    selected=st.session_state.get('multi_catalogue_source')
    allowed={s['source_id'] for s in service.catalogue()}
    if selected not in allowed:
        st.session_state['input_error']='선택한 자료를 검증하지 못했습니다.'
        st.session_state.pop('analysis',None)
        return
    question=SOURCE_QUESTIONS[selected.split(':')[1]]
    if bind_source:
        queue_question(question, source_id=selected)
    else:
        queue_question(question)
        st.session_state['queued_source_binding']={'source_id':selected,'question':question}


def explore(queue_question, *, action_key="multi_source_run", bind_source=False):
    st.subheader('데이터셋 탐색')
    try:sources=service.catalogue()
    except Exception:
        st.error('신규 자료의 무결성을 확인하지 못했습니다. 다중 자료 분석을 중단하고 원본 명세를 확인해 주세요.');return
    labels={s['source_id']:s['name'] for s in sources}
    selected=st.selectbox('분석 자료',list(labels),format_func=lambda x:labels[x],key='multi_catalogue_source')
    st.caption('자료 선택은 탐색용입니다. 질문에는 지역·시설을 명시하거나 아래 버튼을 사용해 주세요.')
    source=next(s for s in sources if s['source_id']==selected)
    st.caption(source['data_status']+' · '+source['version'])
    dataset_id=selected.split(':')[1]
    st.button('선택 자료 현황 분석',key=action_key,on_click=queue_selected_source,args=(queue_question,bind_source),width='stretch')
    with st.expander('선택 자료의 출처·허용 지표'):
        st.write('Source ID',selected);st.write('허용 Metric ID',source['metrics'])
        st.json({'원본':source['raw_files'],'정제본':source['processed_file']})
        if source['origin']:st.link_button('선택 자료 원출처',source['origin'])
    st.caption('신규 자료는 검증된 지표만 연결합니다. 운영·최종 배포 승인과 신규 Live 검증은 대기 중입니다.')


def result_panel(result,question_panel,execute_requested):
    st.subheader(result['status_label'])
    st.caption('실행 상태: '+result['status'])
    st.text('분석한 질문: '+result['question'])
    if result['status']=='COMPLETED':st.success('요청 지표·출처·조건과 실제 도구 결과를 검증했습니다.')
    elif result['status']=='LIMITED':st.warning('시점·정의가 다른 자료입니다. 아래는 출처별 독립 현황이며 동등 비교·우열·합산을 제공하지 않습니다.')
    elif result['status']=='UNSUPPORTED':
        st.warning(result['answer']['reason'])
        if 'MULTIPLE_OR_AMBIGUOUS_FACILITY_TYPES' in result['query_intent']['unsupported_requirements']:
            st.info('분석할 자료를 지정해 주세요. 데이터셋 탐색에서 자료를 고르거나 질문에 지역과 시설 종류를 적을 수 있습니다.')
        assessment=result['answer'].get('requirement_assessment',[])
        if assessment:
            st.caption('필드가 존재해도 요청한 조합·조건 전체가 지원되는 것은 아닙니다.')
            st.dataframe(assessment_display(assessment),hide_index=True,width='stretch')
    else:st.error('실행 증거를 검증하지 못해 분석을 중단했습니다.')
    if result['query_intent'].get('source_inference'):st.info('시설 유형을 생략해 요청 지역에서 유일하게 지원되는 클린하우스 품질 분석으로 연결했습니다. 적용 지역과 출처를 확인해 주세요.' if result['query_intent']['requested_metric']==['quality'] else '시설 유형을 생략해 기존 클린하우스 등록 현황으로 해석했습니다. 적용 지역과 출처를 확인해 주세요.')
    show_source_context(result,service,st)
    result_editor(question_panel,execute_requested)
    output,evidence,download=st.tabs(['분석 결과','출처·실행 근거','내보내기'])
    with output:
        canvas,source=st.columns([2.2,1],gap='large')
        with source:
            with st.container(key='atlas_source'):
                st.subheader('이 자료의 범위')
                if not result['sources']:st.write('요청 조건을 충족하는 분석을 실행하지 않았습니다.')
                for ref in result['sources']:
                    st.write(ref['source_label']);st.caption(ref['reference_time']);st.caption('버전 '+ref['source_version'])
                    st.caption('단위: '+ref['unit'])
                    st.caption('기존 CSV GO' if ref['source_id'].startswith('portal:15110514:') else '검증 후보 · 운영·배포 검토 중')
                    if ref['origin']:st.link_button('자료 원출처',ref['origin'])
                st.caption('등록일·자료기준일·API 취득일은 같은 의미가 아닙니다. 현장 운영·실사일로 단정하지 않습니다.')
        with canvas:
            if result['facts']:
                cols=st.columns(min(3,len(result['facts'])))
                for i,fact in enumerate(result['facts'][:3]):cols[i].metric(fact['label'],f"{fact['value']:,}",help=fact['unit'])
            if result['denominator_records'] is not None:st.caption('분모 · 원문 행: '+str(result['denominator_records'])+' · 적용 범위: '+str((result['conditions'] or {}).get('region') or '제주시 전체'))
            table=pd.DataFrame(result['tables']['rows']);mid=result['metric_id']
            if not table.empty:
                if mid=='SOURCE_PARALLEL':
                    st.caption('출처별 표만 제공합니다. 같은 기준의 시설 수 비교가 아닙니다.')
                    metadata=result['comparison_metadata']
                    with st.expander('기준 시점·정의·컬럼 차이',expanded=bool(result['query_intent'].get('requested_metadata'))):
                        st.write(metadata['definition_notice'])
                        for ref in metadata['sources']:
                            st.markdown('**'+ref['city']+' · '+ref['source_label']+'**')
                            st.write(ref['reference_date']+' · '+ref['date_kind']+' · 원문 지역 '+str(ref['region_count'])+'개')
                            st.caption('원문 컬럼: '+', '.join(ref['columns']))
                        st.write('확인 가능한 범위: '+metadata['permitted'])
                        st.warning(metadata['restricted'])
                elif mid=='C_POPULATION':
                    population_explorer(table)
                elif mid=='B_HOURS':
                    st.subheader('운영시간 원문 빈도')
                    labelled_bars(table,'운영시간 원문','등록 행 수')
                    st.caption('원문 표기별 등록행 빈도이며 시간 길이 합계·평균·현재 영업 안내가 아닙니다.')
                elif '등록 행 수' in table and '구분' in table:
                    st.subheader('등록 현황')
                    with st.container(height=540 if len(table)>18 else 'content',border=False):labelled_bars(table,'구분','등록 행 수')
                elif result['tables']['quality_summary']:
                    st.subheader('자료 품질 진단')
                    for unit in table['단위'].unique():
                        chart=table[table['단위']==unit];st.caption(unit+' 단위 · 통계 간 합산 금지')
                        labelled_bars(chart,'진단','값',unit=unit,height=210)
                st.dataframe(table,hide_index=True,width='stretch',height=result_table_height(len(table)))
            else:st.info('반환할 계산 표가 없습니다. 지원 지표를 확인하고 질문을 나누어 주세요.')
            if mid and mid.startswith('B_'):
                counts=result['quality_counts']
                st.warning(f"현재명칭 일치 {counts['current_name_match']} / 매핑 확인 대기 {counts['region_review']} · 좌표 검토 {counts['coordinate_review']} / 날짜 관계 검토 {counts['date_review']}. 미확정 행을 특정 지역에 배정하지 않습니다.")
                # 실행 값·행 플래그는 아래 실제 결과/근거에 그대로 제공한다.
                st.caption('좌표 검토 대상이 있어도 전체 CRS 미확정입니다. 설치일·등록일 관계가 미확정이므로 시계열을 제공하지 않습니다.')
            if result['tables']['maintenance']:
                st.subheader('확인이 필요한 기록')
                st.caption('원본 행·품질 플래그를 보존하며 자동 삭제·보정하지 않습니다.')
                st.dataframe(pd.DataFrame(result['tables']['maintenance']),hide_index=True,width='stretch',height=300)
            st.info(service.MAP_REASON)
            with st.expander('분석 한계와 주의사항',expanded=result['status'] in ('LIMITED','UNSUPPORTED')):
                for item in result['limitations']:st.write('• '+item)
                if result['quality_flags']:st.json(result['quality_flags'])
    with evidence:
        st.write('현재 Query ID',result['query_id'])
        st.write('선택 Metric ID',result['metric_id'] or '로컬 안전 거절 또는 기존 단일 도구')
        st.write('실제 분석 조건',result['conditions'])
        for ref in result['sources']:
            st.write('Source ID',ref['source_id']);st.write('원본 SHA-256',ref['raw_sha256'])
            st.write('정제 SHA-256',ref['processed_sha256']);st.write('버전·날짜 의미',ref['source_version'],ref['reference_time'])
            st.write('이용조건',ref['license'])
            with st.expander('출처 전체 메타데이터 · '+ref['source_label']):st.json(ref)
        with st.expander('원문 의도·실행 계획·완료 답변',expanded=True):
            st.json({'query_intent':result['query_intent'],'plan':result['trace']['plan'],'answer':result['answer']})
        st.write('실제 도구 호출·반환 상태')
        st.dataframe(pd.DataFrame(result['trace']['calls']),hide_index=True,width='stretch')
        if result['tables']['source_rows']:
            with st.expander('원본 행 참조'):st.dataframe(pd.DataFrame(result['tables']['source_rows']),hide_index=True,width='stretch')
        with st.expander('전체 실행 Trace'):st.json(result['trace'])
    with download:
        st.caption('분석 CSV는 화면의 표와 같은 행·수치에 출처 열을 더합니다. 미지원 CSV는 헤더만 포함하고 사유는 JSON·설명에 보존합니다. 정비 CSV는 전체 원본 참조·품질 플래그를 보존해 화면 요약과 행수가 다를 수 있습니다.')
        labels={'analysis.csv':'분석 결과 CSV','maintenance.csv':'데이터 정비 목록 CSV','plan.json':'분석 계획 JSON','trace.json':'실행 Trace JSON','summary.md':'결과 설명 Markdown'}
        try:files=service.exports(result)
        except Exception:
            st.error('실행 증거가 만료되었거나 변경되어 다운로드를 차단했습니다. 질문을 다시 실행해 주세요.');return
        for name,(mime,data) in files.items():st.download_button(labels[name],data,file_name=name,mime=mime,key='download_'+name,width='stretch',on_click='ignore')
