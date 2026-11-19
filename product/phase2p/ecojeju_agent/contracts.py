"""외부 입력에 적용하는 JSON Schema 부분집합과 제한 계약."""
from dataclasses import dataclass
import math
import queue
import threading

class AgentError(ValueError):
    def __init__(self,code):
        self.code=code
        super().__init__(code)

@dataclass(frozen=True)
class Limits:
    max_steps:int=8
    max_tools:int=6
    max_retries:int=1
    call_timeout:float=3.0
    total_timeout:float=15.0

    def __post_init__(self):
        if any(type(v) is not int or not 1<=v<=20 for v in (self.max_steps,self.max_tools)):
            raise AgentError('INVALID_LIMITS')
        if type(self.max_retries) is not int or not 0<=self.max_retries<=2:
            raise AgentError('INVALID_LIMITS')
        if any(type(v) not in (int,float) or not math.isfinite(v) or not 0<v<=60 for v in (self.call_timeout,self.total_timeout)):
            raise AgentError('INVALID_LIMITS')


def validate(value,schema):
    kinds=schema.get('type');kinds=kinds if isinstance(kinds,list) else [kinds]
    types={'object':lambda v:type(v) is dict,'array':lambda v:type(v) is list,
           'string':lambda v:type(v) is str,'integer':lambda v:type(v) is int,
           'number':lambda v:type(v) in (int,float) and math.isfinite(v),
           'boolean':lambda v:type(v) is bool,'null':lambda v:v is None}
    if not any(k in types and types[k](value) for k in kinds):raise AgentError('SCHEMA_TYPE')
    if 'enum' in schema and value not in schema['enum']:raise AgentError('SCHEMA_ENUM')
    if type(value) is dict:
        props=schema.get('properties',{})
        if set(schema.get('required',[]))-value.keys():raise AgentError('SCHEMA_REQUIRED')
        if schema.get('additionalProperties') is False and value.keys()-props.keys():raise AgentError('SCHEMA_EXTRA')
        for k,v in value.items():
            if k in props:validate(v,props[k])
    if type(value) is list:
        if len(value)>schema.get('maxItems',100):raise AgentError('SCHEMA_LENGTH')
        for item in value:validate(item,schema['items'])
    if type(value) is str and (len(value)>schema.get('maxLength',2000) or len(value)<schema.get('minLength',0)):
        raise AgentError('SCHEMA_LENGTH')
    if type(value) in (int,float) and (value<schema.get('minimum',-float('inf')) or value>schema.get('maximum',float('inf'))):
        raise AgentError('SCHEMA_RANGE')


def bounded(function,timeout,*,timeout_code='TIMEOUT'):
    """대기 시간을 제한한다. 부작용 없는 함수만 실행한다."""
    q=queue.Queue(maxsize=1)
    def worker():
        try:q.put((True,function()))
        except Exception as exc:q.put((False,exc))
    threading.Thread(target=worker,daemon=True).start()
    try:ok,value=q.get(timeout=timeout)
    except queue.Empty:raise AgentError(timeout_code) from None
    if not ok:raise value
    return value
