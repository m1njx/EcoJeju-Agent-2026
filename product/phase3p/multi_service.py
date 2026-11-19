"""검증된 Runtime을 MAIN 표시·내보내기 계약과 선택한 Provider에 연결한다."""
from collections import OrderedDict
import copy,hashlib,json,sys,threading
from pathlib import Path
from phase3p import service as legacy
ROOT=Path(__file__).resolve().parents[1]
CANDIDATE=ROOT/'phase5_data_expansion/main_integration_candidate'
if str(CANDIDATE) not in sys.path:sys.path.insert(0,str(CANDIDATE))
from candidate import Runtime,Registry,canonical

_LOCK=threading.RLock()
_RECEIPTS=OrderedDict()
_LEGACY_RECEIPTS=OrderedDict()
MAX_RECEIPTS=24
MIME={'csv':'text/csv','json':'application/json','md':'text/markdown'}

def catalogue():
    registry=Registry();data=registry.catalogue()
    out=[]
    for source_id,ref in data['sources'].items():
        out.append({'source_id':source_id,'name':ref.get('official_name','제주시 클린하우스 등록자료'),
                    'version':source_id.split(':')[2], 'origin':ref.get('official_url',ref.get('url','')),
                    'raw_files':copy.deepcopy(ref['raw_files']), 'processed_file':copy.deepcopy(ref.get('processed_file')),
                    'metrics':[mid for mid,s in data['metrics'].items() if source_id in [r['source_id'] for r in s['source_refs']]],
                    'data_status':'기존 고정 CSV GO' if source_id.startswith('portal:15110514:') else '검증 후보 · 운영·배포 검토 중',
                    'license':copy.deepcopy(ref.get('license'))})
    return sorted(out,key=lambda s:(not s['source_id'].startswith('portal:15110514:'),s['source_id']))


def _legacy_quantity_request(question):
    """후보가 지원하지 않는 기존 수량 합계는 검증된 단일 Source 계약으로만 보존."""
    if type(question) is not str:return False
    from query_contract import temporal_scope
    if temporal_scope(question):return False
    lower=question.lower()
    if any(word in lower for word in ('서귀포','센터','인구','source_id','portal:')):return False
    registry,ds,_,_=legacy.load_context()
    from ecojeju_agent.interpreter import interpret
    try:interpretation=interpret(question,registry)
    except ValueError:return False
    res=interpretation.get('metric_resolution') or {}
    bindings=res.get('requested_bindings',[])
    return (interpretation.get('intent')=='aggregate' and interpretation.get('source_ids')==[ds.metadata.source_id]
            and res.get('metric_supported') is True and len(bindings)==1 and bindings[0].get('supported') is True
            and bindings[0].get('operation')=='sum' and interpretation.get('sum_column')==bindings[0].get('column')
            and interpretation['sum_column'] in ds.headers)


