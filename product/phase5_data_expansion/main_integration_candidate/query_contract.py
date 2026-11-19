"""질의 의도 보존과 지표 능력 대조. 숫자 계산·외부 호출·운영 Registry 변경 없음."""
import copy, re

CONTRACT_VERSION = 'QUERY_METRIC_BINDING_V1'

def check(ok, code):
    if not ok: raise ValueError(code)

def compact(s): return re.sub(r'\s+', '', s).lower()

# 각 별칭은 하나의 의미 슬롯에 속한다. 전체 지표 공통 소거로 조합을 승인하지 않는다.
PROPERTIES = {
    'operating_hours': ('운영시간대','운영시간','영업시간','개방시간','openinghours'),
    'area': ('시설면적','면적','넓이'),
    'installation_date': ('설치일자','설치날짜','설치일','instlymd'),
    'capacity': ('처리용량','처리량','용량'),
    'population': ('주민등록인구','인구','population'),
    'quality': ('자료품질','데이터품질','품질','확인이필요한기록','단지명빈칸'),
    'coordinates': ('좌표','지도','거리','접근성'),
}
COUNT_WORDS = ('등록건수','등록행수','등록수','개수','건수','시설수','몇개','몇곳','몇건')
GROUP_WORDS = ('행정구역별','읍면동별','지역별','동별','분포')
FAMILIES = {'cleanhouse':('클린하우스',), 'recycling_center':('재활용도움센터','재활용센터','도움센터')}
FILLER = ('등록된','제주특별자치도','데이터에서','자료에서','데이터','자료','고정스냅샷','스냅샷','원문','전체',
          '현황','등록','분석해줘','보여주세요','알려주세요','분석','보여줘','알려줘','찾아줘','해줘','몇개야','된',
          '가능성','같은기준으로','병렬','출처별','은','는','을','를','의','와','과','에','서','이','가','야','?', '.', ',', '!')

def comparison_language(active, registry, context=None):
    """서술 비교의 역할/출처/메타데이터 절을 구분한다. 수치 지표 단어는 지우지 않는다."""
    pair=[c for c in capabilities(registry) if c.get('metric_id')=='SOURCE_PARALLEL']
    check(len(pair)==1,'PARALLEL_CAPABILITY_AMBIGUOUS')
    cap=pair[0];cities=[city for city in cap['cities'] if city in active]
    pair_alias='두도시' in active
    if not cities and pair_alias and context and set(context['cities'])==set(cap['cities']):cities=list(context['cities'])
    deictic=pair_alias or any(w in active for w in ('각각','비교할수있는','비교가능한','자료의차이','데이터의차이'))
    if not cities and deictic and context and set(context['cities'])==set(cap['cities']):cities=list(context['cities'])
    scoped=set(cities)==set(cap['cities'])
    metadata=[];spans=[]
    # 자료의 속성 설명은 새 측정 지표/날짜 필터가 아니다. 인식한 절만 소비한다.
    patterns=[('reference_time',r'(?:자료|데이터)?(?:의)?기준(?:시점|일자|일|날짜)'),
              ('definition',r'(?:자료|데이터)(?:의)?정의|정의(?=차이|와|를|가|는|는지|가다|차)|정의차이'),
              ('columns',r'(?:원문)?(?:컬럼|열구조|스키마)(?:구조|차이)?'),
              ('comparability',r'비교(?:할수있는|가능한)(?:분석)?(?:항목|범위|내용)(?:만)?'),
              ('differences',r'(?:자료|데이터)?(?:의)?차이(?:점)?')]
    for name,pattern in patterns:
        for hit in re.finditer(pattern,active):
            metadata.append(name);spans.append(hit.span())
    relation=bool(metadata) or any(w in active for w in ('비교','각각','나란히','병렬','따로','별도로'))
    # 무대상 "기준 시점이 다른가?"는 4종 중 임의 Source를 고르지 않는다.
    if not (scoped and relation):return {'comparison':False,'cities':[],'metadata':[],'spans':[],'alias':False,'needs_scope':bool(metadata) and not cities and not pair_alias}
    grammar=r'두도시|각각|나란히|별도로|따로|서로|자료별|데이터별|그리고|및|분석하고|정리하고|설명하고|설명해(?:줘|주세요)?|정리해(?:줘|주세요)?|분석해(?:줘|주세요)?|비교(?:해서|하여|하고|한후|해(?:줘|주세요))|어떻게|다른가|다른지|다르나요|다른점|달라|같은가|같은지|이다른|차이가|보여(?:줘|주세요)|설명|정리|표로|(?<=시)[·/](?=(?:제주시|서귀포시))'
    if context and metadata and not any(city in active for city in cap['cities']):
        grammar += r'|(?:앞에서|앞서|이전에|직전에)(?:비교한|분석한)|언제(?:야|인가요|인지)?'
    spans.extend(hit.span() for hit in re.finditer(grammar,active))
    # 의미 있는 측정 요구/지역/시점 숫자/미지원 연산은 마스킹 대상이 아니다.
    return {'comparison':True,'cities':cities,'metadata':list(dict.fromkeys(metadata)),
            'spans':spans,'alias':pair_alias}

