"""완료 계약. 모델의 선언 대신 Runtime 실행 기록을 교차 검증한다.

실제 완료 검사는 항상 신뢰된 Registry로 원본을 재계산한다. 명시적 구조 검사는
완료 판정에 사용하지 않는다. Runtime은 자신이 보유한 Registry를 전달한다.
"""
from copy import deepcopy
from dataclasses import dataclass
import re
from .contracts import AgentError, validate
from .validation import digest, result_facts, verify_claims, CLAIM_PATHS

VERSION = 'completion-v2'
SUCCESS = {'COMPLETED', 'LIMITED', 'UNSUPPORTED'}

def receipt_for(name, result, result_id, step, call_id, focus=None):
    if 'result_sha256' not in result:
        return None
    return {'tool': name, 'status': result['status'], 'result_sha256': result['result_sha256'],
            'result_id': result_id, 'source_rows': deepcopy(result['source_rows']),
            'conditions': deepcopy(result.get('conditions', {})),
            'denominator_records': result['denominator_records'], 'unit': result['unit'],
            'facts': result_facts(name, result, focus), 'step': step, 'call_id': call_id}


def claim_values(result):
    values = {}
    for path in CLAIM_PATHS:
        v = result
        try:
            for key in path.split('.'): v = v[key]
            values[path] = deepcopy(v)
        except (KeyError, TypeError): pass
    return values


def compare_restriction(result):
    """status와 decision은 서로 다른 축이다. OK/CONDITIONAL도 유효한 제한이다."""
    return ((result.get('status') == 'DATA_UNAVAILABLE' and result.get('decision') is None and bool(result.get('reason')))
            or (result.get('status') == 'NOT_COMPARABLE' and result.get('decision') == 'NOT_COMPARABLE'
                and bool(result.get('blockers')))
            or (result.get('status') == 'OK' and result.get('decision') == 'CONDITIONAL'
                and bool(result.get('conditions'))))


def restriction_for(name, args, result, step, call_id):
    if name != 'compare' or not compare_restriction(result): return None
    return {'validated': True, 'status': result['status'], 'decision': result.get('decision'),
            'result_sha256': digest(result), 'source_ids': [args['source_id'], args['other_source_id']],
            'step': step, 'call_id': call_id,
            'basis':{'reason':result.get('reason'),'blockers':deepcopy(result.get('blockers',[])),
                     'conditions':deepcopy(result.get('conditions',[]))}}


def restriction_valid(evidence):
    if type(evidence) is not dict:return False
    try:
        basis=evidence['basis'];ids=evidence['source_ids']
        return (evidence['validated'] is True and type(evidence['step']) is int and evidence['step']>=0
            and type(evidence['call_id']) is str and bool(evidence['call_id'].strip())
            and type(ids) is list and len(ids)==2 and len(set(ids))==2
            and all(type(v) is str and bool(v.strip()) for v in ids)
            and type(evidence['result_sha256']) is str and bool(re.fullmatch('[0-9a-f]{64}',evidence['result_sha256']))
            and type(basis) is dict and set(basis)=={'reason','blockers','conditions'}
            and all(type(basis[k]) is list and all(type(v) is str and bool(v.strip()) for v in basis[k]) for k in ('blockers','conditions'))
            and (basis['reason'] is None or (type(basis['reason']) is str and bool(basis['reason'].strip())))
            and compare_restriction({'status':evidence['status'],'decision':evidence['decision'],**basis}))
    except (KeyError,TypeError,ValueError):return False


def _require(condition):
    if not condition: raise AgentError('COMPLETION_EVIDENCE_INVALID')


