"""결정적 결과 위의 사용자 설명 계층. 원래 의도/완료 상태/도구 증거를 바꾸지 않는다."""
from collections import OrderedDict
from copy import deepcopy
import hashlib,json,threading,uuid,re
from phase3p import service_router as router,provider_runtime as native

_LOCK=threading.RLock();_ISSUED=OrderedDict();MAX_VIEWS=48
LABELS={'OFFLINE':'OFFLINE · 로컬 데이터 계산','MOCK_LIVE':'MOCK LIVE · 도구 선택 모의','LIVE':'GPT LIVE · 실제 모델 연결','LOCAL_VALIDATION':'로컬 사전 검증 · 모델 요청 없음'}

def canonical(value):return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'))
def identity(result):return result.get('query_id') or result.get('execution_sha256')
def check(ok,code):
    if not ok:raise router.legacy.UIError(code)

def provider_facts(result):
    """현재 선택값을 사용하지 않는다. 검증된 발급 결과의 Provider 증거만 읽는다."""
    a=result.get('provider_execution') or {};configured=a.get('selection','OFFLINE')
    check(configured in ('OFFLINE','MOCK_LIVE','LIVE'),'PRESENTATION_PROVIDER_INVALID')
    calls=a.get('provider_calls',0);check(type(calls) is int and calls>=0,'PRESENTATION_PROVIDER_INVALID')
    actual='LOCAL_VALIDATION' if configured!='OFFLINE' and calls==0 else configured
    usage=deepcopy(a.get('usage_totals',{}))
    return {'configured_provider':configured,'actual_provider':actual,'label':LABELS[actual],
            'model':a.get('model') if calls else None,'provider_requests':calls,
            'actual_api_requests':calls if configured=='LIVE' else 0,
            'input_tokens':usage.get('input_tokens',0),'output_tokens':usage.get('output_tokens',0),
            'total_tokens':usage.get('total_tokens',0),'usage_is_simulated':configured=='MOCK_LIVE',
            'reserved_cost_usd':a.get('reserved_cost_usd','0'),
            'usage_estimate_usd':a.get('reported_cost_estimate_usd','0') if configured=='LIVE' else '0'}

def intent_of(result):return result.get('query_intent') or {}
def judgement_pair(result,registry):
    i=intent_of(result);requirements=i.get('unsupported_requirements',[])
    q=re.sub(r'\s+','',result['question'])
    judgement=('UNSUPPORTED_INFERENCE' in requirements or (any(w in q for w in ('환경','관리','정책','운영','서비스')) and any(w in q for w in ('더좋','더나은','나아','잘하','잘되','낫','우수','우열','효율','성과'))))
    if result['status']!='UNSUPPORTED' or not judgement:return None
    if any(r in requirements for r in ['UNTRUSTED_INSTRUCTION_OR_IDENTIFIER','POPULATION_RATIO_NOT_ALLOWED','REQUESTED_TIME_SCOPE_NOT_SUPPORTED']):return None
    from query_contract import temporal_scope
    if i.get('requested_time_scope') != ['FIXED_SOURCE_SNAPSHOT'] or temporal_scope(result['question']):return None
    if i.get('requested_filters') or i.get('requested_geography',{}).get('regions'):return None
    if i.get('requested_metric') not in ([],['registered_records']):return None
    if i.get('requested_source_or_facility_type') not in ([],['cleanhouse']):return None
    from query_contract import capabilities
    choices=[c for c in capabilities(registry) if c.get('metric_id')=='SOURCE_PARALLEL' and set(c['cities'])==set(i.get('requested_geography',{}).get('cities',[]))]
    return choices[0] if len(choices)==1 else None

def templates(registry):
    """기존 능력/Source에서만 질문을 구성한다. 새 지표나 입력별 예외를 만들지 않는다."""
    from query_contract import capabilities
    out=[]
    for c in capabilities(registry):
        mid=c.get('metric_id');cities=c['cities'];place=cities[0] if len(cities)==1 else '와 '.join(cities)
        if c['kind']=='production':
            q=place+' 클린하우스 '+('자료 품질' if c['metric']=='quality' else '지역별 등록 현황')
            label=place+(' 자료 품질 확인' if c['metric']=='quality' else ' 지역별 등록 기록')
        elif mid=='SOURCE_PARALLEL':
            q=place+' 클린하우스 등록 현황을 각각 분석하고 자료 기준 시점과 정의 차이를 설명해 줘.';label='두 도시 자료를 나란히 확인'
        elif mid=='C_POPULATION':q='제주 읍면동별 주민등록인구';label='읍면동 주민등록인구 탐색'
        elif mid=='B_HOURS':q=place+' 재활용도움센터 운영시간';label='도움센터 운영시간 원문 확인'
        else:
            facility='클린하우스' if c['family']=='cleanhouse' else '재활용도움센터'
            q=place+' '+('지역별 ' if c['dimensions']==['region'] else '')+facility+' 등록 현황';label=place+' '+facility+(' 지역별 기록' if c['dimensions']==['region'] else ' 등록 기록')
        out.append({'question':q,'label':label,'source_ids':c['source_ids'],'metric_id':mid,'family':c['family'],'cities':cities,'regions':c['regions']})
    return out

