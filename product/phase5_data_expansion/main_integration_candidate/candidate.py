"""Phase5-M 격리 후보. 네트워크/운영 Registry 변경 없이 고정 DATA 검증기를 소비한다."""
from pathlib import Path
import copy, csv, hashlib, importlib.util, io, json, re, sys, uuid, threading
BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
sys.path.insert(0, str(ROOT))
DATA = ROOT / 'phase5_data_expansion/limited_scope_readiness'

def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False)

def require(ok, code):
    if not ok:
        raise ValueError(code)

def strict_equal(a, b):
    return canonical(a) == canonical(b)

# 이 상수는 최초 후보 구현 때 실제 감사 대상 코드에서 고정한다.
ANCHORS = {'scripts/metrics.py': 'bc79bf40d26cb8998bdf17712481291537e1ec227cba1b649000436938518cc0', 'scripts/integrity.py': '4326f43305392372c12d928ff51ebbdc99fb3f9bc7d8cae947a90e80a7c51a7b', 'scripts/TRUSTED_CONTRACT.json': '4b9cb193b4cf9d12fe6cb8409ebc418bdbe6e9a72a3a2e616fa912e3fa13c4b8'}

def load_data():
    for name, expected in ANCHORS.items():
        require(hashlib.sha256((DATA / name).read_bytes()).hexdigest() == expected, 'DATA_CODE_ANCHOR_MISMATCH')
    def module(name, path):
        spec = importlib.util.spec_from_file_location(name, path)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        return m
    integ = module('_ecojeju_candidate_integrity', DATA / 'scripts/integrity.py')
    metric = module('_ecojeju_candidate_metrics', DATA / 'scripts/metrics.py')
    return metric, integ

METRICS, INTEGRITY = load_data()
DATA_LOCK = threading.RLock()

def audited_unlocked(function, *args):
    # 감사된 DATA 내부의 로컬 import를 고정 모듈에 연결한다. 외부 import 경로를 노출하지 않는다.
    prior = sys.modules.get('integrity')
    sys.modules['integrity'] = INTEGRITY
    try:
        return function(*args)
    finally:
        if prior is None:
            sys.modules.pop('integrity', None)
        else:
            sys.modules['integrity'] = prior

def audited(function, *args):
    with DATA_LOCK:
        return audited_unlocked(function, *args)

class Registry:
    def __init__(self):
        load_data()  # 코드/고정 계약의 현재 바이트도 확인
        audited(METRICS.validate_inputs)
        self.specs = {s['metric_id']: copy.deepcopy(s) for s in INTEGRITY.contract()['whitelist']['metrics']}
        require(set(self.specs) == METRICS.ALLOWED, 'WHITELIST_MISMATCH')
        self.sources = {r['source_id']: copy.deepcopy(r) for s in self.specs.values() for r in s['source_refs']}
    def check(self):
        load_data()
        trusted = {s['metric_id']:s for s in INTEGRITY.contract()['whitelist']['metrics']}
        sources = {r['source_id']:r for spec in trusted.values() for r in spec['source_refs']}
        require(strict_equal(self.specs, trusted) and strict_equal(self.sources, sources), 'REGISTRY_INTEGRITY_MISMATCH')
    def spec(self, metric):
        self.check()
        require(type(metric) is str and metric in self.specs, 'METRIC_NOT_ALLOWLISTED')
        return copy.deepcopy(self.specs[metric])
    def catalogue(self):
        self.check()
        audited(METRICS.validate_inputs)
        return {'metrics': copy.deepcopy(self.specs), 'sources': copy.deepcopy(self.sources),
                'MAIN_INTEGRATION_READY': False, 'PRODUCTION_INTEGRATION_PENDING': True,
                'contract_sha256': INTEGRITY.CONTRACT_SHA256}
    def source_ids(self, metric):
        return [r['source_id'] for r in self.spec(metric)['source_refs']]

