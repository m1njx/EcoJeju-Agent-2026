"""실제 스키마에 연결한 닫힌 지표 사전. 해석되지 않은 수치 속성을 버리지 않는다."""
import re

def compact(text):return re.sub(r'\s+','',text).casefold()

def resolve(question,ds,areas=()):
    text=compact(question)
    bindings=[]
    remaining=text
    # 긴 실제 컬럼부터 매칭한다. 필드 정의·단위를 확인한 뒤에만 합계를 허용한다.
    for field in sorted(ds.metadata.fields,key=lambda f:-len(f.name)):
        if field.dtype!='count':continue
        base=compact(field.name)
        short=base.removesuffix('수')
        aliases={base,short,short+'수량'}
        if field.name=='CCTV 설치 수':aliases|={'cctv','씨씨티비설치수'}
        if any(a in remaining for a in aliases):
            bindings.append({'id':'sum:'+field.name,'column':field.name,'operation':'sum',
                             'supported':field.name in ds.headers and field.unit=='recorded_count'})
            for alias in sorted(aliases,key=len,reverse=True):remaining=remaining.replace(alias,'')
    explicit_count_words=('등록건수','등록행수','등록된행','레코드수','등록수','건수')
    generic_count_words=('개수','몇개')
    count_words=explicit_count_words+generic_count_words
    explicit_count=any(word in text for word in explicit_count_words) or any(
        token in text for token in ('클린하우스개수','시설개수','클린하우스몇개','시설몇개','개수와','개수과','개수및','몇개와','몇개과')
    )
    count=explicit_count or (not bindings and any(word in text for word in generic_count_words))
    for word in count_words:remaining=remaining.replace(word,'')
    for value in sorted(set(areas)|{r[ds.metadata.region_column] for r in ds.rows if ds.metadata.region_column in r},key=len,reverse=True):
        remaining=remaining.replace(compact(value),'')
    remaining=remaining.replace('제주','')
    # 도메인·연산·조사·요청 어휘만 제거한다. 알 수 없는 속성은 반드시 남는다.
    phrases=('클린하우스','등록된','등록','현황','지역별','읍면동별','지역','읍면동',
             '행','유형별','합계를','합계','총합','총','수량','개소','시설','평균','가장큰','가장','큰','동네',
             '알려주세요','알려줘','분석해주세요','분석해줘','분석해','분석','비교해줘','비교해','비교',
             '보여주세요','보여줘','점검해줘','찾아줘','집계','얼마인가요','얼마인가','얼마인지','얼마나','얼마야','얼마',
             '인가요','인가','인지','개야','몇','야')
    for word in phrases:remaining=remaining.replace(word,'')
    remaining=re.sub(r'[?.!,\"\'`]|20\d{2}(?:년)?','',remaining)
    remaining=re.sub(r'(의|에서|에는|에|은|는|이|가|을|를|와|과|및|도|해줘|줘|수)+','',remaining)
    unknown=bool(remaining)
    if count:bindings.append({'id':'record_count','column':None,'operation':'count','supported':True})
    if not bindings and not unknown:bindings=[{'id':'record_count','column':None,'operation':'count','supported':True}]
    reason=None
    if unknown:reason='요청 속성을 허용 Metric Registry·실제 컬럼에 대응할 수 없음: '+remaining
    elif any(not b['supported'] for b in bindings):reason='요청 수량 컬럼 또는 단위가 실제 스키마에 없음'
    elif len(bindings)>1:reason='복수 지표는 한 번에 계산하지 않음; 지표를 각각 요청해야 함'
    elif '평균' in text:reason='평균 연산은 허용 지표 연산이 아님'
    binding=bindings[0] if len(bindings)==1 and reason is None else None
    return {'requested_metric':question,'resolved_metric':binding['id'] if binding else None,
            'dataset_id':ds.metadata.source_id,'source_column':binding['column'] if binding else None,
            'operation':binding['operation'] if binding else None,
            'output_unit':'recorded_count' if binding and binding['operation']=='sum' else 'source_record' if binding else None,
            'source_hash':ds.sha256,'metric_supported':reason is None,'rejection_reason':reason,
            'requested_bindings':bindings,'unsupported_fragment':remaining or None}