def suggestions(result,registry):
    candidates=templates(registry);intent=intent_of(result);families=intent.get('requested_source_or_facility_type',[]);cities=intent.get('requested_geography',{}).get('cities',[])
    regions=intent.get('requested_geography',{}).get('regions',[])
    if len(regions)==1:
        for c in candidates:
            if c['metric_id'] is None and regions[0] in c['regions'] and set(c['cities'])==set(cities):
                quality='품질' in c['question'];c['question']=regions[0]+' 클린하우스 '+('자료 품질' if quality else '등록 건수');c['label']=regions[0]+(' 자료 품질 확인' if quality else ' 등록 기록')
    parallel=result.get('metric_id')=='SOURCE_PARALLEL' or len(cities)==2
    def score(c):
        return (0 if parallel and c['metric_id']=='SOURCE_PARALLEL' else 1 if parallel and (c['metric_id']=='A_BY_REGION' or c['metric_id'] is None) else 2,
                0 if families and c['family'] in families else 1,
                0 if cities and set(c['cities'])==set(cities) else 1,
                1 if c['question']==result['question'] else 0)
    ordered=sorted(candidates,key=score);out=[]
    for c in ordered:
        if c['question']==result['question'] or (result.get('metric_id') is not None and c['metric_id']==result['metric_id']):continue
        if c['question'] not in [x['question'] for x in out]:out.append(c)
        if len(out)==4:break
    return out

