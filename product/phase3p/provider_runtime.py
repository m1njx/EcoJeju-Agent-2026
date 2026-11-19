"""Provider 선택·Responses 프로토콜 브리지. 수치/출처 판정은 기존 Runtime에 남긴다."""
from copy import deepcopy
from decimal import Decimal
import json,os,uuid
from phase3p import service as legacy
from ecojeju_agent.providers import ResponsesProvider, LiveConfig, RuleProvider
from ecojeju_agent.contracts import AgentError

MODEL='gpt-5.6-luna'
MODES={'OFFLINE','MOCK_LIVE','LIVE'}
LABELS={'OFFLINE':'오프라인 · 규칙 기반 해석 + 실제 데이터 계산',
        'MOCK_LIVE':'Mock Live · Responses 프로토콜 모의 응답 · 외부 LLM 미사용',
        'LIVE':'Live AI Agent · OpenAI Responses 도구 선택 · 실제 검증 엔진'}

def selected_mode():
    mode=os.environ.get('ECOJEJU_AGENT_PROVIDER','OFFLINE').strip().upper()
    if mode not in MODES:raise legacy.UIError('INVALID_PROVIDER_MODE')
    return mode

def mode_label():
    return LABELS[selected_mode()]

class MockResponsesTransport:
    """유료 HTTP 대신 함수 호출 응답을 생성한다. 분석 값은 생성하지 않는다."""
    def __init__(self):self.calls=0;self.call_ids=[]
    def __call__(self,payload,timeout,key):
        self.calls+=1
        items = payload['input']
        context = json.loads(items[-1]['content'])
        if 'last' not in context:
            output = items[-2]
            previous_call = next((item for item in reversed(items[:-2])
                                  if item.get('type') == 'function_call'), None)
            if (output.get('type') != 'function_call_output' or previous_call is None
                    or output.get('call_id') != previous_call.get('call_id')):
                raise AgentError('PROVIDER_RESULT_LINK_ERROR')
            last = json.loads(output['output'])
            if not isinstance(last, dict) or last.get('tool') != previous_call.get('name'):
                raise AgentError('PROVIDER_RESULT_LINK_ERROR')
            context['last'] = last
        schemas=payload['tools']
        if context.get('runtime_protocol')=='multi-source/v1':
            if context['last'] is None:name,args='catalogue',{}
            elif context['last']['tool']=='catalogue':
                binding=context['query_binding']
                if binding['kind']=='metric':name,args='evaluate',{'metric_id':binding['metric_id'],'source_ids':binding['source_ids']}
                else:name,args='production',{'question':binding['execution_question']}
            else:name,args='finish',{'result_id':context['last']['finish_result_id']}
        else:
            decision=RuleProvider().propose(context,schemas,timeout)
            name,args=decision['tool'],decision['arguments']
            if len(schemas)==1 and schemas[0]['name']=='aggregate':
                # 실제 Provider가 제공한 제한된 대안 집계 계약을 사용한다.
                name='aggregate';args={k:v['enum'][0] for k,v in schemas[0]['parameters']['properties'].items() if 'enum' in v}
        call_id='mock-'+uuid.uuid4().hex;self.call_ids.append(call_id)
        return {'status':'completed','output':[{'type':'function_call','name':name,'arguments':json.dumps(args,ensure_ascii=False),'call_id':call_id,'status':'completed'}],
                'usage':{'input_tokens':100,'output_tokens':20,'total_tokens':120}}

class Provider(ResponsesProvider):
    linked_result_only = True

    def safe_audit(self):
        return {'selection':self.selection,'model':self.config.model,'provider_calls':self.calls,
                'usage_reports':self.usage_reports,'usage_totals':deepcopy(self.usage_totals),
                'reserved_cost_usd':str(self.reserved_cost),'reported_cost_estimate_usd':str(self.reported_cost_upper),
                'external_transport_configured':self.selection=='LIVE','diagnostics':self.safe_diagnostics()}

