"""한 중앙 Agent의 유한 순차 도구 실행·관찰·계획 수정·근거 검증 루프."""
from copy import deepcopy
import time
import secrets
from .contracts import AgentError,Limits,bounded,validate
from .interpreter import interpret,redact,sanitize
from .providers import RuleProvider,action
from .tools import Dispatcher,SCHEMAS,provider_schemas
from .validation import verify_result,verify_claims,result_facts,digest,semantic_digest
from .registry_trust import verify_registry
from .completion import VERSION, completion_valid, receipt_for, claim_values, restriction_for

ACTION_SCHEMA={'type':'object','properties':{'tool':{'type':'string','maxLength':50},
    'arguments':{'type':'object'},'reason':{'type':'string','maxLength':500}},
    'required':['tool','arguments','reason'],'additionalProperties':False}

class Agent:
    def __init__(self,registry,provider=None,limits=None,dispatcher=None,comparison_policy='alternative'):
        if comparison_policy not in ('alternative','limit_only'):raise AgentError('INVALID_COMPARISON_POLICY')
        self.comparison_policy=comparison_policy
        self.registry=registry;self.provider=provider or RuleProvider();self.limits=limits or Limits()
        self.dispatcher=dispatcher or Dispatcher(registry)
    def run(self,question):
        started=time.monotonic();deadline=started+self.limits.total_timeout
        trace={'question':redact(question),'provider_kind':self.provider.kind,
               'interpretation':None,'selected_data':[],'plan':[], 'events':[],'results':[],
               'sources':[],'final_facts':[],'limitations':[], 'status':'RUNNING',
               'official_data_gate':'NO_GO','independent_review':'PENDING_REVIEW',
               'execution_mode':'PRE_APPROVAL_PROTOTYPE','live_smoke_test':'LIVE_SMOKE_TEST_PENDING',
               'tool_attempts':0,'retry_count':0}
        verified=[];facts=[];last=None;fallback=None;seen={};retries=0
        execution_id=secrets.token_hex(16)
        contract={'policy':self.comparison_policy,'alternative':None,'comparison_evidence':None}
        trace['comparison_contract']=contract
        execution={'version':VERSION,'comparison_policy':self.comparison_policy,'execution_id':execution_id,'question':trace['question'],
                   'interpretation':None,'selected_data':[],'calls':[],'finish':None}
        trace['execution_evidence']=execution
        used_call_ids=set()
        def stop(status,reason):
            trace['status']=status
            trace['limitations'].append(reason)
            trace['final_facts']=facts
            if status in {'COMPLETED','LIMITED','UNSUPPORTED'} and not completion_valid(trace,self.registry):
                trace['status']='RESULT_VALIDATION_FAILED'
                reason='공통 완료 계약과 실행 증거가 일치하지 않음'
                trace['final_facts']=[]
            if fallback:trace['limitations'].append(fallback)
            trace['answer']=((fallback+'; 대안 분석: ') if fallback else '')+' '.join([f"{f['label']}: {f['value']} ({f['unit']})" for f in trace['final_facts'] if (f.get('group') is None and f['label'] != '그룹 등록 행 수')]) or reason
            trace['limitations']+=['대회 필수 데이터 인정 UNKNOWN / 공식 게이트 NO_GO',
                '등록 행은 고유시설 수가 아니며 등록일은 현장 관측일이 아님',
                '부족·예측·사각지대·실시간·경로 판단은 제공하지 않음']
            safe_trace=sanitize(trace)
            safe_trace['trace_sha256']=digest(safe_trace)
            return safe_trace
        try:
            verify_registry(self.registry)
            if hasattr(self.provider,'begin_run'):self.provider.begin_run()
            intent=interpret(question,self.registry);trace['interpretation']=intent;trace['metric_resolution']=intent.get('metric_resolution')
            execution['interpretation']=deepcopy(intent)
            if intent['intent'] in {'blocked','unsupported','clarify'}:
                return stop({'blocked':'BLOCKED','unsupported':'UNSUPPORTED','clarify':'NEEDS_CLARIFICATION'}[intent['intent']],intent['reason']+'; 가능한 후속 분석: 등록 현황 조회·집계·품질 점검')
            if intent.get('missing_versions') and intent['intent']!='compare':
                return stop('DATA_UNAVAILABLE','요청 제공판의 실제 입력이 없어 최신판으로 자동 치환하지 않음')
            allowed=set(intent['source_ids'])
            primary=self.registry.get(intent['source_ids'][0])
            if primary.dataset is None:return stop('DATA_UNAVAILABLE','선택한 지역·버전의 실제 검증 입력이 없어 다른 자료로 대체하지 않음')
            if intent['intent']!='compare':
                # 기존 동일 질문/계획의 재현 지문은 유지한다. 비교 대안은 새 실행 nonce로
                # 분리하고 그 밖에는 질문·원본·의도 전체로 다른 질문의 참조를 구분한다.
                execution_id=digest({'question':redact(question),'source_hash':primary.dataset.sha256,'intent':intent})[:32]
            trace['selected_data']=[d for d in self.registry.descriptors() if d['source_id'] in allowed]
            execution['execution_id']=execution_id;execution['selected_data']=deepcopy(trace['selected_data'])
            force=None
            for step in range(self.limits.max_steps):
                remaining=deadline-time.monotonic()
                if remaining<=0:raise AgentError('TOTAL_TIMEOUT')
                context={'question':redact(question),'interpretation':deepcopy(intent),
                         'catalogue':deepcopy(trace['selected_data']), 'last':deepcopy(last),
                         'fallback_reason':fallback,'primary_region_column':primary.dataset.metadata.region_column}
                if force:
                    proposal=force
                else:
                    schemas=provider_schemas()
                    guarded=getattr(self.provider,'propose_with_transport_deadline',None)
                    if guarded is not None:
                        # Product Live owns the transport worker and keeps ledger writes on the caller.
                        proposal=guarded(context,schemas,remaining)
                    else:
                        wait=min(self.limits.call_timeout,remaining)
                        proposal=bounded(lambda:self.provider.propose(context,schemas,wait),wait)
                force=None;validate(proposal,ACTION_SCHEMA)
                name,args=proposal['tool'],proposal['arguments']
                pending=getattr(self.provider,'pending',None)
                call_id=(pending['call_id'] if type(pending) is dict else digest({'execution':execution_id,'step':step})[:32])
                if call_id in used_call_ids:raise AgentError('PROVIDER_CALL_ID_INVALID')
                used_call_ids.add(call_id)
                trace['plan'].append({'step':step,'tool':name,'arguments':deepcopy(args),
                                      'call_id':call_id,'provider_reason_unverified':redact(proposal['reason'])})
                if name=='finish':
                    validate(args,SCHEMAS['finish']);verify_claims(args['claims'],verified)
                    alt=contract['alternative']
                    if alt is not None:
                        if alt['state']!='COMPLETED':return stop('NO_RESULT','계획한 대안 aggregate 검증이 미완료')
                        if not any(c.get('result_id')==alt['result_id'] and c['result_index']==alt['result_index']
                                   and c['path']=='payload.record_count' for c in args['claims']):
                            raise AgentError('UNSUPPORTED_CLAIM')
                        alt['finish_reference_verified']=True
                    if not facts and not any(r.get('operation')=='compare' for r in verified):return stop('NO_RESULT','수치 도구 실행 없이 답변 생성 중단')
                    refs=last.get('finish_claims',[]) if last else []
                    if not refs and verified and verified[-1].get('operation')=='compare':
                        refs=[{'result_index':len(verified)-1,'path':'payload.semantic_comparability',
                               'value':verified[-1]['payload']['semantic_comparability'],
                               'result_id':verified[-1]['execution_result_id']}]
                    ref_selected = None
                    if refs and args.get('claims'):
                        for c in args['claims']:
                            for r in refs:
                                if c.get('path') == r['path'] and c.get('value') == r['value'] and c.get('result_index') == r['result_index']:
                                    ref_selected = deepcopy(r)
                                    break
                            if ref_selected:
                                break
                    execution['finish']={'step':step,'call_id':call_id,'claims':deepcopy(args['claims']),
                                         'reference':ref_selected or (deepcopy(refs[0]) if refs else None)}
                    return stop('LIMITED' if fallback else 'COMPLETED','도구 결과와 원본 행 연결 검증 완료')
                if name not in SCHEMAS:raise AgentError('TOOL_NOT_ALLOWED')
                if last is None and name!='catalogue':raise AgentError('CATALOGUE_REQUIRED')
                if intent['intent']=='compare' and self.comparison_policy=='limit_only' and name not in {'catalogue','compare'}:
                    raise AgentError('INTENT_MISMATCH')
                if contract['alternative'] and contract['alternative']['state']=='PENDING' and name!='aggregate':
                    raise AgentError('FALLBACK_TOOL_REQUIRED')
                if trace['tool_attempts']>=self.limits.max_tools:raise AgentError('TOOL_LIMIT')
                signature=digest({'tool':name,'args':args});seen[signature]=seen.get(signature,0)+1
                if seen[signature]>2:raise AgentError('LOOP_LIMIT')
                trace['tool_attempts']+=1
                try:
                    # 사용자가 요청하지 않은 지표·필터로의 변경은 허용하지 않는다.
                    if name=='compare' and (len(intent['source_ids'])<2 or args.get('source_id')!=intent['source_ids'][0] or args.get('other_source_id')!=intent['source_ids'][1]):
                        raise AgentError('INVALID_SELECTION')
                    if name=='aggregate' and not fallback:
                        if args.get('source_id') not in allowed:raise AgentError('INVALID_SELECTION')
                        if args.get('group_by')!=intent.get('group_by') or args.get('sum_column')!=intent.get('sum_column'):raise AgentError('INTENT_MISMATCH')
                        binding=intent.get('metric_resolution')
                        if binding is None or not binding['metric_supported'] or binding['dataset_id']!=args.get('source_id'):
                            raise AgentError('METRIC_BINDING_MISMATCH')
                        actual=self.registry.get(args['source_id']).dataset
                        if actual is None or actual.sha256!=binding['source_hash'] or args.get('sum_column')!=binding['source_column']:
                            raise AgentError('METRIC_BINDING_MISMATCH')
                        if args.get('group_by')!=intent.get('group_by') or args.get('sum_column')!=intent.get('sum_column'):
                            raise AgentError('INTENT_MISMATCH')
                    if name=='aggregate' and fallback and (args.get('group_by')!=primary.dataset.metadata.region_column or args.get('sum_column') is not None):
                        raise AgentError('INTENT_MISMATCH')
                    if name=='aggregate' and fallback and args.get('source_id')!=primary.source_id:raise AgentError('INVALID_SELECTION')
                    remaining=deadline-time.monotonic()
                    if remaining<=0:raise AgentError('TOTAL_TIMEOUT')
                    result=bounded(lambda:self.dispatcher.execute(name,args,allowed,intent.get('region')),min(self.limits.call_timeout,remaining))
                    verify_result(name,args,result,self.registry)
                except AgentError as exc:
                    trace['events'].append({'step':step,'tool':name,'status':exc.code,'call_id':call_id})
                    # 페이지 기본값으로만 복구한다. 지역·지표·데이터 ID는 임의 수정하지 않는다.
                    repair=None
                    if name=='query' and exc.code in {'SCHEMA_RANGE','SCHEMA_TYPE'} and set(args)<=set(SCHEMAS['query']['properties']):
                        repair={'source_id':args.get('source_id'),'region':args.get('region'),'limit':20,'offset':0}
                        if args.get('source_id') not in allowed or args.get('region')!=intent.get('region'):repair=None
                    if repair and retries<self.limits.max_retries:
                        retries+=1;trace['retry_count']=retries
                        trace['events'].append({'step':step,'type':'replan','reason':'페이지 매개변수만 안전 기본값으로 수정','retry':retries})
                        force=action('query',repair,'입력 스키마 오류 1회 제한 복구');continue
                    raise
                except Exception:raise AgentError('TOOL_EXECUTION_FAILED') from None
                status=result['status'];last={'tool':name,'status':status,'arguments':deepcopy(args),
                    'facts':result_facts(name,result,intent.get('quality_focus')),
                    'result_sha256':result.get('result_sha256'),
                    'denominator_records':result.get('denominator_records'),
                    'conditions':result.get('conditions',{}),'unit':result.get('unit')}
                trace['events'].append({'step':step,'tool':name,'status':status,'call_id':call_id})
                record={'step':step,'call_id':call_id,'tool':name,'arguments':deepcopy(args),'status':status,
                        'result_digest':digest(result),'receipt':None,'claim_values':claim_values(result),
                        'restriction':restriction_for(name,args,result,step,call_id),
                        'sources':deepcopy([s for s in (result.get('sources') or [result.get('source')]) if s])}
                execution['calls'].append(record)
                if 'result_sha256' in result:
                    result_id=digest({'execution':execution_id,'index':len(verified),'hash':result['result_sha256'],'call_id':call_id})[:32]
                    trusted=deepcopy(result);trusted['execution_result_id']=result_id;verified.append(trusted)
                    facts=result_facts(name,result,intent.get('quality_focus')) or facts
                    receipt=receipt_for(name,result,result_id,step,call_id,intent.get('quality_focus'))
                    record['receipt']=deepcopy(receipt)
                    trace['results'].append(receipt)
                    # 모델이 원문 payload 경로를 추측하거나 그룹별 수치를 재작성하지 않도록
                    # 실제 검증을 마친 결과의 허용 경로 하나만 완료 참조로 제공한다.
                    finish_field={'aggregate':'record_count','query':'matched_records',
                                  'quality':'exact_duplicate_excess_records'}.get(name)
                    if finish_field and finish_field in result.get('payload',{}):
                        claims_list = [{'result_index':len(verified)-1,
                            'path':'payload.'+finish_field,'value':result['payload'][finish_field],'result_id':result_id}]
                        if name == 'aggregate' and 'aggregate_value' in result.get('payload',{}) and result['payload']['aggregate_value'] is not None:
                            claims_list.append({'result_index':len(verified)-1,
                                'path':'payload.aggregate_value','value':result['payload']['aggregate_value'],'result_id':result_id})
                        last['finish_claims'] = claims_list
                    sources=result.get('sources') or [result.get('source')]
                    for source in sources:
                        if source and source not in trace['sources']:trace['sources'].append(source)
                    if name=='aggregate' and contract['alternative']:
                        contract['alternative'].update(state='COMPLETED',result_index=len(verified)-1,
                            result_id=result_id,result_sha256=result['result_sha256'],finish_reference_verified=False)
                if name=='catalogue':
                    columns=[f['name'] for f in result.get('payload',{}).get('columns',[])]
                    absent=[c for c in (intent.get('group_by'),intent.get('sum_column')) if c and c not in columns]
                    if absent:fallback='필요 컬럼 부재: '+', '.join(absent)+'; 해당 분석 중단 후 지역별 등록 현황으로 제한'
                    if self.comparison_policy=='alternative' and intent['intent']=='compare' and (len(allowed)<2 or intent.get('missing_versions')):
                        fallback='요청한 비교 제공판의 실제 입력 없음; 현재 파일의 지역별 등록 현황만 제공'
                elif name=='compare' and (status!='OK' or result.get('decision')!='ALLOWED'):
                    contract['comparison_evidence']=deepcopy(record['restriction'])
                    if self.comparison_policy=='limit_only':return stop('LIMITED','검증된 비교 제한 근거만 제공; 대안 집계는 계획하지 않음')
                    fallback='실제 비교 검사 결과 '+result.get('decision',status)+'; 합산·격차 없이 첫 자료의 지역별 등록 현황만 제공'
                elif name=='capability_check':
                    fallback='수요·시설 처리용량 근거 부재 확인; 시설 부족 확정 거절 후 등록 현황만 제공'
                elif status not in {'OK','PARTIAL','NO_DATA'}:
                    return stop('BLOCKED','도구 실패 '+status+'; 확인되지 않은 숫자를 생성하지 않음')
                if fallback and name in {'catalogue','compare','capability_check'}:
                    if contract['alternative'] is None:
                        contract['alternative']={'state':'PENDING','source_id':primary.source_id,'source_hash':primary.dataset.sha256,
                            'region':intent.get('region'),'group_by':primary.dataset.metadata.region_column,'sum_column':None}
                    trace['events'].append({'step':step,'type':'replan','reason':fallback})
                if status=='PARTIAL':trace['limitations'].append('일부 합계는 결측·오류로 null이며 완전 합계가 아님')
            raise AgentError('STEP_LIMIT')
        except AgentError as exc:
            return stop(exc.code,'안전 제한 또는 검증 중단: '+exc.code)
        except Exception:
            return stop('PROVIDER_OR_RUNTIME_ERROR','내부 예외로 중단; 예외 원문·비밀정보를 출력하지 않음')