def _presentation(trace,registry):
    plan=trace['plan'];answer=trace.get('answer');records=trace['results'];p=records[0]['payload'] if records else None
    tables={'rows':[],'maintenance':[],'quality_summary':[],'coordinates':[],'source_rows':[]}
    refs=[];denominator=None;conditions={};notices=list(trace['limitations']);facts=[];mid=plan.get('metric_id')
    if p and plan['kind']=='production':
        tables=copy.deepcopy(p['tables']);denominator=p['denominator_records'];conditions=copy.deepcopy(p['conditions']);facts=copy.deepcopy(p['facts'])
        ref=registry.sources[p['data']['source_id']]
        refs=[{'source_id':p['data']['source_id'],'source_label':'제주시 클린하우스 등록자료','source_version':p['data']['version'],
               'raw_files':copy.deepcopy(ref['raw_files']),'raw_sha256':[p['data']['sha256']],'processed_sha256':None,
               'reference_time':'원문 등록일시 '+', '.join(p['data']['registered_dates']),'unit':'등록 행 / 수량 기록',
               'origin':p['data']['origin'],'license':p['data']['license']}]
        notices.extend(p['limitations'])
    elif p:
        spec=registry.spec(mid);value=p['value'];refs=copy.deepcopy(p['source_refs'])
        for ref in refs:
            original=next(r for r in spec['source_refs'] if r['source_id']==ref['source_id'])
            ref.update(origin=original.get('official_url','https://www.data.go.kr/data/15110514/fileData.do'),
                       license=copy.deepcopy(original.get('license','출처 명시·기존 승인 명세 참조')),
                       reference_time=p['reference_time'],unit=p['unit'])
        denominator=None if mid=='SOURCE_PARALLEL' else value['regions'] if mid=='C_POPULATION' else sum(r['input_record_count'] for r in refs)
        conditions={'metric_id':mid,'region':p['region_scope'],'definition':p['aggregation_definition'],'reference_time':p['reference_time']}
        notices.extend([p['required_user_notice'],'신규 자료의 운영·최종 배포 승인은 검토 중입니다. 현재 분석은 검증된 후보 지표 범위에 한정합니다.'])
        if mid in ('A_TOTAL','B_TOTAL'):
            label='서귀포시' if mid=='A_TOTAL' else '제주시 재활용도움센터'
            tables['rows']=[{'구분':label,'등록 행 수':value['registered_records']}]
            facts=[{'label':'등록 행','value':value['registered_records'],'unit':'행'}]
        elif mid in ('A_BY_REGION','B_BY_REGION'):
            groups=value.get('regions',value.get('exact_current_name_regions',{}))
            tables['rows']=[{'구분':name,'등록 행 수':n,'지역 확인 상태':'원문 명칭' if mid=='A_BY_REGION' else '현재명칭 일치'} for name,n in groups.items()]
            if mid=='B_BY_REGION':
                tables['rows'].append({'구분':'지역 매핑 확인 대기','등록 행 수':value['REVIEW_REQUIRED'],'지역 확인 상태':'REVIEW_REQUIRED'})
                facts=[{'label':'현재명칭 일치','value':value['exact_records'],'unit':'행'},{'label':'매핑 확인 대기','value':value['REVIEW_REQUIRED'],'unit':'행'}]
            else:facts=[{'label':'등록 행','value':value['total'],'unit':'행'},{'label':'원문 지역','value':len(groups),'unit':'개'}]
        elif mid=='B_HOURS':
            tables['rows']=[{'운영시간 원문':name,'등록 행 수':n} for name,n in value['original_text_frequency'].items()]
            facts=[{'label':'원문 표기 종류','value':len(value['original_text_frequency']),'unit':'종'},{'label':'등록 행','value':value['total'],'unit':'행'}]
        elif mid=='C_POPULATION':
            tables['rows']=[{'도시':r['city'],'지역':r['region'],'주민등록인구(명)':r['current_total'],'기준연월':r['reference_date'],'원본 행 순번':r['source_row']} for r in value['rows']]
            cities=list(dict.fromkeys(row['city'] for row in value['rows']))
            facts=[{'label':city+' 주민등록인구','value':value['city_totals'][city],'unit':'명'} for city in cities]
        elif mid=='SOURCE_PARALLEL':
            # series의 검증된 역할과 원본 manifest 식별자를 연결한다. 시점·정의가 다른
            # 두 Source를 같은 모집단으로 합산/순위화하지 않는다. 원본 payload는 보존한다.
            by_dataset={raw['dataset_id']:ref for ref in refs for raw in ref['raw_files']}
            roles={'EXISTING':'EXISTING','A':'15056472'}
            for row in value['series']:
                ref=by_dataset.get(roles.get(row['source']))
                if ref is None:raise legacy.UIError('PARALLEL_SOURCE_BINDING_INVALID')
                date=row['date']+' '+row['date_type']
                ref['reference_time']=row['city']+' '+date
                tables['rows'].append({'도시':row['city'],'등록 행 수':row['registered_records'],
                                      '날짜 의미':row['date_type'],'원문 날짜':row['date'],
                                      '자료명':ref['source_label'],'행별 Source ID':ref['source_id'],
                                      '자료별 기준 시점':date,
                                      '비교 범위':'출처별 독립 등록 현황 · 시점·정의 차이로 우열·합산 불가'})
        tables['source_rows']=copy.deepcopy(records[0].get('source_rows',[]))
        if mid.startswith('B_'):
            tables['maintenance']=[{'Source ID':r['source_id'],'원본 행 참조':canonical(r['source']),
                                    '품질 플래그':canonical(r['quality_flags']),'지역 상태':r.get('region_status'),
                                    'CRS 상태':r.get('crs_status'),'날짜 상태':r.get('date_status')} for r in tables['source_rows'] if r['quality_flags']]
    if trace['status']=='UNSUPPORTED':notices.append(trace['answer']['reason'])
    if trace['status']=='BLOCKED':notices.append('실행 증거 또는 안전 조건을 검증하지 못해 중단했습니다.')
    result={'_multi_source':True,'query_id':trace['run_id'],'question':trace['question'],'status':trace['status'],
            'status_label':legacy.STATUS_LABELS.get(trace['status'],'안전하게 중단됨'),
            'mode':'오프라인 · 다중 데이터 후보 · 규칙 기반 해석 · 외부 LLM 미사용',
            'metric_id':mid,'query_intent':copy.deepcopy(trace['query_intent']),'answer':copy.deepcopy(answer),
            'normalized_question':plan.get('execution_question',trace['question']),
            'source_selection_reason':trace['query_intent'].get('source_inference') or 'EXPLICIT_QUERY_INTENT_AND_VALIDATED_REGISTRY',
            'denominator_records':denominator,'conditions':conditions,'tables':tables,'facts':facts,'sources':refs,
            'quality_counts':{'current_name_match':sum(r.get('region_status')=='EXACT_CURRENT_NAME_ONLY' for r in tables['source_rows']),
                              'region_review':sum(r.get('region_status')=='REVIEW_REQUIRED' for r in tables['source_rows']),
                              'coordinate_review':sum('INVALID_OR_UNVERIFIED_COORDINATE' in r.get('quality_flags',[]) for r in tables['source_rows']),
                              'date_review':sum('DATE_SEMANTICS_UNVERIFIED' in r.get('quality_flags',[]) for r in tables['source_rows'])},
            'quality_flags':copy.deepcopy(p.get('quality_flags',{})) if p and plan['kind']=='metric' else {},
            'limitations':list(dict.fromkeys(notices)),'trace':copy.deepcopy(trace),
            'independent_review':'PENDING_REVIEW','production_integration':'PRODUCTION_INTEGRATION_PENDING','live_multi_source':'PENDING'}
    if mid=='SOURCE_PARALLEL':
        from query_contract import parallel_metadata
        result['comparison_metadata']=parallel_metadata(registry,p)
    return result