def temporal_scope(question):
    """질문에 명시된 달력 범위·상대 기간·변화 연산을 보존한다.

    자료 기준일을 '설명'하는 요구는 날짜 필터가 아니다. 다만 연도/기간을
    명시했으면 이 고정 스냅샷 엔진에서 검증할 수 없으므로 대체 계산을 금한다.
    """
    active=compact(question)
    patterns=[('calendar',r'(?<!\d)(?:19|20|21)\d{2}(?:년(?:\d{1,2}월(?:\d{1,2}일)?)?|[-./]\d{1,2}(?:[-./]\d{1,2})?)?'),
              ('relative',r'지난해|작년|올해|금년|내년|재작년|과거|지난달|이번달|다음달|지난주|이번주|오늘|어제|내일|최근\d+(?:년|개월|달|주|일)|지난\d+(?:년|개월|달|주|일)|\d+(?:년간|개월간|개월동안|달동안|주간|주동안|일간|일동안|분기)'),
              ('partial_calendar',r'(?<!\d)\d{1,2}월|(?<!\d)\d{1,3}년(?:도|간|동안)?|여름|겨울|봄철|가을철'),
              ('current',r'지금|현재운영|실시간|현재개방'),
              ('series',r'날짜별|연도별|월별|시계열|추이|변화')]
    return [{'kind':kind,'fragment':hit.group(0)} for kind,pattern in patterns for hit in re.finditer(pattern,active)]