class CandidateBridge:
    def __init__(self,provider):
        self.provider=provider;self.kind=provider.kind;self.display_mode=provider.display_mode
    def safe_audit(self):return self.provider.safe_audit()
    def for_legacy(self):
        """동일한 승인·예산·호출 이력을 가진 Provider를 기존 수량 엔진에 전달한다."""
        return self.provider
    def next(self,context):
        # Runtime의 발급 결과/계획을 복사하여 최소 메타데이터만 전송한다. 행·주소·경로 제외.
        plan=context['plan']
        source_ids=[]
        if context.get('catalogue') and plan['kind']=='metric':
            source_ids=[r['source_id'] for r in context['catalogue']['metrics'][plan['metric_id']]['source_refs']]
        last=None
        if context['calls']:
            call=context['calls'][-1]
            last={'tool':call['name'],'arguments':deepcopy(call['args']),'status':call['status']}
            if call['name']=='catalogue':
                last['available_metrics']=[{'metric_id':mid,'source_ids':[r['source_id'] for r in spec['source_refs']]} for mid,spec in context['catalogue']['metrics'].items()]
            elif context['results']:
                result=context['results'][-1]
                payload=result['payload']
                last.update(finish_result_id=result['result_id'],result_status=plan.get('status') or payload.get('status'),
                            verified_result_digest=__import__('hashlib').sha256(json.dumps(payload,sort_keys=True,ensure_ascii=False).encode()).hexdigest())
                if 'value' in payload:
                    value=payload['value']
                    last['aggregate_result']={k:deepcopy(v) for k,v in value.items() if k not in ('rows','source_rows')}
                    if 'rows' in value:last['aggregate_result']['row_count']=len(value['rows'])
                else:last['aggregate_result']={'denominator_records':payload.get('denominator_records'),'facts':deepcopy(payload.get('facts',[]))[:3]}
        binding={'kind':plan['kind'],'metric_id':plan.get('metric_id'),'source_ids':source_ids,
                 'execution_question':plan.get('execution_question',context['question'])}
        safe_context={'runtime_protocol':'multi-source/v1','question':context['question'],
                      'query_binding':binding,'catalogue':[], 'last':last}
        schemas=[{'type':'function','name':'catalogue','description':'승인된 Catalogue 조회 선행','strict':True,'parameters':{'type':'object','properties':{},'additionalProperties':False}}]
        if context.get('catalogue'):
            if not context['results']:
                if plan['kind']=='metric':
                    schemas=[{'type':'function','name':'evaluate','description':'질문의 지표·Source를 선택. Runtime이 원래 의도와 재검증한다.','strict':True,
                              'parameters':{'type':'object','properties':{'metric_id':{'type':'string','enum':sorted(context['catalogue']['metrics'])},
                              'source_ids':{'type':'array','items':{'type':'string','enum':sorted(context['catalogue']['sources'])}}},'required':['metric_id','source_ids'],'additionalProperties':False}}]
                else:
                    schemas=[{'type':'function','name':'production','description':'기존 검증된 제주시 엔진 실행','strict':True,'parameters':{'type':'object','properties':{'question':{'type':'string','enum':[binding['execution_question']]}},'required':['question'],'additionalProperties':False}}]
            else:
                schemas=[{'type':'function','name':'finish','description':'연결된 도구 결과의 finish_result_id만 참조. 숫자를 작성하지 않는다.','strict':True,
                          'parameters':{'type':'object','properties':{'result_id':{'type':'string','enum':[context['results'][-1]['result_id']]}},'required':['result_id'],'additionalProperties':False}}]
        action=self.provider.propose(safe_context,schemas,10)
        return {'name':action['tool'],'args':action['arguments'],'call_id':self.provider.pending['call_id']}