def _validate(trace, registry):
    from .tools import SCHEMAS
    e = trace['execution_evidence']; intent = trace['interpretation']
    _require(e['version'] == VERSION and type(e['execution_id']) is str and len(e['execution_id']) == 32)
    _require(e['question'] == trace['question'] and e['interpretation'] == intent
             and e['selected_data'] == trace['selected_data'])
    status = trace['status']; _require(status in SUCCESS)
    calls = e['calls']; plan = trace['plan']; finish = e['finish']
    if status == 'UNSUPPORTED':
        _require(intent['intent'] == 'unsupported' and not calls and not plan and finish is None
                 and not trace['results'] and not trace['final_facts'] and bool(intent['reason']))
        if registry is not None:
            from .interpreter import interpret
            _require(interpret(trace['question'], registry) == intent)
        return
    _require(intent['intent'] not in {'blocked','unsupported','clarify'})
    _require([p['step'] for p in plan] == list(range(len(plan))))
    _require(len({p['call_id'] for p in plan}) == len(plan))
    _require(trace['tool_attempts'] == sum(p['tool']!='finish' for p in plan))
    _require(calls and calls[0]['tool'] == 'catalogue' and calls[0]['status'] == 'OK')
    allowed = set(intent['source_ids']); selected = {d['source_id']:d for d in e['selected_data']}
    _require(set(selected) == allowed and selected[intent['source_ids'][0]]['available'] is True)
    if registry is not None:
        if not allowed<=set(registry.entries):raise AgentError('UNKNOWN_SOURCE')
        from .interpreter import interpret
        _require(interpret(trace['question'], registry) == intent)
        _require([d for d in registry.descriptors() if d['source_id'] in allowed] == e['selected_data'])
    receipts = []; sources = []; call_ids = set(); steps = set(); verified = []; last_facts = []
    catalogue = calls[0]
    for call in calls:
        name, args, step, cid = call['tool'], call['arguments'], call['step'], call['call_id']
        _require(name in SCHEMAS and name != 'finish' and type(step) is int and 0 <= step < len(plan))
        _require(step not in steps and (not steps or step > max(steps)))
        _require(type(cid) is str and bool(cid.strip()) and cid not in call_ids)
        steps.add(step);call_ids.add(cid)
        p = plan[step]
        _require(p['step'] == step and p['tool'] == name and p['arguments'] == args and p['call_id'] == cid)
        validate(args, SCHEMAS[name])
        _require(all(args[k] in allowed for k in ('source_id','other_source_id') if k in args))
        if name in {'aggregate','query','quality'}: _require(args.get('region') == intent.get('region'))
        if name == 'compare':
            _require(len(intent['source_ids']) >= 2 and args['source_id'] == intent['source_ids'][0]
                     and args['other_source_id'] == intent['source_ids'][1])
        _require(any(v.get('step') == step and v.get('tool') == name and v.get('status') == call['status']
                     and v.get('call_id') == cid for v in trace['events']))
        receipt = call['receipt']
        if registry is not None:
            from .tools import Dispatcher
            result = Dispatcher(registry).execute(name, args, allowed, intent.get('region'))
            _require(digest(result) == call['result_digest'])
            _require(claim_values(result) == call['claim_values'])
            _require(restriction_for(name,args,result,step,cid) == call['restriction'])
            expected_id = digest({'execution':e['execution_id'],'index':len(receipts),
                                  'hash':result.get('result_sha256'),'call_id':cid})[:32]
            _require(receipt_for(name,result,expected_id,step,cid,intent.get('quality_focus')) == receipt)
            expected_sources = result.get('sources') or [result.get('source')]
            _require([s for s in expected_sources if s] == call['sources'])
        if receipt is not None:
            _require(receipt['tool'] == name and receipt['status'] == call['status']
                     and receipt['step'] == step and receipt['call_id'] == cid)
            rid = digest({'execution':e['execution_id'],'index':len(receipts),'hash':receipt['result_sha256'],'call_id':cid})[:32]
            _require(receipt['result_id'] == rid)
            rows = receipt['source_rows']
            _require(type(rows) is list and all(type(r['source_record_ordinal']) is int and r['source_record_ordinal'] > 0 for r in rows))
            _require(len({(r['source_id'],r['raw_sha256'],r['source_record_ordinal']) for r in rows}) == len(rows))
            if name in {'catalogue','aggregate','query','quality'}:
                _require(receipt['denominator_records'] == len(rows) and receipt['unit'] == 'source_record')
                _require(all(r['source_id'] == args['source_id'] for r in rows))
                cat_rows = catalogue['receipt']['source_rows']
                if name != 'catalogue': _require(all(r in cat_rows for r in rows))
            receipts.append(receipt)
            payload={path.split('.')[1]:value for path,value in call['claim_values'].items()}
            verified.append({'payload':payload,'execution_result_id':rid})
            if receipt['facts']: last_facts = receipt['facts']
        for source in call['sources']:
            if source not in sources: sources.append(source)
    _require(receipts == trace['results'] and sources == trace['sources'])
    c = trace['comparison_contract']; alt = c['alternative']; ce = c['comparison_evidence']
    _require(c['policy'] in {'alternative','limit_only'} and c['policy'] == e['comparison_policy'])
    for event in trace['events']:
        if 'tool' not in event:continue
        step=event['step'];p=plan[step]
        _require(event['tool']==p['tool'] and event['call_id']==p['call_id'])
        if step not in steps:
            _require(any(v.get('type')=='replan' and v.get('step')==step and v.get('retry') for v in trace['events']))
    compare_calls = [v for v in calls if v['tool'] == 'compare']
    if compare_calls:
        _require(ce == compare_calls[-1]['restriction'])
        if ce is not None:_require(restriction_valid(ce))
    else: _require(ce is None)
    if alt is None and status == 'LIMITED':
        _require(intent['intent'] == 'compare' and c['policy'] == 'limit_only' and restriction_valid(ce))
        _require(calls[-1]['tool'] == 'compare' and not trace['final_facts'] and finish is None)
        _require(all(v['tool'] in {'catalogue','compare'} for v in calls))
        _require(not any(p['tool'] in {'aggregate','quality','query','finish'} for p in plan))
        _require(not any(v.get('type') == 'replan' for v in trace['events']))
        return
    _require(finish is not None and plan[-1]['tool'] == 'finish' and finish['step'] == len(plan)-1)
    _require(finish['call_id'] == plan[-1]['call_id'] and finish['call_id'] not in call_ids)
    validate(plan[-1]['arguments'], SCHEMAS['finish'])
    claims = plan[-1]['arguments']['claims']
    verify_claims(claims, verified)
    _require(finish['claims'] == claims and trace['final_facts'] == last_facts)
    ref = finish['reference']
    _require(type(ref) is dict and ref['result_index'] == len(receipts)-1)
    _require(ref['result_id'] == receipts[-1]['result_id'])
    allowed_paths = {'aggregate': {'payload.record_count', 'payload.aggregate_value'},
                     'query': {'payload.matched_records'},
                     'quality': {'payload.exact_duplicate_excess_records'},
                     'compare': {'payload.semantic_comparability'}}.get(receipts[-1]['tool'], set())
    _require(ref['path'] in allowed_paths)
    verify_claims([ref], verified)
    if claims:
        _require(any(v['result_index'] == ref['result_index'] and v['path'] == ref['path']
                     and v['value'] == ref['value'] and v.get('result_id',ref['result_id']) == ref['result_id'] for v in claims))
    if alt is not None:
        _require(status == 'LIMITED' and alt['state'] == 'COMPLETED' and alt['finish_reference_verified'] is True)
        receipt = receipts[-1]; acall = next(v for v in calls if v['call_id'] == receipt['call_id'])
        _require(receipt['tool'] == 'aggregate' and alt['result_index'] == len(receipts)-1
                 and alt['result_id'] == receipt['result_id'] and alt['result_sha256'] == receipt['result_sha256'])
        _require(ref['path'] == 'payload.record_count' and any(v == ref for v in claims))
        _require(alt['source_id'] == intent['source_ids'][0] and alt['region'] == intent.get('region')
                 and alt['sum_column'] is None and acall['arguments'].get('sum_column') is None)
        _require(acall['arguments']['source_id'] == alt['source_id']
                 and acall['arguments'].get('group_by') == alt['group_by'])
        _require(receipt['conditions'] == {'region':alt['region'],'group_by':alt['group_by'],'sum_column':None})
        primary_source = next(s for s in sources if s['source_id'] == alt['source_id'])
        _require(primary_source['raw_sha256'] == alt['source_hash'])
        _require(all(r['raw_sha256'] == alt['source_hash'] for r in receipt['source_rows']))
        total = next(f['value'] for f in receipt['facts'] if f['label'] == '등록 행 수')
        groups = [f['value'] for f in receipt['facts'] if f['label'] == '그룹 등록 행 수']
        _require(type(total) is int and total == receipt['denominator_records'] == ref['value']
                 and sum(groups) == total)
        replans = [v for v in trace['events'] if v.get('type') == 'replan']
        _require(replans and replans[0]['step'] < receipt['step'])
        if intent['intent'] == 'compare':
            # 비교 도구를 실행했다고 주장했다면 그 근거를 생략할 수 없다.
            _require(ce is not None or (not compare_calls and
                     (intent.get('missing_versions') or len(allowed)<2)))
    else:
        _require(status == 'COMPLETED')
        expected_tool={'aggregate':'aggregate','query':'query','quality':'quality','compare':'compare'}.get(intent['intent'])
        _require(calls[-1]['tool'] == expected_tool)
        if expected_tool == 'aggregate':
            args=calls[-1]['arguments'];binding=intent['metric_resolution']
            _require(args['source_id']==intent['source_ids'][0] and args.get('group_by')==intent.get('group_by')
                     and args.get('sum_column')==intent.get('sum_column')
                     and binding['metric_supported'] is True and binding['dataset_id']==args['source_id']
                     and binding['source_column']==args.get('sum_column'))
            _require(next(s['raw_sha256'] for s in sources if s['source_id']==args['source_id'])==binding['source_hash'])
        if compare_calls: _require(ce is None and calls[-1]['tool'] == 'compare')