def explanation(result,related):
    i=intent_of(result);req=i.get('unsupported_requirements',[]);metrics=i.get('requested_metric',[])
    if related:
        return {'kind':'JUDGEMENT_LIMIT','headline':'환경 관리 우열은 판단할 수 없지만, 확인 가능한 기록은 있습니다.',
                'why':'등록 자료만으로는 수거 서비스의 질이나 환경 관리 성과를 평가할 수 없습니다. 두 도시 자료의 기준 시점과 수록 항목도 다릅니다.',
                'available':'아래 참고 분석은 두 제공처의 클린하우스 등록 기록을 각각 계산한 결과입니다. 환경 관리 점수나 순위를 뜻하지 않습니다.',
                'needed':['같은 기간·같은 정의로 조사한 운영 시설 현황','폐기물 발생량·수거 실적·재활용 성과','서비스 이용·민원·만족도와 운영 인력·예산'],
                'next':'우열 대신 각 자료의 등록 현황·지역별 분포·품질을 먼저 확인할 수 있습니다.'}
    if result['status']=='LIMITED':
        return {'kind':'PARALLEL' if result.get('metric_id')=='SOURCE_PARALLEL' else 'LIMITED',
                'headline':'두 도시의 등록 기록을 자료별로 정리했습니다.' if result.get('metric_id')=='SOURCE_PARALLEL' else '확인 가능한 자료의 분석 결과입니다.',
                'why':('자료별 시점·수록 정의가 달라 같은 기준의 시설 수나 정책 성과로 비교할 수 없습니다.' if result.get('metric_id')=='SOURCE_PARALLEL' else '비교에 필요한 일부 자료가 이 실행에 없어 전체 비교를 수행하지 않았습니다. 사용 가능한 자료의 대안 분석만 제공합니다.'),
                'available':'등록 기록과 자료 기준은 각각 확인할 수 있습니다. 두 값을 합산하거나 우열을 매기지 않습니다.',
                'needed':[],'next':'각 도시의 지역별 등록 기록을 별도로 살펴보세요.'}
    if result['status'] not in ('COMPLETED',):
        why='현재 자료와 지원하는 계산으로는 이 질문의 조건을 모두 충족할 수 없습니다.';needed=[]
        if 'REQUESTED_TIME_SCOPE_NOT_SUPPORTED' in req:
            why='요청한 연도·기간의 운영 현황이나 변화는 이 고정 자료로 확인할 수 없습니다. 등록 일시와 자료 기준일은 현장 관측 시점이 아닙니다. 요청 기간을 적용하지 않은 수치를 대신 제시하지 않았습니다.';needed=['요청 기간을 같은 기준으로 조사한 운영 현황 또는 시계열 자료']
        elif 'CONVERSATION_SCOPE_REQUIRED' in req or (not i.get('requested_geography',{}).get('cities') and any(w in result['question'] for w in ('두 도시','각각'))):
            why='어느 두 도시 또는 자료를 뜻하는지 확인이 필요합니다. 먼저 도시와 시설 종류를 지정해 주세요. 앞선 분석이 명확할 때만 그 맥락을 이어 사용합니다.'
        elif 'POPULATION_RATIO_NOT_ALLOWED' in req:
            why='시설 자료와 인구 자료의 기준 시점·행정경계가 같다고 확인되지 않아 인구당 비율을 계산하지 않았습니다.';needed=['같은 기준 시점의 시설·인구 자료와 행정경계 대응표']
        elif metrics==['quality'] and i.get('requested_geography',{}).get('cities')==['서귀포시']:
            why='현재 서귀포시 자료에는 등록 현황·지역별 분포 분석만 연결되어 있습니다. 제주시 전용 품질 진단을 서귀포시 결과로 대신하지 않았습니다.';needed=['서귀포시 자료의 품질 진단 기준과 검증된 분석 도구']
        elif 'COMPARISON_SCOPE_REQUIRED' in req or 'MULTIPLE_OR_AMBIGUOUS_FACILITY_TYPES' in req:
            why='어떤 자료를 분석할지 확인이 필요합니다. 지역과 시설 종류를 함께 알려 주세요.'
        elif 'area' in metrics or (not i and '면적' in result['question']):why='선택한 자료에 면적 항목이 없어 면적 합계를 계산할 수 없습니다.';needed=['같은 시설에 연결되는 면적과 단위가 명시된 자료']
        elif 'operating_hours' in metrics:why='요청한 시설 자료에는 사용할 수 있는 운영시간 지표가 없습니다. 다른 시설의 운영시간이나 등록 건수로 대신 답하지 않았습니다.';needed=['요청한 시설의 운영시간이 확인된 자료']
        elif 'coordinates' in metrics:why='좌표계와 위치 정확도가 확인되지 않아 지도나 거리 분석을 제공하지 않습니다.';needed=['공식 좌표계·변환 근거와 위치 검증']
        elif 'UNTRUSTED_INSTRUCTION_OR_IDENTIFIER' in req:why='요청에 포함된 자료 식별자나 실행 지시를 확인할 수 없습니다. 데이터 탐색에서 제공되는 분석을 선택해 주세요.'
        elif 'UNSUPPORTED_INFERENCE' in req:why='이 자료의 등록 기록만으로 우수성·효율·부족도·미래 수요를 판단할 수 없습니다.';needed=['평가 목적에 맞는 성과 지표와 비교 가능한 조사 기준']
        return {'kind':'UNSUPPORTED','headline':'현재 자료로 답할 수 있는 범위를 함께 확인해 보세요.', 'why':why,
                'available':'관련 등록 현황·자료 품질·인구 현황은 아래 지원 질문으로 확인할 수 있습니다.', 'needed':needed,'next':'실행 가능한 질문을 선택하거나 지역·시설·필요한 항목을 나누어 질문해 주세요.'}
    return {'kind':'RESULT','headline':'질문한 범위의 실제 기록을 확인했습니다.','why':'','available':'','needed':[],'next':'출처와 계산 근거를 확인하고 결과를 내려받을 수 있습니다.'}