class Adapter:
    def __init__(self, registry):
        self.registry = registry
    def evaluate(self, args):
        require(type(args) is dict and set(args) == {'metric_id', 'source_ids'}, 'TOOL_SCHEMA_MISMATCH')
        mid = args['metric_id']
        require(type(args['source_ids']) is list and strict_equal(args['source_ids'], self.registry.source_ids(mid)), 'SOURCE_BINDING_MISMATCH')
        result = audited(METRICS.evaluate, mid)
        self.verify(args, result)
        return result
    def verify(self, args, result):
        require(type(args) is dict and set(args) == {'metric_id','source_ids'} and type(args['source_ids']) is list, 'TOOL_SCHEMA_MISMATCH')
        spec = self.registry.spec(args['metric_id'])
        require(type(result) is dict and result.get('metric_id') == args['metric_id'], 'REQUEST_METRIC_BINDING_MISMATCH')
        expected = [r['source_id'] for r in spec['source_refs']]
        require(strict_equal(args['source_ids'], expected), 'SOURCE_BINDING_MISMATCH')
        require(strict_equal([r['source_id'] for r in result.get('source_refs', [])], expected), 'SOURCE_BINDING_MISMATCH')
        # JSON 자료형까지 비교하여 True==1 우회도 거부. DATA 전체 재계산 검증을 유지한다.
        actual = audited(METRICS.evaluate, args['metric_id'])
        require(strict_equal(result, actual), 'RESULT_INTEGRITY_MISMATCH')
        audited(METRICS.verify_result, result)
        return True
    def row_refs(self, mid):
        refs = []
        datasets = METRICS.datasets()
        INTEGRITY.validate_records(datasets)
        for source in self.registry.spec(mid)['source_refs']:
            ident = source.get('dataset_id', 'EXISTING')
            label = {'15056472':'A', '15109194':'B', '3033254':'C'}.get(ident)
            if label:
                for row in datasets[label]:
                    ordinal = row['source'].get('source_record', row['source'].get('source_row'))
                    require(type(ordinal) is int and ordinal > 0, 'ROW_ID_TYPE_INVALID')
                    refs.append({'source_id':source['source_id'], 'source':copy.deepcopy(row['source']),
                                 'quality_flags':copy.deepcopy(row['quality_flags']),
                                 'region_status':row.get('region_audit', {}).get('mapping_status'),
                                 'crs_status':row.get('coordinate_audit', {}).get('crs_status', 'COORDINATE_NOT_AVAILABLE'),
                                 'date_status':row.get('date_audit', {}).get('semantic_order_status', 'SOURCE_REFERENCE_ONLY'),
                                 'boundary_status':row.get('region_audit', {}).get('boundary_status', row.get('boundary_status'))})
            else:
                raw, entries, _, _ = INTEGRITY.bundle()
                refs.extend({'source_id':source['source_id'], 'source':{'file':entries['EXISTING'][0]['path'],
                             'sha256':entries['EXISTING'][0]['sha256'], 'source_row':i}, 'quality_flags':[]}
                            for i in range(1, len(raw['EXISTING'])+1))
        return refs

# 임의 코드·경로·SQL·필터를 받지 않는 닫힌 입력 Schema.
TOOL_SCHEMAS = {
    'catalogue': {'type':'object', 'properties':{}, 'additionalProperties':False},
    'evaluate': {'type':'object','required':['metric_id','source_ids'],
                 'properties':{'metric_id':{'enum':sorted(METRICS.ALLOWED)},'source_ids':{'type':'array','items':{'type':'string'}}},'additionalProperties':False},
    'production': {'type':'object','required':['question'],'properties':{'question':{'type':'string'}},'additionalProperties':False},
    'finish': {'type':'object','required':['result_id'],'properties':{'result_id':{'type':'string'}},'additionalProperties':False},
}

from query_contract import extract_intent, select_plan, verify_plan, verify_execution, answer


def interpret(question, registry=None):
    registry = registry or Registry()
    return select_plan(extract_intent(question, registry), registry)

class MockProvider:
    """실제 중간 catalogue/검증 결과에 따라 도구를 선택하는 오프라인 규칙 Mock."""
    def next(self, context):
        if not context['calls']:
            return {'name':'catalogue','args':{}}
        plan = context['plan']
        if len(context['calls']) == 1:
            if plan['kind'] == 'metric':
                mid = plan['metric_id']
                require(mid in context['catalogue']['metrics'], 'CATALOGUE_METRIC_MISSING')
                return {'name':'evaluate','args':{'metric_id':mid,'source_ids':[r['source_id'] for r in context['catalogue']['metrics'][mid]['source_refs']]}}
            return {'name':'production','args':{'question':plan['execution_question']}}
        return {'name':'finish','args':{'result_id':context['results'][-1]['result_id']}}