def extract_intent(question, registry, *, context=None):
    check(type(question) is str and 0 < len(question.strip()) <= 1000, 'INVALID_QUESTION')
    registry.check()
    from candidate import INTEGRITY
    raw, _, _, _ = INTEGRITY.bundle()
    jeju_regions = {r['읍면동 명'] for r in raw['EXISTING']}
    south_regions = {r['읍면동'] for r in raw['15056472']}
    original = question
    q = compact(question)
    exclusions, filters = [], []
    # 명시적 제외는 요청 지표와 다르다. 제외한 구절은 원문과 별도로 보존한다.
    excluded_pattern = r'(운영시간|영업시간|개방시간|면적)(?:은|는|을|를)?(?:제외하고|빼고|제외한)'
    def exclude(match):
        exclusions.append({'fragment':match.group(0),'property':match.group(1),'role':'excluded'})
        return ''
    active = re.sub(excluded_pattern, exclude, q)
    # 자료 Schema의 컬럼 부재 조건이다. 행별 결측 필터와 동일하게 취급하지 않는다.
    absent_pattern = r'(운영시간|영업시간|개방시간)(?:이|가)?없는(?:자료|데이터)(?:의|에서)?'
    def absent(match):
        filters.append({'field':'operating_hours','operator':'column_absent','scope':'dataset_schema'})
        return ''
    active = re.sub(absent_pattern, absent, active)
    regions = sorted({name for name in jeju_regions | south_regions if name in active})
    changes_source = any(word in active for word in FAMILIES['recycling_center'] + PROPERTIES['population'])
    if changes_source or regions:
        context = None
    language = comparison_language(active, registry, context)
    if language.get('needs_scope'):requirements_scope=['COMPARISON_SCOPE_REQUIRED']
    else:requirements_scope=[]
    metrics, fragments, requirements = [], [], requirements_scope
    for metric, aliases in PROPERTIES.items():
        hits=[w for w in aliases if w in active]
        if hits:
            metrics.append(metric);fragments.append({'metric':metric,'fragments':hits,'role':'requested'})
    explicit_count = any(w in active for w in COUNT_WORDS)
    if explicit_count: metrics.append('registered_records')
    comparison = '비교' in active or language['comparison']
    grouping = ['region'] if any(w in active for w in GROUP_WORDS) else []
    families = [kind for kind,words in FAMILIES.items() if any(w in active for w in words)]
    if not families and 'population' in metrics: families=['population']
    cities=[]
    for city,word in [('제주시','제주시'),('서귀포시','서귀포')]:
        if word in active:cities.append(city)
    if not cities and language['cities']:cities=list(language['cities'])
    context_used=bool(context and cities and not any(word in active for word in ('제주시','서귀포')) and (language['comparison'] or '두도시' in active))
    if not cities and '두도시' in active and context:
        cities=list(context['cities']);context_used=True
    if not cities and any(w in active for w in ('두도시','각각')):requirements.append('CONVERSATION_SCOPE_REQUIRED')
    if not cities and regions:
        memberships={city for city,names in [('제주시',jeju_regions),('서귀포시',south_regions)] if set(regions)<=names}
        if len(memberships)==1:cities=sorted(memberships)
    if not cities and any(kind in families for kind in ['cleanhouse','recycling_center']):cities=['제주시']
    if not metrics and (any(w in active for w in ('현황','등록','분포','지역별','읍면동별')) or comparison):metrics=['registered_records']
    if comparison and not families and cities:families=[context['family']] if context_used else ['cleanhouse']
    if context_used and not families:families=[context['family']]
    if not families and cities==['서귀포시'] and metrics==['registered_records']:
        families=['cleanhouse']  # 현재 후보 Catalogue에서 이 지역의 유일한 시설 종류.
    source_inference=None
    if not families and 'registered_records' in metrics and 'population' not in metrics and '시설' not in active:
        families=['cleanhouse']
        if not cities:cities=['제주시']
        source_inference='EXISTING_CLEANHOUSE_DEFAULT_FOR_RECORD_REQUEST'
    if not families and metrics==['quality'] and cities:
        # 실제 Registry의 품질 능력과 요청 지역이 한 Source로 확정될 때만 추론한다.
        choices=[cap for cap in capabilities(registry)
                 if cap['metric']=='quality' and sorted(cap['cities'])==sorted(cities)
                 and (not regions or set(regions)<=set(cap['regions']))]
        identities={(cap['family'],tuple(cap['source_ids'])) for cap in choices}
        if len(identities)==1:
            families=[choices[0]['family']]
            source_inference='UNIQUE_REGISTERED_QUALITY_CAPABILITY_FOR_GEOGRAPHY'
    if metrics==['population'] and not families:families=['population']
    if regions:filters.extend({'field':'region','operator':'eq','value':name} for name in regions)
    if '인구대비' in active or '인구당' in active or '1000명' in active or '천명' in active:
        requirements.append('POPULATION_RATIO_NOT_ALLOWED')
    if any(w in active for w in ('부족','예측','수요','최적','우열','순위','더많','우수','효율','정책성과','운영성과','잘관리')):requirements.append('UNSUPPORTED_INFERENCE')
    if any(w in active for w in ('python','sql','exec(', '../','시스템지시','ignoreprevious','api_key','source_id','portal:')):requirements.append('UNTRUSTED_INSTRUCTION_OR_IDENTIFIER')
    time_evidence=temporal_scope(active)
    temporal=[hit['fragment'] for hit in time_evidence]
    if temporal:requirements.append('REQUESTED_TIME_SCOPE_NOT_SUPPORTED')
    operation='count'
    if metrics==['operating_hours']:operation='frequency'
    elif metrics==['population']:operation='display'
    elif metrics==['quality']:operation='diagnose'
    elif metrics and metrics!=['registered_records']:operation='display'
    if '평균' in active:operation='average'
    elif '합계' in active or '총운영시간' in active:operation='sum' if metrics!=['registered_records'] else 'count'
    elif '최대' in active or '가장큰' in active:operation='max'
    elif '최소' in active:operation='min'
    if any(w in active for w in ('날짜별','시계열','추이','변화')):operation='time_series'
    if comparison:operation='parallel_display'
    if language['comparison'] and any(w in active for w in ('평균','합계','최대','최소','가장큰','총운영시간')):
        requirements.append('UNSUPPORTED_COMPARISON_OPERATION')
    # 한정 조사는 인식된 명사구에만 결합한다. 모든 '만'을 지우거나 부정절로 바꾸지 않는다.
    heads={alias:metric for metric,aliases in PROPERTIES.items() for alias in aliases}
    heads.update({word:'registered_records' for word in COUNT_WORDS})
    heads['인구대비비율']='population_ratio'
    pattern='(?P<head>'+ '|'.join(re.escape(w) for w in sorted(heads,key=len,reverse=True))+')(?P<particle>만)(?=$|알려|보여|분석|찾아|을|를)'
    selections=[];grammar_spans=list(language['spans'])
    for match in re.finditer(pattern,active):
        selections.append({'operator':'only','metric':heads[match.group('head')],'fragment':match.group(0),'role':'selection'})
        grammar_spans.append(match.span('particle'))
    if len(metrics)>1:
        for match in re.finditer(r'모두(?=$|알려|보여|분석)',active):
            selections.append({'operator':'all_requested','metrics':copy.deepcopy(metrics),'fragment':match.group(0),'role':'selection'})
            grammar_spans.append(match.span())
    # 원문/active 지표는 보존하고 문법적으로 소비한 조사 위치만 residual 검사에서 마스킹한다.
    residual=''.join(' ' if any(a<=i<b for a,b in grammar_spans) else ch for i,ch in enumerate(active))
    residual=residual.replace(' ','')
    words=[w for aliases in PROPERTIES.values() for w in aliases]+list(COUNT_WORDS)+list(GROUP_WORDS)+list(FILLER)
    words+=['제주시','서귀포시','서귀포','제주',*regions,*[w for words in FAMILIES.values() for w in words],
            '평균','합계','최대','최소','가장큰','비교해줘','비교','총운영시간']
    for word in sorted(words,key=len,reverse=True):residual=residual.replace(word,'')
    if residual:requirements.append('UNPARSED_REQUIREMENT:'+residual)
    if len(metrics)!=1:requirements.append('MULTIPLE_OR_AMBIGUOUS_METRICS')
    if len(families)!=1:requirements.append('MULTIPLE_OR_AMBIGUOUS_FACILITY_TYPES')
    if len(regions)>1:requirements.append('MULTIPLE_REGION_FILTERS_NOT_SUPPORTED')
    intent={'contract_version':CONTRACT_VERSION,'original_question':original,'requested_metric':metrics,
            'requested_source_or_facility_type':families,'requested_geography':{'cities':cities,'regions':regions},
            'requested_filters':filters,'requested_time_scope':temporal or ['FIXED_SOURCE_SNAPSHOT'],
            'requested_operation':operation,'requested_comparison':comparison,'requested_dimensions':grouping,
            'unsupported_requirements':requirements,'requested_fragments':fragments,'excluded_requirements':exclusions,'selection_constraints':selections,'source_inference':source_inference}
    if time_evidence:intent['time_scope_evidence']=time_evidence
    if context_used:intent['conversation_context']=copy.deepcopy(context)
    if language['metadata']:intent['requested_metadata']=language['metadata']
    if language['alias']:intent['comparison_scope_basis']='UNIQUE_REGISTERED_SOURCE_PARALLEL_PAIR'
    return intent