@dataclass(frozen=True)
class CompletionDecision:
    valid: bool
    code: str
    terminal_status: str | None
    evidence_verified: bool


def validate_completion(trace, registry=None):
    """실제 완료 판정은 언제나 신뢰된 Registry의 원본 재계산을 요구한다."""
    from .registry_trust import trusted_registry
    status=trace.get('status') if type(trace) is dict else None
    try:r=trusted_registry(registry)
    except Exception:return CompletionDecision(False,'REGISTRY_ERROR',status,False)
    if type(status) is not str:return CompletionDecision(False,'INSUFFICIENT_EVIDENCE',None,False)
    if status not in SUCCESS:return CompletionDecision(False,'INCOMPLETE_EXECUTION',status,False)
    try:
        _validate(trace,r)
        return CompletionDecision(True,'VALID_'+status,status,True)
    except AgentError as exc:
        code='UNKNOWN_SOURCE' if exc.code=='UNKNOWN_SOURCE' else 'TAMPERED_EVIDENCE'
        return CompletionDecision(False,code,status,False)
    except (KeyError,IndexError):return CompletionDecision(False,'INSUFFICIENT_EVIDENCE',status,False)
    except Exception:return CompletionDecision(False,'TAMPERED_EVIDENCE',status,False)


def completion_valid(trace, registry=None):
    return validate_completion(trace,registry).valid


def inspect_completion_structure(trace):
    """명시적 구조 검사. schema_valid는 실제 완료나 source 인증을 의미하지 않는다."""
    try:
        _validate(trace,None)
        return {'schema_valid':True,'completion_verified':False,'scope':'STRUCTURE_ONLY'}
    except Exception:
        return {'schema_valid':False,'completion_verified':False,'scope':'STRUCTURE_ONLY'}