def comparison_context(result):
    """Retain only a verified, issued two-source comparison for future questions."""
    if result.get('metric_id') == 'SOURCE_PARALLEL' and result.get('status') == 'LIMITED':
        if validate(result):
            return copy.deepcopy(result)
    return None


def run_analysis(question, *, provider=None, context_result=None):
    # 기존 수량 지표를 축소하지 않는다. 기존 Runtime의 Metric/Source 검증 전체를 실행한다.
    if _legacy_quantity_request(question):
        # 분석 엔진만 기존 계약을 사용한다. Mock/Live를 OFFLINE으로 바꾸지 않는다.
        selected=provider.for_legacy() if provider is not None else None
        if provider is not None and selected is None:raise legacy.UIError('LEGACY_PROVIDER_REQUIRED')
        result=legacy.run_analysis(question,provider=selected)
        if result['status']!='COMPLETED':
            code=result['status']
            if code in {'PROVIDER_TIMEOUT','PROVIDER_DEADLINE_EXCEEDED','PREVIEW_APPROVAL_EXPIRED','TOTAL_TIMEOUT'}:
                raise legacy.UIError(code)
            raise legacy.UIError('LEGACY_QUANTITY_COMPLETION_INVALID')
        with _LOCK:
            _LEGACY_RECEIPTS[result['execution_sha256']]=canonical(result)
            while len(_LEGACY_RECEIPTS)>MAX_RECEIPTS:_LEGACY_RECEIPTS.popitem(last=False)
        return result
    previous=None
    if context_result is not None:
        if not validate(context_result):raise legacy.UIError('CONVERSATION_EVIDENCE_INVALID')
        if context_result.get('metric_id')=='SOURCE_PARALLEL' and context_result['status']=='LIMITED':
            with _LOCK:prior_runtime,prior_trace,_=_RECEIPTS[context_result['query_id']]
            previous=(prior_runtime,copy.deepcopy(prior_trace))
    registry=Registry();runtime=Runtime(registry,provider=provider);trace=runtime.run(question,previous=previous)
    if provider is not None and trace['status']=='BLOCKED':
        raise legacy.UIError(trace.get('error_code','PROVIDER_EXECUTION_FAILED'))
    if not runtime.validate(trace)['valid']:
        raise legacy.UIError('MULTI_COMPLETION_INVALID')
    result=_presentation(trace,registry)
    if provider is not None:
        result['mode']=provider.display_mode
        result['provider_execution']=provider.safe_audit()
    with _LOCK:
        _RECEIPTS[result['query_id']]=(runtime,copy.deepcopy(trace),canonical(result))
        while len(_RECEIPTS)>MAX_RECEIPTS:_RECEIPTS.popitem(last=False)
    return result


