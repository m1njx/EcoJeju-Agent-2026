"""원본 읽기 전용 회귀·오류·경계 테스트. 합성 입력은 메모리에서만 사용한다."""
from pathlib import Path
import ast, csv, hashlib, io, json, sys, unittest
BASE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(BASE/'scripts'))
import prepare
from acquire import validate_csv, parse_api

class DataTests(unittest.TestCase):
    def test_original_integrity(self):
        before=json.loads((BASE/'evidence/inventory_before.json').read_text())
        self.assertEqual(prepare.digest(Path(before['raw_path'])),before['sha256'])
        for name,digest in before['existing_files'].items():
            self.assertEqual(prepare.digest(Path(before['shared_raw_dir'])/name),digest)

    def test_new_raw_integrity_and_official_identity(self):
        m=json.loads((BASE/'RAW_FILE_MANIFEST.json').read_text())
        for e in m['datasets']:
            self.assertIn('https://www.data.go.kr/data/'+e['dataset_id'],e['source_url'])
            if e['status']!='DOWNLOADED_VALIDATED': continue
            p=Path(e['raw_path']);self.assertEqual(p.parent,Path(m['shared_raw_dir']))
            self.assertEqual(p.stat().st_size,e['size_bytes']);self.assertEqual(prepare.digest(p),e['sha256'])
            meta=json.loads((BASE/'evidence'/f"{e['dataset_id']}_download_metadata.json").read_text())
            self.assertEqual(meta['dataSetFileDetailInfo']['publicDataPk'],e['dataset_id'])
            self.assertIn(meta['atchFileId'],e['final_url'])
            columns,rows=prepare.read_csv(p,e['encoding']);self.assertEqual(len(rows),e['rows']);self.assertEqual(columns,e['columns'])

    def test_format_errors_not_data(self):
        for content in (b'<!DOCTYPE html><html>login</html>',b'<html>error</html>',b'<?xml version="1.0"?>',b'a,b\n1\n'):
            with self.assertRaises(ValueError):validate_csv(content)

    def test_encoding_roundtrip(self):
        data='지역,수\n한림읍,0\n'.encode('cp949')
        enc,table=validate_csv(data);self.assertEqual(enc,'cp949');self.assertEqual(table[1],['한림읍','0'])

    def test_missing_not_zero(self):
        self.assertIsNone(prepare.integer(''));self.assertEqual(prepare.integer('0'),0)
        p=prepare.profile(['수'],[{'수':''},{'수':'0'},{'수':'-1'}],['수'])
        self.assertEqual(p['fields']['수']['missing'],1);self.assertEqual(p['fields']['수']['zero_count'],1)

    def test_region_no_heuristic_merges(self):
        self.assertNotEqual(prepare.normalize('일도1동'),prepare.normalize('일도일동'))
        self.assertNotEqual(prepare.normalize('중문동'),prepare.normalize('중앙동'))
        self.assertEqual(prepare.normalize(' 한림읍 '),'한림읍')

    def test_date_validation(self):
        self.assertTrue(prepare.valid_date('2026-10-31'));self.assertFalse(prepare.valid_date('2026-02-30'))

    def test_duplicate_candidate_not_deletion(self):
        rows=[{'지역':'A','주소':'같은 주소','위치':'1'},{'지역':'A','주소':'같은 주소','위치':'2'}]
        self.assertEqual(len(prepare.duplicate_groups(rows,['주소'])),1)
        self.assertEqual(prepare.duplicate_groups(rows,['지역','주소','위치']),[])
        self.assertEqual(len(rows),2)

    def test_population_semantics_synthetic(self):
        profile=json.loads((BASE/'profiles/3033254.json').read_text())
        manifest=json.loads((BASE/'RAW_FILE_MANIFEST.json').read_text())
        entry=next(e for e in manifest['datasets'] if e['dataset_id']=='3033254')
        _,rows=prepare.read_csv(Path(entry['raw_path']),entry['encoding']);row=dict(rows[0])
        self.assertEqual(prepare.population_issues(row),[])
        row['전체 당월인구수']=str(int(row['전체 당월인구수'])+1)
        flags=prepare.population_issues(row);self.assertTrue(any(x.startswith('SEX_SUM') for x in flags));self.assertTrue(any(x.startswith('MONTH_DELTA') for x in flags))
        self.assertFalse(any(f.startswith(('SEX_SUM:','MONTH_DELTA:','INVALID_NUMBER:','NEGATIVE_POPULATION:'))
                             for issue in profile['semantic_issue_rows'] for f in issue['flags']))

    def test_traceability_and_row_conservation(self):
        manifest=json.loads((BASE/'RAW_FILE_MANIFEST.json').read_text())
        for ident,filename in [('15056472','seogwipo_cleanhouse_normalized.csv'),('3033254','population_national_normalized.csv')]:
            e=next(x for x in manifest['datasets'] if x['dataset_id']==ident)
            columns,raw=prepare.read_csv(Path(e['raw_path']),e['encoding'])
            _,processed=prepare.read_csv(BASE/'processed'/filename,'utf-8')
            self.assertEqual(len(raw),len(processed))
            for i,(r,p) in enumerate(zip(raw,processed),1):
                self.assertEqual({c:p[c] for c in columns},r)
                self.assertEqual(p['source_row'],str(i));self.assertEqual(p['source_sha256'],e['sha256'])

    def test_guarded_mapping(self):
        p=json.loads((BASE/'profiles/region_mapping_summary.json').read_text())
        self.assertEqual(p['exact_name_matches'],43);self.assertEqual(p['unmapped'],[])
        self.assertFalse(p['per_1000_calculated']);self.assertFalse(p['temporal_boundary_history_verified'])
        _,rows=prepare.read_csv(BASE/'processed/population_jeju_normalized.csv','utf-8')
        self.assertEqual(len({(r['시군구명'],r['읍면동명']) for r in rows}),43)
        self.assertEqual(len({r['행정기관코드'] for r in rows}),43)
        for row in rows:
            self.assertTrue(row['행정기관코드'].startswith({'제주시':'50110','서귀포시':'50130'}[row['시군구명']]))
            self.assertEqual(row['quality_flags'],'');self.assertGreater(int(row['전체 당월인구수']),0)

    def test_auth_error_not_empty_dataset(self):
        manifest=json.loads((BASE/'RAW_FILE_MANIFEST.json').read_text())
        b=next(e for e in manifest['datasets'] if e['dataset_id']=='15109194')
        self.assertEqual(b['status'],'BLOCKED_AUTH');self.assertIsNone(b['rows'])
        with self.assertRaises(RuntimeError):parse_api(b'{"header":{"resultCode":"30"}}')
        error=json.loads((BASE/'evidence/15109194_http_error.txt').read_text())
        self.assertEqual(error['OpenAPI_ServiceResponse']['cmmMsgHeader']['returnReasonCode'],'30')

    def test_offline_output_guard(self):
        with self.assertRaises(AssertionError): prepare.write_csv(BASE/'forbidden.csv',[{'x':'y'}])
        tree=ast.parse((BASE/'scripts/prepare.py').read_text())
        # 정제기에는 네트워크/쉘/앱 import가 없어야 한다.
        names=[n.names[0].name for n in ast.walk(tree) if isinstance(n,ast.Import)]
        self.assertFalse(set(names)&{'subprocess','requests','urllib','streamlit','openai'})

    def test_determinism_twice(self):
        first=prepare.prepare();second=prepare.prepare();self.assertEqual(first,second)
        prepare.write_json(BASE/'evidence/determinism.json',{'runs':2,'identical':first==second,'output_sha256':second})

if __name__=='__main__':unittest.main(verbosity=2)
