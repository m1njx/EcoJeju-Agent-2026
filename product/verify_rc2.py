"""표준 unittest·CSV 독립 검산과 실제 Provider의 Mock Tool 왕복. 외부 LLM 아님."""
from pathlib import Path
import csv,io,json,hashlib,sys,os,unittest,socket
from decimal import Decimal
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT/'phase1p'),str(ROOT/'phase2p'),str(ROOT/'phase5_data_expansion/main_integration_candidate')]
from offline_policy import install
install()
from phase3p import service
from ecojeju_agent.runtime import Agent
from ecojeju_agent.providers import RuleProvider,ResponsesProvider,LiveConfig
from ecojeju_agent.completion import validate_completion
from copy import deepcopy
QUESTIONS=[('normal','제주시 지역별 클린하우스 등록 현황','COMPLETED',1294),('unsupported','제주시 클린하우스 면적 합계','UNSUPPORTED',None),('comparison','제주시와 서귀포시를 비교해줘','LIMITED',1294),('quality','한림읍 클린하우스 자료 품질 분석','COMPLETED',70),('multistep','한림읍 클린하우스 등록 건수','COMPLETED',70)]
RESULTS={};MOCK={};CALLS=[];OUT=None

def require(v,code):
 if not v:raise AssertionError(code)
def mock_provider():
 os.environ['OPENAI_API_KEY']='RC2_SYNTHETIC_TRANSPORT_ONLY'
 def transport(body,*unused):
  context=json.loads(body['input'][-1]['content']);decision=RuleProvider().propose(context,body['tools'],1)
  CALLS.append({'tool':decision['tool'],'offered':[s['name'] for s in body['tools']]})
  return {'status':'completed','output':[{'type':'function_call','name':decision['tool'],'arguments':json.dumps(decision['arguments']),'call_id':'rc1-mock-'+str(len(CALLS))}],'usage':{'input_tokens':10,'output_tokens':10,'total_tokens':20}}
 return ResponsesProvider(LiveConfig(model='RC2_OFFLINE_MOCK',live_approved=True,export_approved=True,max_calls=16,max_output_tokens=600,max_input_bytes=20000,max_input_tokens=22000,max_total_tokens=200000,max_cost_usd=Decimal('.20'),input_usd_per_million=Decimal('.40'),output_usd_per_million=Decimal('2.40'),reasoning_effort='none'),transport)
class Verification(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.registry,cls.dataset,_,cls.core=service.load_context()
  cls.provider=mock_provider()
 def test_20_independent_csv(self):
  raw=(ROOT/self.core['download']['local_path']).read_bytes();rows=list(csv.DictReader(io.StringIO(raw.decode('cp949'))))
  local=[(i+1,r) for i,r in enumerate(rows) if r['읍면동 명']=='한림읍'];blank=[i for i,r in local if not r['단지 명'].strip()]
  self.assertEqual((len(rows),len({r['읍면동 명'] for r in rows}),len(local),len(blank)),(1294,26,70,1))
  self.assertEqual(blank,[43]);self.assertEqual(hashlib.sha256(raw).hexdigest(),self.dataset.sha256)
  (OUT/'numerical_oracle.json').write_text(json.dumps({'rows':len(rows),'regions':len({r['읍면동 명'] for r in rows}),'hanlim':len(local),'blank':len(blank),'blank_ordinals':blank,'sha256':self.dataset.sha256},ensure_ascii=False,indent=2))
 def test_21_registry_only_one_actual_input(self):
  active=[e for e in self.registry.entries.values() if e.dataset is not None]
  self.assertEqual(len(active),1);self.assertEqual(active[0].version,'20251224')
  self.assertEqual(len(list((ROOT/'phase0/codex/phase07/quarantine').glob('*.csv'))),3)
 def test_22_no_unknown_source_bypass(self):
  t=deepcopy(RESULTS['comparison']['agent_trace']);t['sources'][0]['source_id']='unknown:forged'
  self.assertFalse(validate_completion(t,self.registry).valid)
 def test_23_no_tampered_numbers(self):
  t=deepcopy(RESULTS['normal']['agent_trace']);t['results'][-1]['denominator_records']+=1
  self.assertFalse(validate_completion(t,self.registry).valid)
 def test_24_formula_injection(self):
  for v in ('=1+1',' +1','-cmd','@SUM(A1)'):
   raw=service.csv_bytes([{'v':v}],['v']);self.assertTrue(raw.startswith(b'\xef\xbb\xbf'))
   self.assertTrue(list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))[0]['v'].startswith("'"))
 def test_25_network_denied(self):
  with self.assertRaisesRegex(RuntimeError,'RC2_OFFLINE_NETWORK_BLOCKED'):socket.getaddrinfo('api.openai.com',443)
 def test_26_mock_call_bound(self):self.assertEqual(len(CALLS),13)

