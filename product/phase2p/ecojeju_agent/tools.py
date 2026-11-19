"""허용 도구 레지스트리. 입력 검증·데이터 선택 경계·결정론적 엔진 연결."""
from copy import deepcopy
from dataclasses import dataclass,asdict
from ecojeju.engine import Dataset, EngineError, compare,fingerprint
from .contracts import AgentError, validate

STR={'type':'string','minLength':1,'maxLength':200}
NULL_STR={'type':['string','null'],'maxLength':200}

def obj(properties,required):
    return {'type':'object','properties':properties,'required':required,'additionalProperties':False}

SCHEMAS={
 'catalogue':obj({'source_id':STR},['source_id']),
 'query':obj({'source_id':STR,'region':NULL_STR,'limit':{'type':'integer','minimum':1,'maximum':200},
              'offset':{'type':'integer','minimum':0,'maximum':100000}},['source_id']),
 'aggregate':obj({'source_id':STR,'region':NULL_STR,'group_by':NULL_STR,'sum_column':NULL_STR},['source_id']),
 'quality':obj({'source_id':STR,'region':NULL_STR},['source_id']),
 'compare':obj({'source_id':STR,'other_source_id':STR},['source_id','other_source_id']),
 'capability_check':obj({'source_id':STR,'capability':{'type':'string','enum':['facility_sufficiency']}},['source_id','capability']),
 'finish':obj({'claims':{'type':'array','maxItems':20,'items':obj({
     'result_index':{'type':'integer','minimum':0,'maximum':20},'path':STR,
     'value':{'type':['string','integer','number','boolean','null'],'maxLength':200},
     'result_id':{'type':'string','minLength':32,'maxLength':32}},['result_index','path','value'])}},['claims'])}


def provider_schemas():
    return [{'type':'function','name':name,'description':{
        'catalogue':'데이터 실제 스키마·기준일·행 단위 확인','query':'원문 지역 필터로 등록 행 조회',
        'aggregate':'원문 레코드 집계·기록 수량 합계','quality':'결측·중복·좌표 품질 진단',
        'compare':'시점·정의·단위·지역 비교 가능성 검사; 결합 수치 계산 금지',
        'capability_check':'시설 부족 판단에 필요한 수요·용량 근거 존재 여부 검사',
        'finish':'검증된 도구 결과의 필드 참조만 제출; 임의 설명·숫자 생성 금지'}[name],
        'parameters':deepcopy(schema),'strict':False} for name,schema in SCHEMAS.items()]

@dataclass(frozen=True)
class Entry:
    source_id:str
    area:str
    version:str
    dataset:Dataset|None=None
    origin:str=''