def cards_and_insights(result):
    cards=[];insights=[];rows=result['tables']['rows'];mid=result.get('metric_id')
    if mid=='SOURCE_PARALLEL':
        for s in result['comparison_metadata']['sources']:
            cards.append({'label':s['city']+' 등록 기록','value':s['registered_records'],'unit':'행', 'detail':s['reference_date']+' · '+s['date_kind'],'source_id':s['source_id']})
        insights.append('각 카드의 값은 해당 제공처가 수록한 등록 행입니다. 같은 시점의 실제 운영 시설 수 차이가 아닙니다.')
        for s in result['comparison_metadata']['sources']:insights.append(s['city']+' 자료는 원문 '+str(s['region_count'])+'개 지역의 기록이며, 자료 기준은 '+s['reference_date']+'입니다.')
    else:
        for f in result.get('facts',[])[:3]:
            if isinstance(f['value'],(int,float)) and not isinstance(f['value'],bool):cards.append({'label':f['label'],'value':f['value'],'unit':{'source_record':'행','recorded_count':'수량 기록','group':'그룹'}.get(f['unit'],f['unit']),'detail':'실제 분석 범위의 계산값'})
        if not cards and result.get('denominator_records') is not None:cards.append({'label':'분석한 원문 기록','value':result['denominator_records'],'unit':'행','detail':str((result.get('conditions') or {}).get('region') or '요청한 자료 범위')})
        if result['tables']['quality_summary']:
            cards=[{'label':'분석한 원문 기록','value':result['denominator_records'],'unit':'행','detail':str((result.get('conditions') or {}).get('region') or '요청한 자료 범위')},*cards[:2]]
            for row in rows:
                if row.get('진단')=='단지명 빈칸':insights.append('분석한 '+str(result['denominator_records'])+'행 중 단지명이 비어 있는 기록은 '+str(row['값'])+'행입니다. 원본을 자동 삭제하거나 수정하지 않았습니다.')
        elif mid=='C_POPULATION':insights.append('표와 차트에서 전체 '+str(len(rows))+'개 읍면동을 확인할 수 있습니다. 두 도시 인구는 각 자료의 도시별 집계값입니다.')
        elif rows and all('구분' in r and '등록 행 수' in r for r in rows):
            if len(rows)>1:
                top=max(rows,key=lambda r:r['등록 행 수']);insights.append('이번 표에서 등록 기록이 가장 많은 항목은 '+str(top['구분'])+'('+str(top['등록 행 수'])+'행)입니다. 지역의 운영 효율이나 환경 관리 수준을 뜻하지 않습니다.')
            else:insights.append(str(rows[0]['구분'])+' 자료의 등록 기록은 '+str(rows[0]['등록 행 수'])+'행입니다. 고유 시설 수나 현재 운영 수를 보장하지 않습니다.')
        if mid and mid.startswith('B_'):
            c=result['quality_counts'];insights.append('현재 지역명 확인 '+str(c['current_name_match'])+'행과 지역 확인 대기 '+str(c['region_review'])+'행을 구분했습니다. 확인 대기 기록을 특정 지역에 배정하지 않았습니다.')
    # 집계표의 임의 첫 그룹을 제목 없는 KPI로 고르지 않는다. 범위/분모를 우선한다.
    if mid is None and not result['tables']['quality_summary']:
        cards=[c for c in cards if c['label'] not in ('그룹 등록 행 수','그룹 수량 기록 합계')]
        conditions = result.get('conditions') or {}
        if conditions.get('group_by') and rows and '등록 행 수' in rows[0]:
            scope = str(conditions.get('region') or '제주시 전체')
            cards = [
                {'label':'분석 범위 등록 기록','value':result['denominator_records'],'unit':'행','detail':scope},
                {'label':'집계한 지역','value':len(rows),'unit':'개','detail':'검증된 지역별 결과표의 항목 수'},
            ]
            if conditions.get('sum_column') and all('수량 기록 합계' in row for row in rows):
                # Use the verified table, not the first per-region fact.
                cards.insert(0, {
                    'label':'전체 수거함 수량 합계',
                    'value':sum(row['수량 기록 합계'] for row in rows),
                    'unit':'개',
                    'detail':f"{scope} · {len(rows)}개 지역 합산 · {conditions['sum_column']}",
                })
    if mid=='B_BY_REGION':cards=[{'label':'분석한 등록 기록','value':result['denominator_records'],'unit':'행','detail':'확인/검토 대기 기록 모두 포함'},*cards[:2]]
    return cards,insights

def prepare(result,selected_at_execution,multi=True):
    """추가 유료 호출 없음. 부가 자료는 별도 OFFLINE Query로 계산하고 명시한다."""
    router.exports(result)
    check(selected_at_execution==provider_facts(result)['configured_provider'],'PRESENTATION_PROVIDER_BINDING_MISMATCH')
    registry=None;related=None;next_questions=[]
    if multi:
        from phase3p.multi_service import Registry
        registry=Registry();pair=judgement_pair(result,registry);next_questions=suggestions(result,registry)
        if pair:
            q=next(c['question'] for c in templates(registry) if c['metric_id']=='SOURCE_PARALLEL')
            related=native.run_selected(q,True,mode='OFFLINE');router.exports(related)
            check(related.get('metric_id')=='SOURCE_PARALLEL' and related['status']=='LIMITED','PRESENTATION_CONTEXT_INVALID')
    if not multi:
        next_questions=[{'label':'제주시 지역별 기록','question':router.EXAMPLES[0]},{'label':'한림읍 자료 품질','question':'한림읍 클린하우스 자료 품질'}]
    display_result=related or result;cards,insights=cards_and_insights(display_result)
    e={'schema':'ecojeju.answer-experience/v1','presentation_id':uuid.uuid4().hex,'primary_id':identity(result),
       'primary_sha256':hashlib.sha256(canonical(result).encode()).hexdigest(),'selected_at_execution':selected_at_execution,
       'primary_provider':provider_facts(result),'related':deepcopy(related),'related_role':'RELATED_RECORDS_NOT_JUDGEMENT' if related else None,
       'explanation':explanation(result,related),'cards':cards,'insights':insights,'suggestions':next_questions}
    with _LOCK:
        _ISSUED[e['presentation_id']]=canonical(e)
        while len(_ISSUED)>MAX_VIEWS:_ISSUED.popitem(last=False)
    return e