def add_tests():
 for i,(name,q,status,denominator) in enumerate(QUESTIONS):
  def rule(self,name=name,q=q,status=status,denominator=denominator):
   r=service.run_analysis(q);RESULTS[name]=r
   self.assertEqual(r['status'],status);self.assertEqual(r['denominator_records'],denominator)
   self.assertTrue(validate_completion(r['agent_trace'],self.registry).valid)
   if name=='quality':self.assertEqual(r['tables']['quality_summary'][0]['값'],1)
   if name=='normal':self.assertEqual(len(r['tables']['rows']),26)
  def mock(self,name=name,q=q,status=status,denominator=denominator):
   t=Agent(self.registry,self.provider).run(q);MOCK[name]=t
   self.assertEqual(t['status'],status);self.assertTrue(validate_completion(t,self.registry).valid)
   if denominator is not None:self.assertEqual(t['results'][-1]['denominator_records'],denominator)
  def export(self,name=name):
   r=RESULTS[name];files=service.exports(r);self.assertEqual(len(files),5)
   self.assertEqual(json.loads(files['trace.json'][1]),r)
   target=OUT/'exports'/name;target.mkdir(parents=True,exist_ok=True)
   for f,(mime,b) in files.items():
    self.assertNotIn('/',f);(target/f).write_bytes(b)
    if f.endswith('.csv'):self.assertEqual(mime,'text/csv');self.assertTrue(b.startswith(b'\xef\xbb\xbf'))
  setattr(Verification,f'test_00_rule_{i}',rule);setattr(Verification,f'test_01_mock_{i}',mock);setattr(Verification,f'test_10_export_{i}',export)
