"""도구 결과를 원본 등록 행·독립 직접 계산과 대조하고 주장 경로를 제한한다."""
from collections import Counter,defaultdict
from decimal import Decimal,InvalidOperation
import hashlib,json
from .contracts import AgentError


def digest(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()


def semantic_digest(value):
    """계산 재현 지문. 실행별 참조 nonce/증거 지문만 제외하고 실제 데이터는 보존한다."""
    def stable(item):
        if type(item) is dict:
            transient=set()
            if 'execution_id' in item and 'version' in item:transient.add('execution_id')
            if 'call_id' in item and 'step' in item:transient.add('call_id')
            if ({'result_index','path','value'}<=item.keys() or {'tool','result_sha256'}<=item.keys()
                or {'state','source_id','group_by'}<=item.keys()):transient.add('result_id')
            if {'provider_kind','plan','results'}<=item.keys():transient.update(('trace_sha256','execution_evidence_sha256'))
            return {k:stable(v) for k,v in item.items() if k not in transient}
        if type(item) is list:return [stable(v) for v in item]
        return item
    return digest(stable(value))


def verify_result(name,args,result,registry):
    from .tools import Dispatcher, SCHEMAS
    from .contracts import validate
    if name not in SCHEMAS or name == 'finish':
        raise AgentError('INVALID_TOOL_RESULT')
    validate(args,SCHEMAS[name])
    if type(result) is not dict or type(result.get('status')) is not str:
        raise AgentError('INVALID_TOOL_RESULT')
    try:
        sources={args[k] for k in ('source_id','other_source_id') if k in args}
        expected=Dispatcher(registry).execute(name,args,sources,args.get('region'))
        # 신뢰되지 않은 응답의 지문을 인증으로 취급하지 않는다. 전체 계약을 대조한다.
        if digest(result)!=digest(expected):
            raise AgentError('RESULT_VALIDATION_FAILED')
    except AgentError:
        raise
    except Exception:
        raise AgentError('RESULT_VALIDATION_FAILED') from None


CLAIM_PATHS={'payload.record_count','payload.matched_records','payload.row_count',
             'payload.aggregate_value',
             'payload.exact_duplicate_excess_records','payload.structural_identity','payload.semantic_comparability'}

def verify_claims(claims,results):
    for claim in claims:
        if claim['path'] not in CLAIM_PATHS or claim['result_index']>=len(results):raise AgentError('UNSUPPORTED_CLAIM')
        value=results[claim['result_index']]
        if 'result_id' in claim and claim['result_id']!=value.get('execution_result_id'):raise AgentError('UNSUPPORTED_CLAIM')
        try:
            for key in claim['path'].split('.'):value=value[key]
        except (KeyError,TypeError):raise AgentError('UNSUPPORTED_CLAIM') from None
        if type(value) is not type(claim['value']) or value!=claim['value']:raise AgentError('UNSUPPORTED_CLAIM')


def completion_registry(trace=None,registry=None):
    """호환 함수. Trace를 무시하고 신뢰된 호출자 Registry만 반환한다. None 완화 없음."""
    from .registry_trust import trusted_registry
    return trusted_registry(registry)


def comparison_completion_valid(trace,require_alternative=False,registry=None):
    from .completion import validate_completion
    decision=validate_completion(trace,registry)
    if not decision.valid or trace['interpretation']['intent']!='compare':return False
    if decision.terminal_status not in {'COMPLETED','LIMITED'}:return False
    if require_alternative and not trace['comparison_contract']['alternative']:return False
    return True


def result_facts(name,result,focus=None):
    p=result.get('payload',{});facts=[]
    if name=='aggregate':
        facts.append({'label':'등록 행 수','value':p['record_count'],'unit':'source_record'})
        for g in p['groups']:
            facts.append({'label':'그룹 등록 행 수','group':g['value'],'value':g['record_count'],'unit':'source_record'})
            if 'sum' in g:facts.append({'label':'수량 기록 합계','group':g['value'],'value':g['sum'],'unit':g['sum_unit']})
    elif name=='query':facts=[{'label':'필터 일치 등록 행 수','value':p['matched_records'],'unit':'source_record'},
                            {'label':'페이지 반환 행 수','value':p['returned_records'],'unit':'source_record'}]
    elif name=='quality':
        blank=p['fields'].get('단지 명',{}).get('states',{}).get('blank',{}).get('count')
        facts=[{'label':label,'value':value,'unit':unit} for label,value,unit in [
            ('단지명 빈칸',blank,'source_record'),('완전 중복 초과',p['exact_duplicate_excess_records'],'source_record'),
            ('원문 식별키 중복 의심',len(p['suspected_identity_groups']),'group'),
            ('공백 정규화 후보',len(p['whitespace_identity_groups']),'group')]]
    if name=='quality' and focus=='coordinates':
        states=p['coordinate_states']
        bad=[ref for state,entry in states.items() if state!='range_candidate' for ref in entry['source_rows']]
        facts=[{'label':'좌표 검토 필요 행 수','value':len(bad),'unit':'source_record',
                'source_rows':bad,'map_usable':False,
                'limitation':'범위 검사만 수행. CRS·정확도 미검증으로 지도 사용 승인 없음'}]
    return facts