def validate(result):
    try:
        with _LOCK:receipt=_RECEIPTS.get(result['query_id'])
        if receipt is None:return False
        runtime,trace,issued=receipt
        return canonical(result)==issued and runtime.validate(trace)['valid'] and runtime.smoke(trace)==runtime.validate(trace)
    except Exception:return False


def exports(result):
    if not validate(result):raise legacy.UIError('MULTI_EXPORT_UNVERIFIED')
    with _LOCK:runtime,trace,_=_RECEIPTS[result['query_id']]
    raw=runtime.exports(trace)
    aliases={'result.csv':'analysis.csv','quality.csv':'maintenance.csv'}
    out={aliases.get(name,name):(MIME[name.rsplit('.',1)[1]],data) for name,data in raw.items()}
    if set(out)!={'analysis.csv','maintenance.csv','plan.json','trace.json','summary.md'}:
        raise legacy.UIError('MULTI_EXPORT_SCHEMA_MISMATCH')
    # 사용자 표의 행/열을 유지하고 추적 정보는 평평한 열 및 JSON에 보존한다.
    refs=result['sources']
    audit={'Metric ID':result['metric_id'] or 'JEJU_VERIFIED_ENGINE',
           'Source ID':' | '.join(ref['source_id'] for ref in refs),
           '실행 상태':result['status'],
           '적용 지역':str((result['conditions'] or {}).get('region') or ''),
           '자료 기준':' | '.join(ref['reference_time'] for ref in refs)}
    rows=[{**row,**audit} for row in result['tables']['rows']]
    out['analysis.csv']=('text/csv',legacy.csv_bytes(rows,['실행 상태','안내','Metric ID','Source ID']))
    # 실제 Runtime 증거는 변조하지 않는다. v2 export는 원문/실행문을 구분한다.
    public_trace=copy.deepcopy(trace)
    if 'provider_execution' in result:public_trace['provider_execution']=copy.deepcopy(result['provider_execution'])
    public_trace.update(export_schema_version='ecojeju.trace-export/v2',
                        original_question=result['question'],
                        normalized_question=result['normalized_question'],
                        source_selection={'reason':result['source_selection_reason'],
                                          'source_ids':[ref['source_id'] for ref in refs],
                                          'metric_id':result['metric_id'],
                                          'applied_conditions':copy.deepcopy(result['conditions'])},
                        runtime_trace=copy.deepcopy(trace))
    out['trace.json']=('application/json',(json.dumps(public_trace,ensure_ascii=False,indent=2)+'\n').encode())
    plan=json.loads(out['plan.json'][1])
    plan['export_provenance']={'schema':'ecojeju.analysis-table/v2',
                               'original_question':result['question'],
                               'normalized_question':result['normalized_question'],
                               'metric_id':result['metric_id'],
                               'source_ids':[ref['source_id'] for ref in refs],
                               'status':result['status'],'conditions':result['conditions'],
                               'quality_flags':result['quality_flags'],
                               'columns':list(rows[0]) if rows else ['실행 상태','안내','Metric ID','Source ID'],
                               'row_count':len(rows)}
    out['plan.json']=('application/json',(json.dumps(plan,ensure_ascii=False,indent=2)+'\n').encode())
    out['summary.md']=('text/markdown',summary_markdown(result).encode('utf-8'))
    return out