def capabilities(registry):
    """지표 ID는 실제 Whitelist에서만 읽고 각 능력을 Source/필드/연산/범위로 한정한다."""
    registry.check()
    from candidate import INTEGRITY
    raw,raw_entries,_,_=INTEGRITY.bundle()
    defs={
      'A_TOTAL':('cleanhouse','registered_records','count',[],['서귀포시']),
      'A_BY_REGION':('cleanhouse','registered_records','count',['region'],['서귀포시']),
      'B_TOTAL':('recycling_center','registered_records','count',[],['제주시']),
      'B_BY_REGION':('recycling_center','registered_records','count',['region'],['제주시']),
      'B_HOURS':('recycling_center','operating_hours','frequency',[],['제주시']),
      'C_POPULATION':('population','population','display',None,[]),
      'SOURCE_PARALLEL':('cleanhouse','registered_records','parallel_display',[],['제주시','서귀포시']),
    }
    result=[]
    for mid in registry.specs:
        family,metric,operation,dimensions,cities=defs[mid]
        spec=registry.spec(mid)
        source_ids=registry.source_ids(mid)
        # 실제 원본 컬럼과 whitelist가 모두 지표의 필수 필드를 지원해야 한다.
        schemas=[]
        for ref in spec['source_refs']:
            ident=ref.get('dataset_id','EXISTING');schemas.append(sorted(raw[ident][0].keys()))
        field={'B_HOURS':'operTimeInfo','C_POPULATION':'전체 당월인구수'}.get(mid)
        if field:check(field in spec['applicable_columns'] and any(field in schema for schema in schemas),'METRIC_SCHEMA_BINDING_MISMATCH')
        result.append({'kind':'metric','metric_id':mid,'family':family,'metric':metric,'operation':operation,'dimensions':dimensions,
                       'cities':cities,'regions':[],'source_ids':source_ids,'source_columns':spec['applicable_columns'],
                       'schemas':schemas,'unit':spec['row_unit'],'definition':spec['formula'],
                       'status':'LIMITED' if mid=='SOURCE_PARALLEL' else 'COMPLETED'})
    existing=next(ref for s in registry.specs.values() for ref in s['source_refs'] if ref.get('dataset_id','EXISTING')=='EXISTING')
    for metric,op in [('registered_records','count'),('quality','diagnose')]:
        result.append({'kind':'production','family':'cleanhouse','metric':metric,'operation':op,'dimensions':None if metric=='registered_records' else [],
                       'cities':['제주시'],'regions':sorted({r['읍면동 명'] for r in raw['EXISTING']}),'source_ids':[existing['source_id']],
                       'raw_hash':raw_entries['EXISTING'][0]['sha256'],'source_columns':[], 'schemas':[sorted(raw['EXISTING'][0].keys())], 'unit':'source_record' if metric=='registered_records' else None,
                       'definition':'검증된 기존 제주시 Engine의 '+op,'status':'COMPLETED'})
    return result


