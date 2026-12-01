from dataclasses import replace
from pathlib import Path
import json
from ecojeju.engine import compare, QUALITY_TERMS
from ecojeju.jeju import load_jeju
from verification import run_analysis


def test_empty_page_preserves_denominator(synthetic):
    r=synthetic.query(offset=100)
    assert r['status']=='OK' and r['denominator_records']==8
    assert r['payload']['page_empty'] is True and r['payload']['returned_records']==0
    assert synthetic.query()['payload']['page_empty'] is False


def test_structural_and_semantic_separate(synthetic):
    ds=load_jeju();r=compare(ds,ds)
    assert r['payload']['structural_identity'] is True
    assert r['payload']['semantic_comparability']=='CONDITIONAL'
    assert compare(ds,synthetic)['payload']['structural_identity'] is False
    changed=replace(ds,metadata=replace(ds.metadata,observation_unit='unique_facility'))
    r=compare(ds,changed)
    assert r['payload']['structural_identity'] is True and r['decision']=='NOT_COMPARABLE'


def test_standard_terms():
    p=load_jeju().quality()['payload']
    assert p['terminology']==QUALITY_TERMS
    assert p['fields']['단지 명']['states']['blank']['count']==4
    assert p['exact_duplicate_excess_records']==3
    assert len(p['suspected_identity_groups'])==18
    assert len(p['whitespace_identity_groups'])==11


def test_oracle_without_playbook(tmp_path,monkeypatch):
    root=Path(__file__).resolve().parents[2]
    before={'phase0':run_analysis.snapshot(root/'phase0'),'playbook_v4':{}}
    baseline=tmp_path/'before.json';baseline.write_text(json.dumps(before))
    monkeypatch.setattr(run_analysis,'OUT',tmp_path/'out')
    monkeypatch.setattr(run_analysis,'PLAYBOOK',tmp_path/'not-installed')
    run_analysis.run(preservation_baseline=baseline)
    summary=json.loads((tmp_path/'out/summary.json').read_text())
    assert summary['oracle_pass']==46 and summary['oracle_fail']==0
    assert summary['playbook_status']=='SKIP'
    assert json.loads((tmp_path/'out/playbook_usage.json').read_text())['status']=='SKIP'


def test_optional_import_failure_is_skip(monkeypatch):
    import builtins
    original=builtins.__import__
    def guarded(name,*args,**kwargs):
        if name=='pandas':raise ImportError('의존성 부재 모의')
        return original(name,*args,**kwargs)
    monkeypatch.setattr(builtins,'__import__',guarded)
    result=run_analysis.playbook_review(load_jeju(),{},lambda *args:None,run_analysis.PLAYBOOK)
    assert result['status']=='SKIP'