class Registry:
    def __init__(self,entries):
        self.entries={e.source_id:e for e in entries}
        if len(self.entries)!=len(entries) or not self.entries:raise AgentError('INVALID_REGISTRY')
        for e in entries:
            if e.dataset and (e.dataset.metadata.source_id!=e.source_id or e.dataset.metadata.version!=e.version):
                raise AgentError('INVALID_REGISTRY')
        self._integrity = self._snapshot()
    def _snapshot(self):
        return fingerprint([{'key':key,'source_id':e.source_id,'area':e.area,'version':e.version,'origin':e.origin,
            'dataset':None if e.dataset is None else {'metadata':asdict(e.dataset.metadata),
                'headers':e.dataset.headers,'rows':[dict(r) for r in e.dataset.rows],
                'sha256':e.dataset.sha256,'size_bytes':e.dataset.size_bytes}}
            for key,e in self.entries.items()])
    def assert_integrity(self):
        if self._snapshot()!=self._integrity:raise AgentError('REGISTRY_ERROR')
        if not self.entries:raise AgentError('REGISTRY_ERROR')
        for key,e in self.entries.items():
            if not isinstance(e,Entry) or key!=e.source_id or type(key) is not str or not key.strip():
                raise AgentError('REGISTRY_ERROR')
            if e.dataset is not None:
                if e.dataset.metadata.source_id!=key or e.dataset.metadata.version!=e.version:
                    raise AgentError('REGISTRY_ERROR')
                d=e.dataset
                if (type(d.sha256) is not str or len(d.sha256)!=64 or any(c not in '0123456789abcdef' for c in d.sha256)
                    or type(d.size_bytes) is not int or d.size_bytes<0 or not d.headers or len(set(d.headers))!=len(d.headers)):
                    raise AgentError('REGISTRY_ERROR')
                if any(set(r)!=set(d.headers) or any(type(v) is not str for v in r.values()) for r in d.rows):
                    raise AgentError('REGISTRY_ERROR')
        expected=[{'source_id':e.source_id,'area':e.area,'version':e.version,'available':e.dataset is not None,
            'columns':list(e.dataset.headers) if e.dataset else None,
            'observation_unit':e.dataset.metadata.observation_unit if e.dataset else 'UNKNOWN',
            'date_kind':e.dataset.metadata.date_kind if e.dataset else 'UNKNOWN'} for e in self.entries.values()]
        if self.descriptors()!=expected:raise AgentError('REGISTRY_ERROR')
        for key,e in self.entries.items():
            if self.get(key) is not e:raise AgentError('REGISTRY_ERROR')
    def get(self,key):
        if key not in self.entries:raise AgentError('INVALID_SELECTION')
        return self.entries[key]
    def descriptors(self):
        return [{'source_id':e.source_id,'area':e.area,'version':e.version,'available':e.dataset is not None,
                 'columns':list(e.dataset.headers) if e.dataset else None,
                 'observation_unit':e.dataset.metadata.observation_unit if e.dataset else 'UNKNOWN',
                 'date_kind':e.dataset.metadata.date_kind if e.dataset else 'UNKNOWN'} for e in self.entries.values()]

class Dispatcher:
    def __init__(self,registry):self.registry=registry
    def execute(self,name,args,allowed_sources,bound_region=None):
        if name not in SCHEMAS or name=='finish':raise AgentError('TOOL_NOT_ALLOWED')
        validate(args,SCHEMAS[name])
        for key in ('source_id','other_source_id'):
            if key in args and args[key] not in allowed_sources:raise AgentError('INVALID_SELECTION')
        if name in {'query','aggregate','quality'} and args.get('region')!=bound_region:
            raise AgentError('FILTER_MISMATCH')
        entry=self.registry.get(args['source_id']);ds=entry.dataset
        if ds is None:return {'status':'DATA_UNAVAILABLE','source_id':entry.source_id,'reason':'등록 메타데이터만 있으며 검증 입력 파일 없음'}
        try:
            if name=='catalogue':return ds.catalogue()
            if name=='query':return ds.query(args.get('region'),args.get('limit',200),args.get('offset',0))
            if name=='aggregate':return ds.aggregate(args.get('group_by'),args.get('region'),args.get('sum_column'))
            if name=='quality':return ds.quality(args.get('region'))
            if name=='compare':
                right=self.registry.get(args['other_source_id']).dataset
                if right is None:return {'status':'DATA_UNAVAILABLE','source_id':args['other_source_id'],'reason':'비교 대상 실제 입력 없음'}
                return compare(ds,right)
            if name=='capability_check':
                # 시설 수량과 수요·처리용량은 다른 데이터다. 이 의미를 필드명에서 추론하지 않는다.
                return {'status':'UNSUPPORTED','capability':'facility_sufficiency',
                        'source_id':ds.metadata.source_id,'raw_sha256':ds.sha256,
                        'missing_evidence':['수요 자료','시설 처리용량 자료'],
                        'reason':'현황 등록·수거함 개수로 부족 여부를 확정할 수 없음'}
        except EngineError as exc:
            return {'status':exc.code,'source_id':entry.source_id,'reason':'요청 컬럼·지역·자료형 또는 단위가 지원되지 않음'}