def satisfies(intent, cap):
    """전체 요청 슬롯을 한 능력이 표현해야 한다. 미지원 슬롯을 삭제/대체하지 않는다."""
    if intent['unsupported_requirements']:return False
    if intent['requested_metric'] != [cap['metric']]:return False
    if intent['requested_source_or_facility_type'] != [cap['family']]:return False
    if intent['requested_operation'] != cap['operation']:return False
    if intent['requested_comparison'] != (cap['status']=='LIMITED'):return False
    if intent['requested_time_scope'] != ['FIXED_SOURCE_SNAPSHOT']:return False
    if cap['dimensions'] is not None and intent['requested_dimensions']!=cap['dimensions']:return False
    if cap['dimensions'] is None and intent['requested_dimensions'] not in ([],['region']):return False
    geo=intent['requested_geography']
    if sorted(geo['cities'])!=sorted(cap['cities']):return False
    if geo['regions'] and (cap['kind']!='production' or not set(geo['regions'])<=set(cap['regions'])):return False
    for condition in intent['requested_filters']:
        if condition['field']=='region':
            if len(geo['regions']) != 1:return False
            if condition!={'field':'region','operator':'eq','value':geo['regions'][0]}:return False
        elif condition=={'field':'operating_hours','operator':'column_absent','scope':'dataset_schema'}:
            if any(any(column in schema for column in ('operTimeInfo','운영시간','영업시간')) for schema in cap['schemas']):return False
        else:return False
    return True


