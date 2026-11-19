"""DATA calculate/processed 집계를 거치지 않는 표준 라이브러리 원본 검산."""
from pathlib import Path
import csv, io, json, collections
BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]

def raw_values():
    snapshot = json.loads((ROOT/'phase5_data_expansion/quality_remediation/RAW_SNAPSHOT_MANIFEST.json').read_text(encoding="utf-8"))
    raw = collections.defaultdict(list)
    for e in snapshot['files']:
        data = (ROOT/e['path']).read_bytes()
        if e['path'].endswith('.csv'): items = list(csv.DictReader(io.StringIO(data.decode('cp949'))))
        else:
            obj = json.loads(data);obj=obj.get('response',obj);items=obj['body']['items']
            if isinstance(items,dict):items=items['item']
        raw[e['dataset_id']].extend(items)
    a,b,c,old = (raw[k] for k in ('15056472','15109194','3033254','EXISTING'))
    crows = [(i,r) for i,r in enumerate(c,1) if r['시도명']=='제주특별자치도' and r['시군구명'] in ('제주시','서귀포시')]
    lookup = {r['읍면동명'] for _,r in crows if r['시군구명']=='제주시'}
    exact = [r for r in b if r['emdNm'].strip() in lookup]
    pop = [{'administrative_code':r['행정기관코드'],'city':r['시군구명'],'region':r['읍면동명'],'reference_date':r['기준연월'],
            'current_total':int(r['전체 당월인구수']),'current_male':int(r['당월 남자인구수']),'current_female':int(r['당월 여자인구수']),'source_row':i} for i,r in crows]
    out = {'A_TOTAL':{'registered_records':len(a)},'A_BY_REGION':{'regions':dict(collections.Counter(r['읍면동'] for r in a)),'total':len(a)},
           'B_TOTAL':{'registered_records':len(b),'unique_dataCd':len({r['dataCd'] for r in b})},
           'B_BY_REGION':{'exact_current_name_regions':dict(collections.Counter(r['emdNm'].strip() for r in exact)),
                          'exact_records':len(exact),'REVIEW_REQUIRED':len(b)-len(exact),'pending_source_records':[i for i,r in enumerate(b,1) if r not in exact], 'total':len(b),'alias_applied':False},
           'B_HOURS':{'original_text_frequency':dict(collections.Counter(r['operTimeInfo'] for r in b)),'total':len(b),'live_open_inferred':False},
           'C_POPULATION':{'rows':pop,'regions':len(pop),'city_totals':{city:sum(r['current_total'] for r in pop if r['city']==city) for city in ('제주시','서귀포시')}},
           'SOURCE_PARALLEL':{'series':[{'source':'EXISTING','city':'제주시','registered_records':len(old),'date_type':'등록 일시','date':old[0]['등록 일시']},
                                       {'source':'A','city':'서귀포시','registered_records':len(a),'date_type':'데이터기준일자','date':a[0]['데이터기준일자']}], 'comparison_type':'PARALLEL_DISPLAY_ONLY','sum_or_rank_allowed':False}}
    hanlim = [r for r in old if r['읍면동 명']=='한림읍'] if '읍면동 명' in old[0] else None
    return out,raw