add_tests()
def main(output):
 global OUT
 OUT=Path(output).resolve();OUT.mkdir(parents=True,exist_ok=True)
 suite=unittest.TestSuite([unittest.defaultTestLoader.loadTestsFromTestCase(Verification),unittest.defaultTestLoader.loadTestsFromTestCase(MultiVerification)]);result=unittest.TextTestRunner(verbosity=2).run(suite)
 report={'tests':result.testsRun,'passed':result.testsRun-len(result.failures)-len(result.errors),'failures':len(result.failures),'errors':len(result.errors),'mock_cases':len(MOCK),'mock_tool_calls':len(CALLS),'actual_api_calls':0,'runtime_root':str(ROOT),'python_prefix':sys.prefix,'playbook_loaded':any('playbook' in n.lower() for n in sys.modules),'cases':{n:{'status':r['status'],'denominator':r['denominator_records']} for n,r in RESULTS.items()}}
 (OUT/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');(OUT/'mock_calls.json').write_text(json.dumps(CALLS,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(report,ensure_ascii=False));return int(not result.wasSuccessful())


from phase3p import service_router as router,multi_service
from candidate import Registry,Runtime,Adapter,ScriptedProvider,canonical
from oracle import raw_values
MULTI={}
MULTI_CASES=[
 ('jeju','제주시 클린하우스 지역별 현황','COMPLETED',1294),
 ('hanlim','한림읍 클린하우스 등록 건수','COMPLETED',70),
 ('quality_short','한림읍 자료 품질','COMPLETED',70),
 ('A_TOTAL','서귀포시 클린하우스 등록 건수만 알려줘','COMPLETED',388),
 ('A_BY_REGION','서귀포시 지역별 클린하우스 등록 현황','COMPLETED',388),
 ('B_TOTAL','제주시 재활용도움센터 전체 건수','COMPLETED',116),
 ('B_BY_REGION','지역별 재활용도움센터 현황','COMPLETED',116),
 ('B_HOURS','재활용도움센터 운영시간','COMPLETED',116),
 ('C_POPULATION','제주 읍면동별 주민등록인구','COMPLETED',43),
 ('SOURCE_PARALLEL','제주시와 서귀포시 비교해줘','LIMITED',None),
 ('area','제주시 클린하우스 면적 합계','UNSUPPORTED',None),
 ('hours','서귀포시 클린하우스 운영시간','UNSUPPORTED',None),
 ('ratio','제주 인구 대비 클린하우스 등록 건수','UNSUPPORTED',None),
 ('map','서귀포시 지도','UNSUPPORTED',None),
 ('time','재활용도움센터 날짜별 변화','UNSUPPORTED',None),
 ('mixed','서귀포시 클린하우스 운영시간과 등록 건수를 모두 알려줘','UNSUPPORTED',None),
 ('ambiguous','자료 품질 분석','UNSUPPORTED',None),
 ('forged','source_id UNKNOWN 등록 건수','UNSUPPORTED',None),
 ('legacy_quantity','제주시 클린하우스 CCTV 설치 수 합계','COMPLETED',1294),
]
class MultiVerification(unittest.TestCase):
 def setUp(self):os.environ['ECOJEJU_MULTI_SOURCE_ENABLED']='true'
 def tearDown(self):os.environ['ECOJEJU_MULTI_SOURCE_ENABLED']='false';os.environ.pop('OPENAI_API_KEY',None)
 def test_00_catalogue_seven_metrics(self):
  reg=Registry();self.assertEqual(set(reg.specs),{'A_TOTAL','A_BY_REGION','B_TOTAL','B_BY_REGION','B_HOURS','C_POPULATION','SOURCE_PARALLEL'})
  self.assertEqual(len(reg.sources),4);self.assertEqual(len(router.catalogue()),4)
 def test_01_raw_oracle_seven(self):
  reg=Registry();oracle,_=raw_values();adapter=Adapter(reg)
  for mid in sorted(reg.specs):
   r=adapter.evaluate({'metric_id':mid,'source_ids':reg.source_ids(mid)});self.assertEqual(r['value'],oracle[mid])
  (OUT/'multi_numerical_oracle.json').write_text(json.dumps(oracle,ensure_ascii=False,indent=2))
 def test_02_quality_flags(self):
  r=router.run_analysis('지역별 재활용도움센터 현황');self.assertEqual(r['quality_counts'],dict(current_name_match=108,region_review=8,coordinate_review=2,date_review=1))
  self.assertEqual(sum(x['등록 행 수'] for x in r['tables']['rows']),116)
  pending=[x for x in r['tables']['source_rows'] if x['region_status']=='REVIEW_REQUIRED'];self.assertEqual(len(pending),8)
  self.assertTrue(all(x['crs_status']=='BLOCKED_CRS' for x in r['tables']['source_rows']))
 def test_03_dataset_path_relocation_is_real(self):
  import candidate
  for ref in candidate.INTEGRITY.contract()['input_snapshot']['raw_files']:
   self.assertFalse(Path(ref['path']).is_absolute());self.assertTrue((ROOT/ref['path']).is_file())
  with self.assertRaisesRegex(ValueError,'RC2_INPUT_PATH_OUTSIDE_PACKAGE'):candidate.INTEGRITY.verified_bytes({'path':'../OUTSIDE','size_bytes':0,'sha256':''})
 def test_04_unknown_source_rejected(self):
  reg=Registry()
  with self.assertRaises(ValueError):Adapter(reg).evaluate({'metric_id':'A_TOTAL','source_ids':['UNKNOWN']})
 def test_05_empty_provenance_rejected(self):
  reg=Registry();r=Adapter(reg).evaluate({'metric_id':'A_TOTAL','source_ids':reg.source_ids('A_TOTAL')});r['source_refs']=[]
  with self.assertRaises(ValueError):Adapter(reg).verify({'metric_id':'A_TOTAL','source_ids':reg.source_ids('A_TOTAL')},r)
 def test_06_result_mutation_and_question_scope(self):
  for path,value in [(('question',),'한림읍 등록 건수'),(('answer','unit'),'시간'),(('sources',0,'source_id'),'UNKNOWN'),(('conditions','region'),'한림읍')]:
   r=router.run_analysis('서귀포시 클린하우스 등록 건수');cur=r
   for key in path[:-1]:cur=cur[key]
   cur[path[-1]]=value;self.assertFalse(multi_service.validate(r))
   with self.assertRaises(ValueError):router.exports(r)
 def test_07_forged_finish_and_call_id(self):
  for decision in [[{'name':'catalogue','args':{}},{'name':'finish','args':{'result_id':'another-question'}}],[{'name':'catalogue','args':{},'call_id':'dup'},{'name':'evaluate','args':{'metric_id':'A_TOTAL','source_ids':Registry().source_ids('A_TOTAL')},'call_id':'dup'}]]:
   runtime=Runtime(provider=ScriptedProvider(decision));t=runtime.run('서귀포시 클린하우스 등록 건수');self.assertEqual(t['status'],'BLOCKED');self.assertFalse(runtime.validate(t)['valid'])
 def test_08_same_question_determinism(self):
  a=router.run_analysis('한림읍 자료 품질');b=router.run_analysis('한림읍 자료 품질')
  for key in ['tables','facts','conditions','denominator_records','status']:self.assertEqual(a[key],b[key])
 def test_09_offline_secret_and_network(self):
  self.assertNotIn('OPENAI_API_KEY',os.environ)
  with self.assertRaisesRegex(PermissionError,'RC2_SECRET_FILE_READ_BLOCKED'):(ROOT/'.env.local').read_text(encoding="utf-8")
  with self.assertRaisesRegex(RuntimeError,'RC2_OFFLINE_NETWORK_BLOCKED'):socket.getaddrinfo('api.openai.com',443)
 def test_10_approval_sqlite_replay_in_isolated_db(self):
  import tempfile
  from phase4p.approval import ApprovalLedger
  history=lambda:{f'ECOJEJU-LIVE-20261112-{n:02}':['과거 승인 사용 이력의 비민감 fixture'] for n in range(1,9)}
  scope={'model':'gpt-5.6-luna','max_calls':16,'max_output_tokens':600,'max_input_bytes':20000,'max_input_tokens':22000,'max_total_tokens':200000,'budget_usd':'0.20','case_ids':['normal','unsupported','comparison','quality','multistep']}
  with tempfile.TemporaryDirectory() as temp:
   ledger=ApprovalLedger.create(Path(temp)/'fixture.sqlite3',history)
   for n in range(1,9):
    with self.assertRaisesRegex(ValueError,'APPROVAL_PREVIOUSLY_USED'):ledger.reserve(f'ECOJEJU-LIVE-20261112-{n:02}',scope)
   aid='ECOJEJU-LIVE-20991231-91';ledger.authorize(aid,scope);eid=ledger.reserve(aid,scope);ledger.finish(eid,False)
   with self.assertRaisesRegex(ValueError,'APPROVAL_PREVIOUSLY_USED'):ApprovalLedger(ledger.path,history).reserve(aid,scope)
 def test_11_provider_cost_call_guard_preserved(self):
  cfg=LiveConfig(model='RC2_MOCK',live_approved=False,export_approved=False,max_calls=1)
  provider=ResponsesProvider(cfg,lambda *a:(_ for _ in ()).throw(AssertionError('MOCK_TRANSPORT_MUST_NOT_START')))
  with self.assertRaises(ValueError):provider.propose({},[],1)
 def test_12_no_live_entrypoint_or_operating_ledger(self):
  self.assertFalse((ROOT/'phase4p/live/approval_state/approvals.sqlite3').exists())
  self.assertFalse((ROOT/'local_run.py').exists());self.assertFalse((ROOT/'.env.local').exists())

def add_multi_tests():
 for i,(name,q,status,n) in enumerate(MULTI_CASES):
  def run(self,name=name,q=q,status=status,n=n):
   r=router.run_analysis(q);self.assertEqual((r['status'],r['denominator_records']),(status,n));MULTI[name]={'question':q,'status':r['status'],'denominator':r['denominator_records'],'metric_id':r.get('metric_id')}
   if r.get('_multi_source'):
    self.assertTrue(multi_service.validate(r));t=r['trace']
    if status=='UNSUPPORTED':self.assertFalse(t['calls']);self.assertFalse(r['facts'])
    else:self.assertEqual(t['calls'][0]['name'],'catalogue');self.assertEqual(t['calls'][-1]['name'],'finish');self.assertEqual(t['finish']['result_id'],t['results'][0]['result_id'])
   fs=router.exports(r);self.assertEqual(set(fs),{'analysis.csv','maintenance.csv','plan.json','trace.json','summary.md'})
   dest=OUT/'multi_exports'/name;dest.mkdir(parents=True,exist_ok=True)
   for fn,(_,data) in fs.items():(dest/fn).write_bytes(data)
   tr=json.loads(fs['trace.json'][1]);intent=tr.get('candidate_query_intent') or tr.get('query_intent')
   if r.get('_multi_source'):
    self.assertIsInstance(intent,dict);self.assertEqual(intent['original_question'],q)
   else:self.assertEqual(tr['question'],q)
   if name=='quality_short':self.assertEqual(r['tables']['quality_summary'][0]['값'],1)
  setattr(MultiVerification,f'test_case_{i:02}_{name}',run)
add_multi_tests()
_old_main=main
def main(output):
 code=_old_main(output)
 (OUT/'multi_cases.json').write_text(json.dumps(MULTI,ensure_ascii=False,indent=2))
 return code
# Candidate B: 기존54건은 그대로 두고 독립 승인된 의미 계약 검사를 추가한다.
from phase3p import provider_runtime as BNative,product_experience as BX
BPAIR='제주시와 서귀포시 클린하우스 등록 현황을 각각 분석하고 자료 기준 시점과 정의 차이를 설명해 줘.'
def b01(self):
 for scope in ['2024년','2025년','1999년','2030년','24년','8월','작년','올해','최근3년','겨울','지금운영','연도별추이']:
  with self.subTest(scope=scope):
   r=BNative.run_selected(scope+' 제주시와 서귀포시 환경 관리가 더 좋아?',True,mode='OFFLINE');e=BX.prepare(r,'OFFLINE')
   self.assertEqual(r['status'],'UNSUPPORTED');self.assertIn('REQUESTED_TIME_SCOPE_NOT_SUPPORTED',r['query_intent']['unsupported_requirements']);self.assertIsNone(e['related']);self.assertFalse(e['cards'])
def b02(self):
 for q in ['두 도시 자료의 차이점은?','두 도시 데이터의 기준 날짜가 달라?','각각의 클린하우스 등록 현황 알려줘']:
  r=BNative.run_selected(q,True,mode='OFFLINE');self.assertEqual(r['status'],'UNSUPPORTED');self.assertFalse(BX.prepare(r,'OFFLINE')['cards'])
def b03(self):
 prior=BNative.run_selected(BPAIR,True,mode='OFFLINE')
 for q in ['두 도시 데이터의 기준 날짜가 달라?','각각의 클린하우스 등록 현황 알려줘','비교할 수 있는 내용만 정리해 줘','자료의 차이를 표로 보여줘']:
  r=BNative.run_selected(q,True,mode='OFFLINE',context_result=prior);self.assertEqual((r['status'],r['metric_id']),('LIMITED','SOURCE_PARALLEL'));self.assertEqual(r['query_intent']['conversation_context']['run_id'],prior['query_id']);self.assertEqual(r['question'],q)
def b04(self):
 prior=BNative.run_selected(BPAIR,True,mode='OFFLINE');prior['sources'][0]['source_id']='UNKNOWN'
 with self.assertRaises(ValueError):BNative.run_selected('두 도시 자료의 차이점은?',True,mode='OFFLINE',context_result=prior)
def b05(self):
 prior=BNative.run_selected(BPAIR,True,mode='OFFLINE')
 for q in ['두 도시 2024년 등록 현황','두 도시 인구당 시설 비율 비교','두 도시 한림읍 등록 현황']:
  r=BNative.run_selected(q,True,mode='OFFLINE',context_result=prior);self.assertEqual(r['status'],'UNSUPPORTED');self.assertFalse(r['trace']['results'])
def b06(self):
 r=BNative.run_selected(BPAIR,True,mode='MOCK_LIVE');e=BX.prepare(r,'MOCK_LIVE');self.assertEqual(e['primary_provider']['actual_api_requests'],0);self.assertEqual(e['primary_provider']['configured_provider'],'MOCK_LIVE');self.assertEqual(e['primary_provider']['provider_requests'],3)
def b07(self):
 r=BNative.run_selected('제주시와 서귀포시 중 어디가 환경 관리 수준이 더 우수해?',True,mode='OFFLINE');e=BX.prepare(r,'OFFLINE');files=BX.exports(r,e);plan=json.loads(files['plan.json'][1]);trace=json.loads(files['trace.json'][1]);a=plan['answer_experience']['supplementary_analyses'][0];b=trace['answer_experience']['supplementary_analyses'][0]
 self.assertNotIn('trace',a);self.assertEqual(a['query_id'],b['trace']['run_id']);self.assertEqual(a['trace_reference']['canonical_sha256'],hashlib.sha256(BX.canonical(b['trace']).encode()).hexdigest());self.assertLess(len(files['plan.json'][1]),50000);self.assertFalse(list(csv.DictReader(io.StringIO(files['analysis.csv'][1].decode('utf-8-sig')))))
def b08(self):
 r=BNative.run_selected(BPAIR,True,mode='OFFLINE');e=BX.prepare(r,'OFFLINE');e['cards'][0]['value']=0
 with self.assertRaises(ValueError):BX.exports(r,e)
def b09(self):
 r=BNative.run_selected(BPAIR,True,mode='OFFLINE');e=BX.prepare(r,'OFFLINE');self.assertEqual([c['value'] for c in e['cards']],[1294,388]);self.assertEqual([c['detail'][:10] for c in e['cards']],['2025-12-24','2024-08-23']);self.assertEqual(r['status'],'LIMITED')
def b10(self):
 r=BNative.run_selected('한림읍 클린하우스 자료 품질',True,mode='OFFLINE');e=BX.prepare(r,'OFFLINE');self.assertEqual(e['cards'][0]['value'],70);self.assertTrue(any(c['value']==1 for c in e['cards']));self.assertEqual(set(BX.exports(r,e)),{'analysis.csv','maintenance.csv','plan.json','trace.json','summary.md'})
def b11(self):
 r=BNative.run_selected('서귀포시 클린하우스 등록 현황',True,mode='OFFLINE')
 with self.assertRaises(ValueError):BX.prepare(r,'LIVE')
def b12(self):
 prior=BNative.run_selected('제주시 클린하우스 등록 현황',True,mode='OFFLINE');r=BNative.run_selected('두 도시 자료의 차이점은?',True,mode='OFFLINE',context_result=prior);self.assertEqual(r['status'],'UNSUPPORTED');self.assertNotIn('conversation_context',r['query_intent'])
for i,f in enumerate([b01,b02,b03,b04,b05,b06,b07,b08,b09,b10,b11,b12],1):setattr(MultiVerification,'test_b_contract_'+str(i).zfill(2),f)

if __name__=='__main__':raise SystemExit(main(ROOT/'outputs/verification'))