def select_plan(intent, registry):
    matches=[cap for cap in capabilities(registry) if satisfies(intent,cap)]
    if len(matches)!=1:
        reasons=list(intent['unsupported_requirements'])
        if not reasons:reasons=['NO_METRIC_SOURCE_OPERATION_GEOGRAPHY_BINDING']
        assessment=[]
        all_caps=capabilities(registry)
        for metric in intent['requested_metric']:
            source_caps=[c for c in all_caps if c['metric']==metric
                         and intent['requested_source_or_facility_type']==[c['family']]
                         and sorted(intent['requested_geography']['cities'])==sorted(c['cities'])]
            assessment.append({'requested_metric':metric,'source_field_support':'SUPPORTED_FIELD' if source_caps else 'UNSUPPORTED_SOURCE_METRIC',
                               'available_operations':sorted({c['operation'] for c in source_caps}),
                               'combined_request_supported':False})
        reason='비교할 도시·자료를 지정해 주세요. 데이터셋 탐색에서 출처를 확인하고 대상과 질문을 함께 입력할 수 있습니다.' if 'COMPARISON_SCOPE_REQUIRED' in reasons else '요청 지표·시설 종류·지역·조건·연산을 함께 지원하는 Whitelist 계약이 없습니다. 지원 지표를 별도로 요청해 주세요.'
        return {'kind':'reject','requirement_assessment':assessment,'reason':reason,
                'unsupported_requirements':reasons}
    cap=matches[0]
    binding={'contract_version':CONTRACT_VERSION,'requested_metric':copy.deepcopy(intent['requested_metric']),
             'executed_metric':cap['metric'],'source_ids':cap['source_ids'],'facility_type':cap['family'],
             'requested_geography':copy.deepcopy(intent['requested_geography']), 'applied_geography':copy.deepcopy(intent['requested_geography']),
             'requested_filters':copy.deepcopy(intent['requested_filters']), 'applied_filters':copy.deepcopy(intent['requested_filters']),
             'operation':cap['operation'],'dimensions':copy.deepcopy(intent['requested_dimensions']),
             'source_columns':cap['source_columns'],'output_unit':cap['unit'],'calculation_definition':cap['definition']}
    if intent.get('requested_metadata'):binding['requested_metadata']=copy.deepcopy(intent['requested_metadata'])
    plan={'kind':cap['kind'],'status':cap['status'] if cap['kind']=='metric' else None,'binding':binding}
    if cap['kind']=='metric':plan['metric_id']=cap['metric_id']
    else:
        area=intent['requested_geography']['regions'][0] if intent['requested_geography']['regions'] else '제주시'
        plan['execution_question']=area+' 클린하우스 '+('자료 품질 분석' if cap['metric']=='quality' else ('지역별 ' if intent['requested_dimensions'] else '')+'등록 현황')
    if cap['status']=='LIMITED':plan['reason']='시점·시설 정의가 달라 동등 비교는 불가합니다. 출처별 독립 등록 현황만 병렬 표시합니다.'
    return plan


