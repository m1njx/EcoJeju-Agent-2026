"""배포 코드에 고정한 계약에서만 원본→정제→출처를 검증한다. 네트워크 없음."""
from pathlib import Path
import hashlib,json,csv,io,collections,copy
BASE=Path(__file__).resolve().parents[1];QM=BASE.parent/'quality_remediation'
CONTRACT_SHA256='4b9cb193b4cf9d12fe6cb8409ebc418bdbe6e9a72a3a2e616fa912e3fa13c4b8'
def sha(data):return hashlib.sha256(data).hexdigest()
def contract():
    data=(Path(__file__).parent/'TRUSTED_CONTRACT.json').read_bytes()
    if sha(data)!=CONTRACT_SHA256:raise ValueError('TRUST_ANCHOR_MISMATCH')
    return json.loads(data)
def verified_bytes(entry,path=None):
    p=Path(path or entry['path']);p=(p if p.is_absolute() else BASE.parents[1]/p).resolve()
    if not p.is_relative_to(BASE.parents[1].resolve()):raise ValueError('RC2_INPUT_PATH_OUTSIDE_PACKAGE')
    data=p.read_bytes()
    if len(data)!=entry['size_bytes'] or sha(data)!=entry['sha256']:raise ValueError('INPUT_INTEGRITY_BLOCKED')
    return data

def validate_snapshot(snapshot):
    trusted_contract=contract();trusted=trusted_contract['input_snapshot']
    for name,key in [('METRIC_WHITELIST_PROPOSAL.json','whitelist'),('SOURCE_REGISTRY_CANDIDATES.json','registry')]:
        if json.loads((BASE/name).read_text())!=trusted_contract[key]:raise ValueError('SOURCE_OR_METRIC_CONTRACT_MISMATCH')
    if not isinstance(snapshot,dict) or snapshot!=trusted:raise ValueError('INPUT_INTEGRITY_BLOCKED:REQUIRED_MANIFEST_CONTRACT_MISMATCH')
    # 외부 목록에만 의존하지 않고 고정된 전체 집합을 읽는다.
    for entry in trusted['files']:verified_bytes(entry)
    return snapshot

def bundle():
    trusted=contract()['input_snapshot'];raw={};raw_entries={};parsed={}
    for e in trusted['raw_files']:
        data=verified_bytes(e);raw_entries.setdefault(e['dataset_id'],[]).append(e)
        if e['path'].endswith('.csv'):items=list(csv.DictReader(io.StringIO(data.decode('cp949'))))
        else:
            root=json.loads(data);root=root.get('response',root);body=root['body'];items=body['items']
            if isinstance(items,dict):items=items.get('item',[])
            if root['header']['resultCode']!='00' or int(body['totalCount'])!=sum(x['records'] for x in contract_b_pages()):raise ValueError('API_COMPLETENESS_BLOCKED')
        parsed[e['path']]=items;raw.setdefault(e['dataset_id'],[]).extend(items)
    expected={}
    for label,name in [('A','A_seogwipo'),('B','B_recycling'),('C','C_jeju')]:
        entry=next(e for e in trusted['files'] if e['path'].endswith('/processed/v2/'+name+'.json'))
        expected[label]=json.loads(verified_bytes(entry,QM/'processed/v2'/f'{name}.json'))
    return raw,raw_entries,parsed,expected

def contract_b_pages():
    # 페이지별 행수도 고정계약의 실제 raw 기록에서 파싱한다. 명세에 없는 외부 total을 신뢰하지 않는다.
    entries=[e for e in contract()['input_snapshot']['raw_files'] if e['dataset_id']=='15109194'];pages=[]
    for e in entries:
        root=json.loads(verified_bytes(e));root=root.get('response',root);body=root['body'];items=body['items']
        if isinstance(items,dict):items=items.get('item',[])
        pages.append({'page':int(body['pageNo']),'records':len(items),'total':int(body['totalCount'])})
    if [p['page'] for p in pages]!=list(range(1,len(pages)+1)) or any(p['total']!=sum(v['records'] for v in pages) for p in pages):raise ValueError('API_COMPLETENESS_BLOCKED')
    return pages

