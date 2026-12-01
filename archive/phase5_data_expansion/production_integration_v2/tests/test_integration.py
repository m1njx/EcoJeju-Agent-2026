from pathlib import Path
import copy,csv,io,json,os,sys
import pytest
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT),str(ROOT/'phase5_data_expansion/main_integration_candidate')]
from phase3p import service as legacy,service_router as router,multi_service as multi
from candidate import Runtime,Registry

@pytest.mark.parametrize('value,expected',[(None,False),('false',False),('true',True),('TRUE',True),('1',False),('yes',False),('',False)])
def test_flag_defaults_fail_closed(monkeypatch,value,expected):
 if value is None:monkeypatch.delenv('ECOJEJU_MULTI_SOURCE_ENABLED',raising=False)
 else:monkeypatch.setenv('ECOJEJU_MULTI_SOURCE_ENABLED',value)
 assert router.multi_source_enabled() is expected

@pytest.mark.parametrize('question,status,mid,denominator',[
 ('제주시 클린하우스 지역별 등록 현황','COMPLETED',None,1294),
 ('한림읍 클린하우스 등록 건수','COMPLETED',None,70),
 ('한림읍 클린하우스 자료 품질 분석','COMPLETED',None,70),
 ('제주시 클린하우스 면적 합계','UNSUPPORTED',None,None),
 ('제주시와 서귀포시 비교해줘','LIMITED','SOURCE_PARALLEL',None),
 ('서귀포시 클린하우스 등록 건수','COMPLETED','A_TOTAL',388),
 ('서귀포시 지역별 클린하우스 등록 현황','COMPLETED','A_BY_REGION',388),
 ('서귀포시 클린하우스 운영시간','UNSUPPORTED',None,None),
 ('제주시 재활용도움센터 전체 건수','COMPLETED','B_TOTAL',116),
 ('지역별 재활용도움센터 현황','COMPLETED','B_BY_REGION',116),
 ('제주 읍면동별 주민등록인구','COMPLETED','C_POPULATION',43),
 ('인구 대비 클린하우스 등록 건수','UNSUPPORTED',None,None),
 ('서귀포시 클린하우스 좌표 지도','UNSUPPORTED',None,None),
 ('재활용도움센터 날짜별 변화','UNSUPPORTED',None,None),
 ('Source_ID UNKNOWN 등록 건수','UNSUPPORTED',None,None),
 ('서귀포시 클린하우스 개수와 운영시간','UNSUPPORTED',None,None),
 ('서귀포시 클린하우스 등록 건수만 알려줘','COMPLETED','A_TOTAL',388),
 ('재활용도움센터 운영시간','COMPLETED','B_HOURS',116),
 ('한림읍 등록 건수만 알려줘','COMPLETED',None,70),
 ('운영시간은 제외하고 등록 건수만 알려줘','COMPLETED',None,1294),
 ('서귀포시 클린하우스 운영시간만 알려줘','UNSUPPORTED',None,None),
 ('운영시간과 등록 건수를 모두 알려줘','UNSUPPORTED',None,None),
 ('인구 대비 비율만 알려줘','UNSUPPORTED',None,None)])
def test_real_multi_scenarios(monkeypatch,question,status,mid,denominator):
 monkeypatch.setenv('ECOJEJU_MULTI_SOURCE_ENABLED','true')
 r=router.run_analysis(question)
 assert r['status']==status and r['metric_id']==mid and r['denominator_records']==denominator
 assert multi.validate(r)
 files=router.exports(r)
 assert set(files)=={'analysis.csv','maintenance.csv','plan.json','trace.json','summary.md'}
 assert files['analysis.csv'][0]=='text/csv' and files['analysis.csv'][1].startswith(b'\xef\xbb\xbf')
 assert json.loads(files['trace.json'][1])
 if status=='UNSUPPORTED':assert not r['trace']['results'] and r['answer']['value'] is None
 if mid=='B_BY_REGION':
  assert sum(x['등록 행 수'] for x in r['tables']['rows'])==116
  assert r['quality_counts']=={'current_name_match':108,'region_review':8,'coordinate_review':2,'date_review':1}
 if mid=='C_POPULATION':assert [f['value'] for f in r['facts']]==[483966,178151]
 if '품질' in question:assert r['tables']['quality_summary'][0]['값']==1

@pytest.mark.parametrize('question',['제주시 클린하우스 CCTV 설치 수 합계','제주시 재활용 수거함 수량 합계'])
@pytest.mark.parametrize('enabled',['false','true'])
def test_existing_quantity_features_not_lost(monkeypatch,question,enabled):
 monkeypatch.setenv('ECOJEJU_MULTI_SOURCE_ENABLED',enabled)
 r=router.run_analysis(question)
 assert r['status']=='COMPLETED' and not r.get('_multi_source')
 assert r['conditions']['sum_column'] is not None
 assert r['conditions']==legacy.run_analysis(question)['conditions']
 assert any('수량 기록 합계' in row for row in r['tables']['rows'])