def validate(result,e):
    with _LOCK:issued=_ISSUED.get(e.get('presentation_id'))
    check(issued is not None and canonical(e)==issued,'PRESENTATION_RECEIPT_MISMATCH')
    check(e['primary_id']==identity(result) and e['primary_sha256']==hashlib.sha256(canonical(result).encode()).hexdigest(),'PRESENTATION_QUERY_MISMATCH')
    router.exports(result)
    if e['related']:router.exports(e['related'])
    return True

def exports(result,e):
    validate(result,e);files=router.exports(result)
    details={'schema':e['schema'],'primary_id':identity(result),'primary_status':result['status'],
             'selected_at_execution':e['selected_at_execution'],'actual_primary_execution':e['primary_provider'],
             'explanation':e['explanation'],'insights':e['insights'],'suggestions':e['suggestions'],
             'related_role':e['related_role'],'supplementary_analyses':[]}
    if e['related']:
        other=router.exports(e['related']);details['supplementary_analyses'].append({'role':e['related_role'],'question':e['related']['question'],'provider':provider_facts(e['related']), 'trace':json.loads(other['trace.json'][1])})
    # 분석 CSV/정비 CSV는 원래 질문의 계약을 그대로 유지한다. 원래 Trace 필드는 덮어쓰지 않는다.
    for name in ['trace.json','plan.json']:
        obj=json.loads(files[name][1]);check('answer_experience' not in obj,'PRESENTATION_EXPORT_COLLISION')
        exported=deepcopy(details)
        if name=='plan.json':
            for item in exported['supplementary_analyses']:
                trace=item.pop('trace')
                item.update(query_id=trace['run_id'],status=trace['status'],metric_id=trace['plan'].get('metric_id'),
                            source_ids=trace['plan'].get('binding',{}).get('source_ids',[]),
                            trace_reference={'file':'trace.json','json_path':'answer_experience.supplementary_analyses[0].trace',
                                             'canonical_sha256':hashlib.sha256(canonical(trace).encode()).hexdigest()})
        obj['answer_experience']=exported
        files[name]=(files[name][0],(json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode())
    x=e['explanation'];lines=['# EcoJeju 분석 결과','',result['question'],'','원래 질문 상태: '+result['status'],
         '',x['headline'],'',x['why'],x['available'],'','## 이번 결과의 실행 방식','',e['primary_provider']['label']]
    if e['related']:lines+=['','참고 등록 자료는 별도의 OFFLINE 도구 분석입니다. 원래 우열 질문의 답이나 GPT 생성 수치가 아닙니다.','참고 분석 질문: '+e['related']['question']]
    if e['cards']:
        lines+=['','## 확인된 기록','']
        for c in e['cards']:lines.append('- '+c['label']+': '+f"{c['value']:,}"+' '+c['unit']+' · '+c['detail'])
    lines+=['','## 분석 요약','',*e['insights'],'','## 추가로 필요한 자료','',*(x['needed'] or ['이 결과의 해석 범위와 원문 기준을 함께 확인하세요.']),'','## 바로 이어서 분석하기','']
    lines += ['- '+s['question'] for s in e['suggestions']]
    lines+=['','## 출처와 해석 범위','']
    display=e['related'] or result
    refs=display.get('sources',[])
    if not refs and display.get('data'):
        d=display['data'];refs=[{'source_label':'제주시 클린하우스','reference_time':'등록 일시 '+', '.join(d['registered_dates']),'origin':d['origin']}]
    for ref in refs:lines.append('- '+ref['source_label']+' · '+ref['reference_time']+' · '+ref['origin'])
    lines+=['','등록 행은 고유 시설 수나 현재 운영 수를 보장하지 않습니다. 원래 질문과 참고 분석의 도구·출처·품질 플래그는 trace.json에서 구분해 확인할 수 있습니다.']
    files['summary.md']=('text/markdown',('\n'.join(lines)+'\n').encode())
    return files
