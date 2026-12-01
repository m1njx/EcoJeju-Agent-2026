"""지표별 실제 집계와 오용·증거누락 차단. 실데이터는 읽기 전용."""
from pathlib import Path
import sys,unittest,copy,collections
from unittest.mock import patch
sys.dont_write_bytecode=True
BASE=Path(__file__).resolve().parents[1];sys.path.insert(0,str(BASE/'scripts'))
import metrics as m

class MetricTests(unittest.TestCase):
    def test_raw_hash_and_input_integrity(self):
        snap=m.validate_inputs();self.assertEqual(len(snap['raw_files']),5)
        for e in snap['raw_files']:self.assertEqual(m.digest(Path(e['path'])),e['sha256'])
    def test_bad_hash_rejected_without_touching_raw(self):
        snap=copy.deepcopy(m.read(BASE/'INPUT_SNAPSHOT.json'));snap['files'][0]['sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'INPUT_INTEGRITY_BLOCKED'):m.validate_inputs(snap)
    def test_A_total(self):self.assertEqual(m.evaluate('A_TOTAL')['value']['registered_records'],388)
    def test_A_distribution_independent_raw_count(self):
        source=next(e for e in m.read(BASE/'INPUT_SNAPSHOT.json')['raw_files'] if e['dataset_id']=='15056472')
        expected=dict(collections.Counter(r['읍면동'] for r in m.load_csv(Path(source['path']))))
        value=m.evaluate('A_BY_REGION')['value'];self.assertEqual(value['regions'],expected);self.assertEqual(len(expected),17);self.assertEqual(sum(expected.values()),388)
    def test_B_total_not_filtered_by_quality(self):
        value=m.evaluate('B_TOTAL')['value'];self.assertEqual(value,{'registered_records':116,'unique_dataCd':116})
    def test_B_region_pending_bucket(self):
        value=m.evaluate('B_BY_REGION')['value'];self.assertEqual(value['exact_records'],108);self.assertEqual(value['REVIEW_REQUIRED'],8)
        self.assertEqual(value['exact_current_name_regions']['연동'],1);self.assertEqual(value['pending_source_records'],list(range(39,47)))
        self.assertEqual(sum(value['exact_current_name_regions'].values())+value['REVIEW_REQUIRED'],116);self.assertFalse(value['alias_applied'])
    def test_C_population_not_delta(self):
        value=m.evaluate('C_POPULATION')['value'];self.assertEqual(value['regions'],43)
        self.assertEqual(value['city_totals'],{'제주시':483966,'서귀포시':178151})
        self.assertEqual(len({r['administrative_code'] for r in value['rows']}),43)
        for row in value['rows']:
            self.assertEqual(row['reference_date'],'2026-10-31');self.assertEqual(row['current_total'],row['current_male']+row['current_female']);self.assertGreater(row['current_total'],0)
    def test_B_hours_original_only(self):
        value=m.evaluate('B_HOURS')['value'];self.assertEqual(len(value['original_text_frequency']),8)
        self.assertEqual(value['original_text_frequency']['24시간'],3);self.assertEqual(sum(value['original_text_frequency'].values()),116);self.assertFalse(value['live_open_inferred'])
    def test_parallel_not_equivalent(self):
        value=m.evaluate('SOURCE_PARALLEL')['value'];self.assertEqual([r['registered_records'] for r in value['series']],[1294,388])
        self.assertEqual(value['comparison_type'],'PARALLEL_DISPLAY_ONLY');self.assertFalse(value['sum_or_rank_allowed'])
    def test_blacklist_and_unknown_closed(self):
        for name in m.BLACKLIST|{'UNLISTED_METRIC','arbitrary_query'}:
            with self.assertRaisesRegex(ValueError,'METRIC_NOT_ALLOWLISTED'):m.evaluate(name)
    def test_each_required_evidence_missing(self):
        for name in m.REQUIRED:
            evidence=m.evidence_bundle();del evidence[name]
            with self.assertRaisesRegex(ValueError,'REQUIRED_EVIDENCE_MISSING'):m.evaluate('A_TOTAL',evidence)
    def test_fabricated_evidence_reference_rejected(self):
        evidence=m.evidence_bundle();evidence['qa_verdict']='fabricated'
        with self.assertRaisesRegex(ValueError,'EVIDENCE_REFERENCE_MISMATCH'):m.evaluate('A_TOTAL',evidence)
    def test_map_block_on_other_114_rows_too(self):
        data=m.datasets();data['B'][0]['coordinate_audit']['map_pin_enabled']=True
        with self.assertRaisesRegex(ValueError,'COORDINATE_GATE_BLOCKED'):m.validate_flags(data)
    def test_date_block_on_other_115_rows_too(self):
        data=m.datasets();data['B'][0]['date_audit']['semantic_order_status']='APPROVED'
        with self.assertRaisesRegex(ValueError,'DATE_GATE_BLOCKED'):m.validate_flags(data)
    def test_alias_autoapply_rejected(self):
        data=m.datasets();data['B'][38]['region_audit']['normalized_region']='연동'
        with self.assertRaisesRegex(ValueError,'ALIAS_GATE_BLOCKED'):m.validate_flags(data)
    def test_missing_quality_flags_rejected(self):
        for record,error in [(59,'COORDINATE_FLAG_MISSING'),(115,'DATE_FLAG_MISSING'),(38,'ALIAS_FLAG_MISSING')]:
            data=m.datasets();data['B'][record]['quality_flags']=[]
            with self.assertRaisesRegex(ValueError,error):m.validate_flags(data)
    def test_does_not_enable_population_ratio(self):
        data=m.datasets();data['A'][0]['per_1000_enabled']=True
        with self.assertRaisesRegex(ValueError,'BOUNDARY_GATE_BLOCKED'):m.validate_flags(data)
    def test_failure_disposition_preserves_both_FAIL(self):
        disp=m.read(BASE/'evidence/failure_disposition.json')
        self.assertEqual(disp['coordinates']['primary_class'],'B');self.assertEqual(disp['dates']['primary_class'],'C')
        self.assertEqual(disp['coordinates']['secondary_classes'],['D']);self.assertEqual(disp['dates']['secondary_classes'],['D'])
        self.assertTrue(all(row['상태']=='FAIL' for row in disp['original_tests']))
        data=m.datasets()['B'];self.assertEqual([r['original']['dataCd'] for r in data if not r['coordinate_audit']['within_jeju_screen']],['782','802'])
        self.assertEqual([r['original']['dataCd'] for r in data if r['date_audit']['installation_after_registration']],['838'])
    def test_all_candidate_status_not_main_ready(self):
        specs=m.read(BASE/'METRIC_WHITELIST_PROPOSAL.json')['metrics'];self.assertEqual({r['metric_id'] for r in specs},m.ALLOWED)
        for r in specs:self.assertEqual(r['readiness'],'CANDIDATE_READY_FOR_QA');self.assertFalse(r['MAIN_INTEGRATION_READY'])
        for s in m.read(BASE/'SOURCE_REGISTRY_CANDIDATES.json')['candidates']:self.assertFalse(s['MAIN_INTEGRATION_READY']);self.assertEqual(s['data_gate'],'CANDIDATE_DATA')
    def test_spec_hash_and_required_notice(self):
        for r in m.read(BASE/'METRIC_WHITELIST_PROPOSAL.json')['metrics']:
            self.assertTrue(r['required_user_notice']);self.assertTrue(r['formula']);self.assertTrue(r['required_evidence'])
            for s in r['source_refs']:
                for raw in s['raw_files']:self.assertEqual(m.digest(Path(raw['path'])),raw['sha256'])
                if s.get('processed_file'):self.assertEqual(m.digest(Path(s['processed_file']['path'])),s['processed_file']['sha256'])
    def test_trace_original_preserved(self):
        for label,rows in m.datasets().items():
            cache={}
            for row in rows:
                src=row['source'];p=Path(src['file'])
                if label=='B':continue # evaluate가 원문2페이지와 original을전수대조한다.
                if str(p) not in cache:cache[str(p)]=m.load_csv(p)
                self.assertEqual(row['original'],cache[str(p)][src['source_row']-1])
    def test_determinism_twice(self):
        first=m.run();second=m.run();self.assertEqual(first,second)
        m.save(BASE/'evidence/determinism.json',{'runs':2,'identical':True,'output_sha256':second})

if __name__=='__main__':unittest.main(verbosity=2)