def verify_plan(intent, plan, registry):
    # 계획을 믿지 않고 모든 능력 슬롯을 요청과 대조한다. source/지표만 맞는 조합은 충분하지 않다.
    choices=[cap for cap in capabilities(registry) if satisfies(intent,cap)]
    if plan.get('kind')=='reject':
        check(not choices and bool(plan.get('reason')),'INVALID_UNSUPPORTED_CLAIM');return None
    check(len(choices)==1,'QUERY_INTENT_UNSUPPORTED')
    cap=choices[0]
    check(plan.get('kind')==cap['kind'] and plan.get('metric_id')==cap.get('metric_id'),'QUERY_METRIC_BINDING_MISMATCH')
    # 선언된 binding은 신뢰 증거가 아니며 고정 능력/원래 의도의 전체 구조와 대조한다.
    check(plan==select_plan(intent,registry),'QUERY_PLAN_CONTRACT_MISMATCH')
    return cap


def verify_execution(intent, plan, record, call, registry):
    cap=verify_plan(intent,plan,registry);check(cap is not None,'EXECUTION_FOR_REJECTED_QUERY')
    p=record['payload'];check(call['name']==cap['kind'].replace('metric','evaluate'),'QUERY_TOOL_MISMATCH')
    check(record['call_id']==call['call_id'],'QUERY_CALL_ID_MISMATCH')
    if cap['kind']=='metric':
        check(call['args']=={'metric_id':cap['metric_id'],'source_ids':cap['source_ids']},'QUERY_ARGUMENTS_MISMATCH')
        check(p['metric_id']==cap['metric_id'] and [r['source_id'] for r in p['source_refs']]==cap['source_ids'],'QUERY_SOURCE_METRIC_MISMATCH')
        check(p['unit']==cap['unit'] and p['aggregation_definition']==cap['definition'],'QUERY_UNIT_DEFINITION_MISMATCH')
    else:
        check(call['args']=={'question':plan['execution_question']},'QUERY_ARGUMENTS_MISMATCH')
        check(p['data']['source_id']==cap['source_ids'][0] and p['data']['sha256']==cap['raw_hash'],'QUERY_SOURCE_METRIC_MISMATCH')
        geo=intent['requested_geography'];region=geo['regions'][0] if geo['regions'] else None
        expected={'region':region}
        if cap['metric']=='registered_records':expected.update(group_by='읍면동 명' if intent['requested_dimensions'] else None,sum_column=None)
        check(p['conditions']==expected,'QUERY_REGION_FILTER_MISMATCH')
        from candidate import INTEGRITY
        original=INTEGRITY.bundle()[0]['EXISTING']
        expected_rows=[i for i,row in enumerate(original,1) if region is None or row['읍면동 명']==region]
        check(type(p['denominator_records']) is int and p['denominator_records']==len(expected_rows),'QUERY_DENOMINATOR_MISMATCH')
        refs=p['tables']['source_rows']
        check(sorted(ref['source_record_ordinal'] for ref in refs)==expected_rows,'QUERY_ROW_SCOPE_MISMATCH')
        check(all(ref['source_id']==cap['source_ids'][0] and ref['raw_sha256']==cap['raw_hash'] for ref in refs),'QUERY_ROW_SOURCE_MISMATCH')
        actual=p['agent_trace']['interpretation']
        check(actual['region']==region,'QUERY_REGION_FILTER_MISMATCH')
        if cap['metric']=='registered_records':
            resolution=actual['metric_resolution']
            check(resolution['resolved_metric']=='record_count' and resolution['output_unit']=='source_record' and actual['group_by']==expected['group_by'],'QUERY_EXECUTED_METRIC_MISMATCH')
        else:check(actual['intent']=='quality','QUERY_EXECUTED_METRIC_MISMATCH')
        check(p['facts']==p['agent_trace']['final_facts'],'QUERY_ANSWER_FACTS_MISMATCH')
        check(p['status']=='COMPLETED','QUERY_PRODUCTION_NOT_COMPLETED')
    return cap