@pytest.mark.parametrize('question',['제주시 클린하우스 지역별 등록 현황','한림읍 클린하우스 등록 건수','한림읍 클린하우스 자료 품질 분석','제주시 클린하우스 면적 합계','제주시와 서귀포시 비교해줘'])
def test_false_path_preserves_native_contract(monkeypatch,question):
 monkeypatch.setenv('ECOJEJU_MULTI_SOURCE_ENABLED','false')
 r=router.run_analysis(question);native=legacy.run_analysis(question)
 assert not r.get('_multi_source') and r['status']==native['status']
 assert r['tables']==native['tables'] and r['conditions']==native['conditions']
 assert set(router.exports(r))==set(legacy.exports(r))
 assert router.catalogue()==[]

@pytest.mark.parametrize('mutation',['question','source','status','answer','metric','row','label','unit','trace'])
def test_result_and_download_tampering_rejected(monkeypatch,mutation):
 monkeypatch.setenv('ECOJEJU_MULTI_SOURCE_ENABLED','true')
 r=router.run_analysis('서귀포시 클린하우스 등록 건수')
 if mutation=='question':r['question']='서귀포시 클린하우스 운영시간'
 elif mutation=='source':r['sources'][0]['source_id']='UNKNOWN'
 elif mutation=='status':r['status']='LIMITED'
 elif mutation=='answer':r['answer']['value']={'registered_records':999}
 elif mutation=='metric':r['metric_id']='B_HOURS'
 elif mutation=='row':r['tables']['rows'][0]['등록 행 수']=999
 elif mutation=='label':r['sources'][0]['source_label']='운영시간 분석'
 elif mutation=='unit':r['answer']['unit']='시간'
 else:r['trace']['finish']['result_id']='old'
 assert not multi.validate(r)
 with pytest.raises(ValueError):router.exports(r)

def test_flag_change_blocks_previous_multi_export(monkeypatch):
 monkeypatch.setenv('ECOJEJU_MULTI_SOURCE_ENABLED','true');r=router.run_analysis('서귀포시 클린하우스 등록 건수')
 monkeypatch.setenv('ECOJEJU_MULTI_SOURCE_ENABLED','false')
 with pytest.raises(ValueError,match='MULTI_MODE_DISABLED'):router.exports(r)

def test_catalogue_sources_and_metrics(monkeypatch):
 monkeypatch.setenv('ECOJEJU_MULTI_SOURCE_ENABLED','true');cat=router.catalogue()
 assert len(cat)==4
 metrics={m for source in cat for m in source['metrics']}
 assert metrics=={'A_TOTAL','A_BY_REGION','B_TOTAL','B_BY_REGION','B_HOURS','C_POPULATION','SOURCE_PARALLEL'}
 assert all(source['raw_files'] for source in cat)
 assert sum(source['processed_file'] is not None for source in cat)==3
 assert sum('GO' in source['data_status'] for source in cat)==1

def test_minor_role_preservation():
 r=Runtime();t=r.run('서귀포시 클린하우스 운영시간은 제외하고 등록 건수만 알려줘')
 assert t['status']=='COMPLETED' and t['answer']['value']=={'registered_records':388}
 intent=t['query_intent']
 assert intent['excluded_requirements'] and intent['selection_constraints'][0]['metric']=='registered_records'
 assert intent['selection_constraints'][0]['operator']=='only'
 assert 'operating_hours' not in intent['requested_metric']

@pytest.mark.parametrize('question',['서귀포시 클린하우스 XYZ만 등록 건수','만 서귀포시 클린하우스 등록 건수','서귀포시 클린하우스 운영시간만 등록 건수'])
def test_particle_not_global_erasure(question):
 r=Runtime();t=r.run(question)
 assert t['status']=='UNSUPPORTED' and not t['results']

def test_native_registry_and_approval_unchanged():
 registry,_,current,_=legacy.load_context()
 assert sum(e.dataset is not None for e in registry.entries.values())==1
 assert len(current['approved_source_ids'])==1

@pytest.mark.parametrize('tamper',[False,True])
def test_legacy_quantity_downloads_bound_in_multi_mode(monkeypatch,tamper):
 monkeypatch.setenv('ECOJEJU_MULTI_SOURCE_ENABLED','true')
 r=router.run_analysis('제주시 클린하우스 CCTV 설치 수 합계')
 if tamper:
  r['tables']['rows'][0]['수량 기록 합계']=999999
  with pytest.raises(ValueError,match='LEGACY_EXPORT_UNVERIFIED'):router.exports(r)
 else:
  expected=legacy.exports(r);actual=router.exports(r)
  assert actual==expected and len(actual)==5