def make_provider(question,multi,*,mode=None,transport=None):
    mode=mode or selected_mode()
    if mode=='OFFLINE':return None,None
    if mode not in MODES:raise legacy.UIError('INVALID_PROVIDER_MODE')
    scope=None;ledger=None;aid=None
    if mode=='LIVE':
        if transport is not None:raise legacy.UIError('LIVE_TRANSPORT_INJECTION_BLOCKED')
        from phase4p.evaluation import EvaluationLedger,EvaluationError
        path=os.environ.get('ECOJEJU_EVALUATION_LEDGER');aid=os.environ.get('ECOJEJU_EVALUATION_APPROVAL_ID')
        if not path or not aid:raise legacy.UIError('EVALUATION_APPROVAL_REQUIRED')
        ledger=EvaluationLedger(path);scope=ledger.peek(aid,legacy.redact(question),multi)
    config=LiveConfig(model=MODEL,live_approved=True,export_approved=True,max_calls=scope['max_calls'] if scope else 16,
                      max_output_tokens=scope['max_output_tokens'] if scope else 600,max_input_bytes=scope['max_input_bytes'] if scope else 20000,
                      max_total_tokens=scope['max_total_tokens'] if scope else 200000,max_input_tokens=22000,
                      max_cost_usd=Decimal(scope['budget_usd']) if scope else Decimal('0.20'),input_usd_per_million=Decimal('0.40'),output_usd_per_million=Decimal('2.40'),reasoning_effort='none')
    mock_transport=(transport or MockResponsesTransport()) if mode=='MOCK_LIVE' else None
    provider=Provider(config,transport=mock_transport,mock_key_supplier=(lambda:'mock-evaluation-only') if mode=='MOCK_LIVE' else None)
    provider.selection=mode;provider.display_mode=LABELS[mode];provider.kind='MOCK_LIVE_RESPONSES' if mode=='MOCK_LIVE' else 'LIVE_RESPONSES'
    lease=None
    if mode=='LIVE':
        from phase4p.evaluation import EvaluationTransport
        lease=EvaluationTransport(ledger,aid,scope,provider._http);provider.transport=lease
    return provider,lease

def run_selected(question,multi,*,mode=None,transport=None,context_result=None):
    if (mode or selected_mode())=='OFFLINE':
        if multi:
            from phase3p.multi_service import run_analysis
            return run_analysis(question,context_result=context_result)
        return legacy.run_analysis(question)
    provider=None;lease=None;success=False
    try:
        provider,lease=make_provider(question,multi,mode=mode,transport=transport)
        if multi:
            from phase3p.multi_service import run_analysis
            result=run_analysis(question,provider=CandidateBridge(provider),context_result=context_result)
        else:result=legacy.run_analysis(question,provider=provider)
        success=result['status'] in {'COMPLETED','LIMITED','UNSUPPORTED','NEEDS_CLARIFICATION'}
        if not success:raise legacy.UIError(result.get('agent_trace',{}).get('status','PROVIDER_EXECUTION_FAILED'))
        return result
    except legacy.UIError:raise
    except (AgentError,ValueError) as error:
        code=getattr(error,'code',str(error))
        import re
        raise legacy.UIError(code if re.fullmatch('[A-Z_]+',code) else 'PROVIDER_EXECUTION_FAILED') from None
    except Exception:raise legacy.UIError('PROVIDER_EXECUTION_FAILED') from None
    finally:
        if lease is not None:lease.finish(success)

def friendly_error(code):
    messages={'EVALUATION_APPROVAL_REQUIRED':'Live 실행 승인이 준비되지 않았습니다. 별도 평가 승인·한도를 설정해야 합니다.',
              'EVALUATION_APPROVAL_REPLAY':'이미 사용하거나 시작한 평가 승인입니다. 자동으로 재실행하지 않습니다.',
              'EVALUATION_SCOPE_MISMATCH':'질문 또는 데이터 모드가 평가 승인 범위와 다릅니다.',
              'MISSING_API_KEY':'Live 실행용 평가 API 키가 전달되지 않았습니다.',
              'PROVIDER_AUTH_ERROR':'평가 API 인증에 실패했습니다.',
              'PROVIDER_MODEL_UNAVAILABLE':'승인된 모델에 접근할 수 없습니다.',
              'PROVIDER_PERMISSION_ERROR':'평가 API 권한이 없습니다.',
              'PROVIDER_RATE_LIMIT':'API 사용량 제한으로 중단했습니다.',
              'PROVIDER_TIMEOUT':'API 응답 시간이 초과되어 중단했습니다.',
              'PROVIDER_TRANSPORT_ERROR':'API 네트워크 연결에 실패했습니다.',
              'PROVIDER_CALL_LIMIT':'승인된 호출 횟수에 도달했습니다.',
              'COST_LIMIT':'예약 비용 한도에 도달했습니다.',
              'PROVIDER_TOTAL_TOKEN_LIMIT':'누적 토큰 한도에 도달했습니다.'}
    return messages.get(code,'Provider 또는 도구 응답 검증에 실패해 중단했습니다. 오프라인 성공으로 대체하지 않습니다.')