def summary_markdown(result):
    """발급·검증된 표시 결과만 읽는다. 원시 JSON과 기계 필드는 Trace에 남긴다."""
    import html
    def text(value):return html.escape(str(value)).replace('|','\\|').replace('\n',' ')
    def number(value):
        return f'{value:,}' if isinstance(value,(int,float)) and not isinstance(value,bool) else text(value)
    lines=['# EcoJeju-Agent 분석 요약','',f"상태: **{result['status']} · {text(result['status_label'])}**",
           f"실행 모드: {text(result['mode'])}",'','## 분석 질문','',text(result['question']),
           '', '## 지표와 적용 범위','',f"- 지표: {text(result['metric_id'] or 'JEJU_VERIFIED_ENGINE')}",
           '- 적용 지역: '+text((result['conditions'] or {}).get('region') or '별도 지역 필터 없음')]
    if result['normalized_question']!=result['question']:
        lines.append('- 정규화 질문: '+text(result['normalized_question']))
    if result['denominator_records'] is not None:lines.append('- 분석 분모: '+number(result['denominator_records'])+' 원문 행')
    lines+=['','## 주요 계산 결과','']
    if result['status']=='UNSUPPORTED':
        lines.append('요청 조건을 지원하지 않아 수치를 계산하지 않았습니다. 아래 제한과 지원 범위를 확인해 주세요.')
    else:
        if result['status']=='LIMITED':lines.append('요청한 비교·판단은 제한됩니다. 아래 값은 출처별 기록이며 동등한 시설 수 비교가 아닙니다.')
        for fact in result['facts']:lines.append('- '+text(fact['label'])+': '+number(fact['value'])+' '+text(fact['unit']))
        rows=result['tables']['rows']
        if rows:
            columns=list(dict.fromkeys(k for row in rows for k in row))
            lines+=['','| '+' | '.join(map(text,columns))+' |','| '+' | '.join('---' for _ in columns)+' |']
            for row in rows:lines.append('| '+' | '.join(number(row.get(k,'')) for k in columns)+' |')
        elif not result['facts']:lines.append('이 상태에는 확정된 분석 수치가 없습니다.')
    if result.get('comparison_metadata'):
        metadata=result['comparison_metadata']
        lines+=['','## 자료 기준 시점·정의·컬럼 차이','',text(metadata['definition_notice'])]
        for source in metadata['sources']:
            lines+=['','### '+text(source['city'])+' · '+text(source['source_label']),
                    '- 자료 기준: '+text(source['reference_date'])+' · '+text(source['date_kind']),
                    '- 원문 지역: '+number(source['region_count'])+'개',
                    '- 원문 컬럼: '+', '.join(map(text,source['columns']))]
        lines+=['','확인 가능한 범위: '+text(metadata['permitted']),'',text(metadata['restricted'])]
    lines+=['','## 품질과 분석 제한','']
    labels={'current_name_match':'현재 지역명 확인','region_review':'지역 매핑 확인 대기',
            'coordinate_review':'좌표 확인 필요','date_review':'날짜 의미 확인 필요'}
    for key,label in labels.items():
        value=result['quality_counts'].get(key,0)
        if value:lines.append(f'- {label}: {number(value)} 원문 행')
    lines.extend('- '+text(item) for item in result['limitations'])
    if result['quality_flags']:lines.append('- 세부 품질 플래그와 원본 행은 정비 CSV와 실행 Trace에서 확인할 수 있습니다.')
    lines+=['','## 출처','']
    for ref in result['sources']:
        lines+=['### '+text(ref['source_label']),'', '- Source ID: `'+text(ref['source_id'])+'`',
                '- 자료 기준: '+text(ref['reference_time']),'- 출처: '+text(ref['origin']),
                '- 원본 SHA-256: '+', '.join('`'+text(h)+'`' for h in ref['raw_sha256']),'']
    if not result['sources']:lines.append('실행된 Source가 없습니다. 미지원 사유와 허용 가능한 대안은 실행 Trace에 보존합니다.')
    definition=(result['conditions'] or {}).get('definition')
    if definition:lines+=['','## 계산 근거','',text(definition)]
    lines+=['','등록 행은 고유 시설 수나 현재 운영 수를 뜻하지 않습니다. 미확정 좌표 지도·시계열·인구당 비율·시설 부족도 판단은 제공하지 않습니다.','']
    return '\n'.join(lines)


def legacy_exports(result):
    """다중 모드 안의 기존 수량 합계도 발급된 실행/완료 증거와 연결한다."""
    with _LOCK:issued=_LEGACY_RECEIPTS.get(result.get('execution_sha256'))
    if issued is None or canonical(result)!=issued:raise legacy.UIError('LEGACY_EXPORT_UNVERIFIED')
    from ecojeju_agent.completion import validate_completion
    registry=legacy.load_context()[0]
    if not validate_completion(result['agent_trace'],registry).valid:raise legacy.UIError('LEGACY_EXPORT_UNVERIFIED')
    return legacy.exports(result)
