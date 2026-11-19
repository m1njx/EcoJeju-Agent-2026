"""사용자용 표시만 바꾼다. 발급 결과·기계 필드·실행 조건은 변형하지 않는다."""
import pandas as pd

ASSESSMENT_LABELS={
 'available_operations':'지원 연산','combined_request_supported':'복합 요청 지원',
 'requirement':'요청 항목','supported':'지원 여부','reason':'제한 사유',
 'source_field_support':'자료 항목 지원','source_id':'Source ID','metric_id':'Metric ID','field':'자료 항목',
 'requested_metric':'요청 지표','source':'자료','facility_type':'시설 종류',
 'operation':'요청 연산','unit':'단위','metric':'지표','support_status':'지원 상태'}

def assessment_display(rows):
    return pd.DataFrame(rows).rename(columns=ASSESSMENT_LABELS)

def result_table_height(row_count):
    return max(96,min(360,38+35*row_count))

def source_mismatch_info(selected_id,result,catalogue):
    if not selected_id:return None
    labels={s['source_id']:s['name'] for s in catalogue}
    actual=[r['source_id'] for r in result.get('sources',[])] if result.get('_multi_source') else [result['data']['source_id']]
    if not actual or selected_id in actual:return None
    if selected_id not in labels or any(s not in labels for s in actual):
        return '탐색 자료와 분석 자료의 표시 정보를 확인할 수 없습니다. 실제 분석 근거의 Source ID를 확인해 주세요.'
    return ('현재 탐색 자료와 이번 질문에 사용된 자료가 다릅니다.\n\n'
            +'탐색: '+labels[selected_id]+'\n\n분석: '+' · '.join(labels[s] for s in actual)
            +'\n\n질문의 시설·지역·지원 지표와 Registry 검증을 기준으로 분석했습니다. 탐색 선택은 질문의 필터를 바꾸지 않습니다.')

def show_source_context(result,service,st):
    if not service.multi_source_enabled():return
    selected=st.session_state.get('multi_catalogue_source')
    try:notice=source_mismatch_info(selected,result,service.catalogue())
    except Exception:
        notice='탐색 자료의 표시 정보를 확인하지 못했습니다. 이번 분석의 출처·실행 근거에서 실제 Source ID를 확인해 주세요.'
    if notice:
        with st.container(key='source_mismatch_notice'):st.info(notice)