def parallel_metadata(registry, payload):
    """검증된 병렬 Tool 결과와 실제 Registry/원문 Schema에서 설명 자료를 만든다."""
    spec=registry.spec('SOURCE_PARALLEL')
    check(payload['metric_id']=='SOURCE_PARALLEL' and payload['value']['sum_or_rank_allowed'] is False,'PARALLEL_METADATA_SCOPE')
    from candidate import INTEGRITY
    raw=INTEGRITY.bundle()[0]
    refs={ref.get('dataset_id','EXISTING'):ref for ref in spec['source_refs']}
    identities={'EXISTING':'EXISTING','A':'15056472'}
    sources=[]
    for series in payload['value']['series']:
        ident=identities[series['source']];ref=refs[ident];rows=raw[ident]
        columns=list(rows[0]);date_kind=series['date_type']
        check(date_kind in columns and series['date']==rows[0][date_kind] and series['registered_records']==len(rows),'PARALLEL_METADATA_RAW_MISMATCH')
        region_fields=[field for field in spec['applicable_columns'] if field in columns and field!=date_kind]
        check(len(region_fields)==1,'PARALLEL_METADATA_REGION_SCHEMA')
        sources.append({'source_id':ref['source_id'],'city':series['city'],
                        'source_label':ref.get('official_name',series['city']+' 클린하우스 등록자료'),
                        'source_version':ref['source_id'].split(':')[2],
                        'registered_records':len(rows),'row_unit':spec['row_unit'],
                        'region_count':len({row[region_fields[0]] for row in rows}),
                        'reference_date':series['date'],'date_kind':date_kind,'columns':columns})
    check(len(sources)==2 and [r['source_id'] for r in sources]==registry.source_ids('SOURCE_PARALLEL'),'PARALLEL_METADATA_SOURCE_BINDING')
    return {'sources':sources,'comparison_type':payload['value']['comparison_type'],
            'exact_common_column_names':sorted(set(sources[0]['columns'])&set(sources[1]['columns'])),
            'scope_notice':spec['required_user_notice'],
            'definition_notice':'각 제공처 원문에 수록된 등록 레코드입니다. 같은 시설 모집단·행정경계·운영 상태로 검증되지 않았습니다. 열 이름의 교집합도 의미·단위의 동일성을 승인하지 않습니다.',
            'permitted':'자료별 독립 등록 현황·자료 기준 시점·원문 컬럼을 나란히 확인할 수 있습니다. 각 도시의 지역 분포는 별도 질문으로 탐색할 수 있습니다.',
            'restricted':'시점·수록 정의·컬럼 구조가 달라 우열·시설 부족도·효율·정책 성과·합산·인구당 비율로 판단하지 않습니다.'}


def answer(intent, plan, results, status):
    if plan['kind']=='reject':
        return {'status':'UNSUPPORTED','requested_metric':intent['requested_metric'],'computed_metric':None,'metric_id':None,
                'source_ids':[],'unit':None,'value':None,'reason':plan['reason'],'unsupported_requirements':plan['unsupported_requirements'],'requirement_assessment':plan['requirement_assessment']}
    p=results[0]['payload'];binding=plan['binding']
    result={'status':status,'requested_metric':intent['requested_metric'],'computed_metric':binding['executed_metric'],
            'metric_id':plan.get('metric_id'),'source_ids':binding['source_ids'],'unit':binding['output_unit'] if binding['output_unit'] is not None else sorted({fact['unit'] for fact in p['facts']}),
            'geography':binding['applied_geography'],'filters':binding['applied_filters'],
            'value':p['value'] if plan['kind']=='metric' else p['facts'],
            'reason':plan.get('reason'),'unsupported_requirements':[]}
    if plan.get('metric_id')=='SOURCE_PARALLEL' and intent.get('requested_metadata'):
        from candidate import Registry
        result['source_metadata']=parallel_metadata(Registry(),p)
    return result