def validate_records(data):
    raw,entries,parsed,expected=bundle()
    if not isinstance(data,dict) or set(data)!=set(expected):raise ValueError('DATASET_SET_MISMATCH')
    for label,rows in data.items():
        if rows!=expected[label]:raise ValueError('ROW_OR_TRANSFORMATION_INTEGRITY_BLOCKED')
        observed=[]
        for row in rows:
            s=row['source'];p=s['file'];entry=next((e for e in entries[{'A':'15056472','B':'15109194','C':'3033254'}[label]] if e['path']==p),None)
            if entry is None or s['sha256']!=entry['sha256']:raise ValueError('ROW_SOURCE_BINDING_BLOCKED')
            n=s.get('page_record',s.get('source_row'));identity=(p,n)
            if row['original']!=parsed[p][n-1]:raise ValueError('RAW_TRACE_BLOCKED')
            observed.append(identity)
        allowed=[]
        for entry in entries[{'A':'15056472','B':'15109194','C':'3033254'}[label]]:
            for i,r in enumerate(parsed[entry['path']],1):
                if label!='C' or r['시도명']=='제주특별자치도' and r['시군구명'] in ('제주시','서귀포시'):allowed.append((entry['path'],i))
        if collections.Counter(observed)!=collections.Counter(allowed):raise ValueError('RECORD_COVERAGE_BLOCKED')
    return raw

def source_parallel():
    raw,_,_,_=bundle()
    a=raw['15056472'];existing=raw['EXISTING']
    return {'series':[{'source':'EXISTING','city':'제주시','registered_records':len(existing),'date_type':'등록 일시','date':existing[0]['등록 일시']},
                      {'source':'A','city':'서귀포시','registered_records':len(a),'date_type':'데이터기준일자','date':a[0]['데이터기준일자']}],
            'comparison_type':'PARALLEL_DISPLAY_ONLY','sum_or_rank_allowed':False}

def assemble(mid,value):
    c=contract();spec=next(m for m in c['whitelist']['metrics'] if m['metric_id']==mid)
    raw,entries,_,expected=bundle();refs=[]
    for ref in spec['source_refs']:
        ident=ref.get('dataset_id','EXISTING');rows=raw[ident]
        if ident=='EXISTING':version='20251224';label='제주시 클린하우스 등록자료';processed=None
        else:
            version=ref['source_id'].split(':')[2];label=ref['official_name'];processed=ref['processed_file']['sha256']
        included=len(rows);excluded=0;pending=0
        if ident=='3033254':included=len(expected['C']);excluded=len(rows)-included
        if ident=='15109194' and mid=='B_BY_REGION':included=sum(r['region_audit']['mapping_status']=='EXACT_CURRENT_NAME_ONLY' for r in expected['B']);pending=len(rows)-included
        refs.append({'source_id':ref['source_id'],'source_version':version,'source_label':label,
           'raw_files':copy.deepcopy(entries[ident]),'raw_sha256':[e['sha256'] for e in entries[ident]],'processed_sha256':processed,
           'input_record_count':len(rows),'included_record_count':included,'excluded_record_count':excluded,'pending_record_count':pending})
    return {'metric_id':mid,'readiness':'CANDIDATE_READY_FOR_QA','MAIN_INTEGRATION_READY':False,'value':value,
            'source_refs':refs,'unit':spec['row_unit'],'region_scope':spec['region_scope'],'reference_time':spec['reference_time'],
            'aggregation_definition':spec['formula'],'quality_flags':spec['quality_flags'],'required_user_notice':spec['required_user_notice'],
            'computation_status':'VERIFIED_OFFLINE_CANDIDATE','contract_sha256':CONTRACT_SHA256}
