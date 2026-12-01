"""Phase5-L 격리 오프라인 지표 계약 검증기. MAIN 도구/Registry가 아니다."""
from pathlib import Path
import json,hashlib,collections,csv
BASE=Path(__file__).resolve().parents[1]
ROOT=BASE.parents[1]
OLD=BASE.parent
QM=OLD/'quality_remediation'
QA=ROOT/'phase0/codex_qa/reviews/phase5_data_quality_final_audit'
ALLOWED={'A_TOTAL','A_BY_REGION','B_TOTAL','B_BY_REGION','C_POPULATION','B_HOURS','SOURCE_PARALLEL'}
BLACKLIST={'COORDINATE_MAP','DATE_TIMESERIES','EQUIVALENT_FACILITY_COMPARISON','PER_1000','FACILITY_SHORTAGE','ACCESSIBILITY','OPTIMAL_LOCATION','LIVE_OPEN_STATUS','NATIONAL_POPULATION_COMPARISON'}
REQUIRED={'raw_snapshot','processed_snapshot','official_provenance','schema','qa_verdict','snapshot_semantics','flag_contract'}

def read(p):
    p=Path(p);p=(p if p.is_absolute() else ROOT/p).resolve()
    if not p.is_relative_to(ROOT.resolve()):raise ValueError('RC2_INPUT_PATH_OUTSIDE_PACKAGE')
    return json.loads(p.read_text())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,data):
    assert p.resolve().is_relative_to(BASE)
    p.write_text(json.dumps(data,ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf-8')
def load_csv(p):
    with p.open(encoding='cp949',newline='') as f:return list(csv.DictReader(f))
def initialize():
    if (BASE/'INPUT_SNAPSHOT.json').exists():validate_inputs();return
    raw=read(QM/'RAW_SNAPSHOT_MANIFEST.json')['files']
    for e in raw:
        assert digest(Path(e['path']))==e['sha256'] and Path(e['path']).stat().st_size==e['size_bytes']
    paths=[Path(e['path']) for e in raw]
    paths += list((QM/'processed/v2').glob('*.json'))
    paths += [OLD/'evidence/15056472_official_catalog_excerpt.json',OLD/'evidence/3033254_official_catalog_excerpt.json',OLD/'recycling_api_recovery/evidence/official_catalog.json',OLD/'recycling_api_recovery/evidence/swagger.json',OLD/'recycling_api_recovery/RAW_MANIFEST.json']
    names=['FINAL_AUDIT_REPORT.md','PRIOR_THREE_FAILURES.md','METRIC_LEVEL_READINESS.md','ISSUE_REGISTER.md','MAIN_INTEGRATION_RECOMMENDATIONS.md','evidence/legacy34_actual.json']
    paths += [QA/n for n in names]
    save(BASE/'INPUT_SNAPSHOT.json',{'raw_files':raw,'files':[{'path':str(p),'sha256':digest(p),'size_bytes':p.stat().st_size} for p in paths],
                                  'policy':'고정 대상 해시/크기 대조. 비대상 공유폴더 추가는 무결성 실패 아님.'})
    protected=[p for p in OLD.rglob('*') if p.is_file() and not p.is_relative_to(BASE) and '__pycache__' not in p.parts]
    protected += [p for p in QA.rglob('*') if p.is_file() and 'scratch' not in p.relative_to(QA).parts and '__pycache__' not in p.parts]
    save(BASE/'evidence/protected_before.json',{str(p):digest(p) for p in protected})
    save(BASE/'evidence/qa_sources.json',[{'path':str(QA/n),'sha256':digest(QA/n),'copy':'QA_'+n.replace('/','_')} for n in names])
    for n in names:(BASE/'evidence'/('QA_'+n.replace('/','_'))).write_bytes((QA/n).read_bytes())

def validate_inputs(snapshot=None):
    import integrity
    return integrity.validate_snapshot(snapshot if snapshot is not None else read(BASE/'INPUT_SNAPSHOT.json'))

def datasets():
    return {k:read(QM/f'processed/v2/{name}.json') for k,name in [('A','A_seogwipo'),('B','B_recycling'),('C','C_jeju')]}

def evidence_bundle():
    return {'raw_snapshot':str(BASE/'INPUT_SNAPSHOT.json'),'processed_snapshot':str(QM/'processed/v2'),
            'official_provenance':'고정 공식 JSON-LD/Swagger','schema':'고정 v2 original 필드','qa_verdict':str(QA/'FINAL_AUDIT_REPORT.md'),
            'snapshot_semantics':'등록행/당월 주민등록인구, 동일성·현장운영 미보증','flag_contract':'별칭8행버킷·전체지도/시계열/비율차단'}

def validate_flags(d):
    for row in d['B']:
        if row['coordinate_audit'].get('map_pin_enabled') is not False or row['coordinate_audit'].get('crs_status')!='BLOCKED_CRS':raise ValueError('COORDINATE_GATE_BLOCKED')
        if row['date_audit'].get('semantic_order_status')!='DATE_SEMANTICS_UNVERIFIED' or row['date_audit'].get('invalid_order_asserted') is not False:raise ValueError('DATE_GATE_BLOCKED')
        geo=row['coordinate_audit'];flags=row['quality_flags']
        if geo.get('within_jeju_screen') is False and (geo.get('coordinate_status')!='INVALID_OR_UNVERIFIED_COORDINATE' or 'INVALID_OR_UNVERIFIED_COORDINATE' not in flags):raise ValueError('COORDINATE_FLAG_MISSING')
        if row['date_audit'].get('installation_after_registration') is True and 'DATE_SEMANTICS_UNVERIFIED' not in flags:raise ValueError('DATE_FLAG_MISSING')
        region=row['region_audit']
        if region.get('mapping_status')=='REVIEW_REQUIRED' and 'REGION_ALIAS_REVIEW_REQUIRED' not in flags:raise ValueError('ALIAS_FLAG_MISSING')
        if region.get('mapping_status')=='EXACT_CURRENT_NAME_ONLY' and region.get('normalized_region')!=row['original']['emdNm'].strip():raise ValueError('REGION_MAPPING_BLOCKED')
        if region.get('mapping_status')!='EXACT_CURRENT_NAME_ONLY' and region.get('normalized_region') is not None:raise ValueError('ALIAS_GATE_BLOCKED')
    if any(r.get('per_1000_enabled') is not False for k in ('A','C') for r in d[k]):raise ValueError('BOUNDARY_GATE_BLOCKED')

def calculate(metric_id,d):
    a,b,c=d['A'],d['B'],d['C']
    if metric_id=='A_TOTAL':return {'registered_records':len(a)}
    if metric_id=='A_BY_REGION':return {'regions':dict(sorted(collections.Counter(r['original']['읍면동'] for r in a).items())),'total':len(a)}
    if metric_id=='B_TOTAL':return {'registered_records':len(b),'unique_dataCd':len({r['original']['dataCd'] for r in b})}
    if metric_id=='B_BY_REGION':
        exact=[r for r in b if r['region_audit']['mapping_status']=='EXACT_CURRENT_NAME_ONLY']
        pending=[r for r in b if r['region_audit']['mapping_status']!='EXACT_CURRENT_NAME_ONLY']
        return {'exact_current_name_regions':dict(sorted(collections.Counter(r['region_audit']['normalized_region'] for r in exact).items())),
                'exact_records':len(exact),'REVIEW_REQUIRED':len(pending),'pending_source_records':[r['source']['source_record'] for r in pending],
                'total':len(b),'alias_applied':False}
    if metric_id=='B_HOURS':return {'original_text_frequency':dict(sorted(collections.Counter(r['original']['operTimeInfo'] for r in b).items())),'total':len(b),'live_open_inferred':False}
    if metric_id=='C_POPULATION':
        rows=[]
        for r in c:
            o=r['original'];rows.append({'administrative_code':o['행정기관코드'],'city':o['시군구명'],'region':o['읍면동명'],'reference_date':o['기준연월'],
                'current_total':int(o['전체 당월인구수']),'current_male':int(o['당월 남자인구수']),'current_female':int(o['당월 여자인구수']),
                'source_row':r['source']['source_row']})
        return {'rows':rows,'regions':len(rows),'city_totals':{city:sum(r['current_total'] for r in rows if r['city']==city) for city in ('제주시','서귀포시')}}
    if metric_id=='SOURCE_PARALLEL':
        import integrity
        return integrity.source_parallel()
    raise ValueError('METRIC_NOT_ALLOWLISTED')

def evaluate(metric_id,evidence=None):
    if metric_id not in ALLOWED:raise ValueError('METRIC_NOT_ALLOWLISTED')
    e=evidence_bundle() if evidence is None else evidence
    if not isinstance(e,dict) or any(not e.get(k) for k in REQUIRED):raise ValueError('REQUIRED_EVIDENCE_MISSING')
    if set(e)!=REQUIRED:raise ValueError('UNSUPPORTED_REQUEST_FIELDS')
    if any(e[k]!=evidence_bundle()[k] for k in REQUIRED):raise ValueError('EVIDENCE_REFERENCE_MISMATCH')
    snapshot=validate_inputs();d=datasets();validate_flags(d)
    import integrity
    integrity.validate_records(d)
    pages=[];raw_b=[]
    for item in snapshot['raw_files']:
        if item['dataset_id']!='15109194':continue
        obj=read(Path(item['path']));obj=obj.get('response',obj);body=obj['body'];items=body['items']
        if isinstance(items,dict):items=items.get('item',[])
        pages.append((int(body['pageNo']),int(body['totalCount']),len(items),obj['header']['resultCode']));raw_b.extend(items)
    if pages!=[(1,116,100,'00'),(2,116,16,'00')] or len({r['dataCd'] for r in raw_b})!=116:raise ValueError('API_COMPLETENESS_BLOCKED')
    if [r['original'] for r in d['B']]!=raw_b:raise ValueError('RAW_TRACE_BLOCKED')
    expected={'A':{'읍면동','데이터기준일자'},'B':{'dataCd','emdNm','operTimeInfo'},'C':{'행정기관코드','기준연월','전체 당월인구수','당월 남자인구수','당월 여자인구수'}}
    for key,cols in expected.items():
        if any(not cols<=r['original'].keys() for r in d[key]):raise ValueError('REQUIRED_COLUMN_MISSING')
    return integrity.assemble(metric_id,calculate(metric_id,d))

def verify_result(result):
    if not isinstance(result,dict) or result!=evaluate(result.get('metric_id')):raise ValueError('RESULT_PROVENANCE_OR_VALUE_MISMATCH')
    return True

def run():
    initialize()
    out={k:evaluate(k) for k in sorted(ALLOWED)}
    save(BASE/'results/metric_results.json',out)
    return {'results/metric_results.json':digest(BASE/'results/metric_results.json')}

if __name__=='__main__':print(json.dumps(run(),ensure_ascii=False,indent=2))