class ScriptedProvider:
    """허용 도구 경계에 대한 공격/장애 테스트 전용."""
    def __init__(self, actions): self.actions = iter(copy.deepcopy(actions))
    def next(self, context): return next(self.actions)

class Runtime:
    def __init__(self, registry=None, provider=None, max_steps=6):
        self.registry = registry or Registry()
        self.adapter = Adapter(self.registry)
        self.provider = provider or MockProvider()
        require(type(max_steps) is int and 1 <= max_steps <= 6, 'STEP_LIMIT_INVALID')
        self.max_steps = max_steps
        self._issued = {}
        self._contexts = {}
    def run(self, question, *, previous=None):
        from phase3p.service import redact
        question = redact(question) if type(question) is str else question
        context=None
        if previous is not None:
            prior_runtime,prior_trace=previous
            require(isinstance(prior_runtime,Runtime) and prior_runtime.validate(prior_trace)['valid'], 'CONVERSATION_EVIDENCE_INVALID')
            prior_intent=prior_trace['query_intent'];prior_plan=prior_trace['plan']
            require(prior_trace['status']=='LIMITED' and prior_plan.get('metric_id')=='SOURCE_PARALLEL', 'CONVERSATION_SCOPE_INVALID')
            require(prior_plan['binding']['source_ids']==self.registry.source_ids('SOURCE_PARALLEL'), 'CONVERSATION_SOURCE_VERSION_MISMATCH')
            context={'run_id':prior_trace['run_id'],'cities':copy.deepcopy(prior_intent['requested_geography']['cities']),
                     'family':prior_intent['requested_source_or_facility_type'][0],
                     'source_ids':copy.deepcopy(prior_plan['binding']['source_ids']),
                     'question_sha256':hashlib.sha256(prior_trace['question'].encode()).hexdigest()}
        intent = extract_intent(question, self.registry, context=context)
        plan = select_plan(intent, self.registry)
        verify_plan(intent, plan, self.registry)
        run_id = uuid.uuid4().hex
        self._contexts[run_id]=copy.deepcopy(context)
        trace = {'run_id':run_id, 'question':question, 'query_intent':intent, 'plan':plan, 'calls':[], 'results':[],
                  'status':'RUNNING', 'limitations':[], 'mode':getattr(self.provider,'kind','OFFLINE_MOCK_REAL_ENGINE'),
                 'PRODUCTION_INTEGRATION_PENDING':True, 'independent_review':'PENDING_REVIEW'}
        if plan['kind'] == 'reject':
            trace.update(status='UNSUPPORTED', limitations=[plan['reason']], finish=None, alternatives=[spec['title'] for spec in self.registry.specs.values()])
        else:
            try:
                catalogue = None
                for step in range(self.max_steps):
                    action = self.provider.next(copy.deepcopy({**trace, 'catalogue':catalogue}))
                    require(type(action) is dict and set(action) <= {'name','args','call_id'} and {'name','args'} <= set(action), 'ACTION_SCHEMA_MISMATCH')
                    name, args = action['name'], action['args']
                    require(name in TOOL_SCHEMAS, 'TOOL_NOT_ALLOWED')
                    require(type(args) is dict, 'TOOL_SCHEMA_MISMATCH')
                    call_id = action.get('call_id', uuid.uuid4().hex)
                    require(type(call_id) is str and 0 < len(call_id) <= 100 and call_id not in [c['call_id'] for c in trace['calls']], 'CALL_ID_INVALID')
                    require(name == 'catalogue' or catalogue is not None, 'CATALOGUE_REQUIRED')
                    trace['calls'].append({'call_id':call_id,'name':name,'args':copy.deepcopy(args),'status':'STARTED'})
                    if name == 'finish':
                        require(set(args) == {'result_id'} and type(args['result_id']) is str, 'FINISH_SCHEMA_INVALID')
                        require(len(trace['results']) == 1 and trace['results'][0]['result_id'] == args['result_id'], 'FINISH_REFERENCE_INVALID')
                        result = trace['results'][0]
                        analysis_call = next(c for c in trace['calls'] if c['call_id'] == result['call_id'])
                        verify_execution(intent, plan, result, analysis_call, self.registry)
                        require(result['run_id'] == run_id, 'RUN_BINDING_MISMATCH')
                        trace['finish'] = {'result_id':args['result_id'], 'call_id':call_id}
                        trace['status'] = plan.get('status') or result['payload']['status']
                        if plan.get('reason'): trace['limitations'].append(plan['reason'])
                        trace['calls'][-1]['status'] = 'VERIFIED'
                        break
                    if name == 'catalogue':
                        require(args == {} and catalogue is None, 'CATALOGUE_SCHEMA_INVALID')
                        catalogue = self.registry.catalogue()
                        trace['catalogue'] = copy.deepcopy(catalogue)
                    elif name == 'evaluate':
                        require(plan['kind'] == 'metric' and args.get('metric_id') == plan['metric_id'], 'PLAN_METRIC_MISMATCH')
                        require(not trace['results'], 'DUPLICATE_ANALYSIS_BLOCKED')
                        payload = self.adapter.evaluate(args)
                        trace['results'].append({'run_id':run_id,'call_id':call_id,'result_id':uuid.uuid4().hex,
                                                 'payload':payload,'source_rows':self.adapter.row_refs(args['metric_id'])})
                    elif name == 'production':
                        require(plan['kind'] == 'production' and args == {'question':plan['execution_question']} and not trace['results'], 'PLAN_BINDING_MISMATCH')
                        from phase3p.service import run_analysis
                        payload = run_analysis(plan['execution_question'])
                        require(payload['status'] in ('COMPLETED','LIMITED','UNSUPPORTED'), 'PRODUCTION_ANALYSIS_FAILED')
                        trace['results'].append({'run_id':run_id,'call_id':call_id,'result_id':uuid.uuid4().hex,'payload':payload})
                    trace['calls'][-1]['status'] = 'VERIFIED'
                else:
                    raise ValueError('MAX_STEPS_EXCEEDED')
            except Exception as error:
                # 외부 Provider 예외 원문은 저장하지 않는다.
                from ecojeju_agent.contracts import AgentError
                code = str(error) if isinstance(error,(ValueError,AgentError)) and re.fullmatch('[A-Z_]+', str(error)) else 'TOOL_OR_PROVIDER_FAILURE'
                trace.update(status='BLOCKED', error_code=code, finish=None)
                if trace['calls'] and trace['calls'][-1]['status'] == 'STARTED':trace['calls'][-1]['status'] = 'FAILED'
        if trace['status'] in ('COMPLETED','LIMITED','UNSUPPORTED'):
            trace['answer'] = answer(intent, plan, trace['results'], trace['status'])
        frozen = canonical(trace)
        self._issued[run_id] = frozen
        if trace['status'] in ('COMPLETED','LIMITED','UNSUPPORTED') and not self.validate(trace)['valid']:
            trace.update(status='BLOCKED', error_code='COMPLETION_CONTRACT_REJECTED', finish=None)
            frozen = canonical(trace)
            self._issued[run_id] = frozen
        return json.loads(frozen)
    def validate(self, trace):
        """Runtime/Validator/Smoke 공통. 발급된 실행 사실 + 실제 재계산을 모두 요구."""
        try:
            self.registry.check()
            require(type(trace) is dict and self._issued.get(trace.get('run_id')) == canonical(trace), 'UNTRUSTED_EXECUTION_EVIDENCE')
            require(trace['status'] in ('COMPLETED','LIMITED','UNSUPPORTED'), 'EXECUTION_INCOMPLETE')
            original_intent = extract_intent(trace['question'], self.registry, context=self._contexts.get(trace['run_id']))
            require(strict_equal(trace['query_intent'], original_intent), 'QUERY_INTENT_MISMATCH')
            verify_plan(original_intent, trace['plan'], self.registry)
            require(strict_equal(trace['answer'], answer(original_intent, trace['plan'], trace['results'], trace['status'])), 'ANSWER_BINDING_MISMATCH')
            if trace['plan']['kind'] == 'reject':
                require(trace['status'] == 'UNSUPPORTED' and not trace['results'] and not trace['calls'], 'REJECTION_EVIDENCE_INVALID')
            else:
                require(strict_equal(trace['catalogue'], self.registry.catalogue()), 'REGISTRY_EVIDENCE_MISMATCH')
                require(trace['calls'][0]['name'] == 'catalogue' and trace['calls'][-1]['name'] == 'finish', 'CALL_SEQUENCE_INVALID')
                require(all(c['status'] == 'VERIFIED' for c in trace['calls']), 'TOOL_INCOMPLETE')
                result = trace['results'][0]
                analysis_call = next(c for c in trace['calls'] if c['call_id'] == result['call_id'])
                verify_execution(original_intent, trace['plan'], result, analysis_call, self.registry)
                require(result['result_id'] == trace['finish']['result_id'] and result['run_id'] == trace['run_id'], 'FINISH_REFERENCE_INVALID')
                if trace['plan']['kind'] == 'metric':
                    mid = trace['plan']['metric_id']
                    self.adapter.verify({'metric_id':mid,'source_ids':self.registry.source_ids(mid)}, result['payload'])
                    require(strict_equal(result['source_rows'], self.adapter.row_refs(mid)), 'ROW_EVIDENCE_MISMATCH')
                    require(trace['status'] == trace['plan']['status'], 'STATUS_MISMATCH')
                else:
                    from phase3p.service import load_context
                    from ecojeju_agent.completion import validate_completion
                    registry = load_context()[0]
                    require(validate_completion(result['payload']['agent_trace'], registry).valid, 'PRODUCTION_COMPLETION_INVALID')
            return {'valid':True, 'agent_status':trace['status'], 'code':'VERIFIED_EXECUTION'}
        except Exception:
            return {'valid':False, 'agent_status':trace.get('status') if isinstance(trace,dict) else None, 'code':'INVALID_EXECUTION_EVIDENCE'}
    smoke = validate

    def exports(self, trace):
        require(self.validate(trace)['valid'], 'EXPORT_UNVERIFIED_BLOCKED')
        if trace['plan']['kind'] == 'production':
            from phase3p.service import exports
            files = {name:body for name, (_,body) in exports(trace['results'][0]['payload']).items()}
            for name in ('plan.json','trace.json'):
                document = json.loads(files[name])
                document['candidate_query_intent'] = trace['query_intent']
                document['candidate_query_id'] = trace['run_id']
                document['candidate_answer'] = trace['answer']
                files[name] = canonical(document).encode()
            files['summary.md'] += ('\n\n원본 요청: '+trace['question']+'\n요청 계약: '+canonical(trace['query_intent'])+'\n검증 답변: '+canonical(trace['answer'])).encode()
            return files
        payload = trace['results'][0]['payload'] if trace['results'] else {'status':'UNSUPPORTED','reason':trace['limitations']}
        payload = {**payload, 'query_intent':trace['query_intent'], 'query_id':trace['run_id'], 'answer':trace['answer']}
        def safe(value):
            s = value if type(value) is str else canonical(value)
            return "'" + s if s.lstrip().startswith(('=', '+', '-', '@','\t','\r')) else s
        def as_csv(rows):
            out = io.StringIO(newline='')
            w = csv.writer(out)
            for row in rows:w.writerow([safe(v) for v in row])
            return ('\ufeff' + out.getvalue()).encode('utf-8')
        source_rows = trace['results'][0].get('source_rows', []) if trace['results'] else []
        quality_header = ['run_id','source_id','source_reference','quality_flags','status','reason','requested_metric','crs_status','date_status','region_status','boundary_status']
        quality_rows = [[trace['run_id'],r['source_id'],r['source'],r['quality_flags'],trace['status'],trace['answer'].get('reason'),
                         trace['query_intent']['requested_metric'],r.get('crs_status'),r.get('date_status'),r.get('region_status'),r.get('boundary_status')] for r in source_rows]
        if trace['status'] == 'UNSUPPORTED':
            quality_rows = [[trace['run_id'],'','',[],trace['status'],trace['answer']['reason'],trace['query_intent']['requested_metric'],'','','','']]
        result = {'result.csv':as_csv([['run_id','field','value'],*[[trace['run_id'],k,v] for k,v in payload.items()]]),
                  'quality.csv':as_csv([quality_header,*quality_rows]),
                  'plan.json':canonical({'run_id':trace['run_id'],'plan':trace['plan'],'query_intent':trace['query_intent']}).encode(),
                  'trace.json':canonical(trace).encode(),
                  'summary.md':('후보 분석 / '+trace['status']+'\n\n'+canonical(payload)+'\n\nPRODUCTION_INTEGRATION_PENDING\n').encode()}
        return result


def main():
    if len(sys.argv) != 2:
        raise SystemExit('사용법: python3 -B candidate.py "질문"')
    runtime = Runtime()
    trace = runtime.run(sys.argv[1])
    print(canonical({'trace':trace,'validation':runtime.validate(trace)}))

if __name__ == '__main__': main()
