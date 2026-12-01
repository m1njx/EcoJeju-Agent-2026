"""실제 CSV·Agent 연결과 내보내기 검증. 기대값은 별도 CSV 파싱으로 계산한다."""
import builtins
import csv
import io
import json
import subprocess
import sys
from pathlib import Path
import pytest
from phase3p import service as s
from ecojeju_agent.validation import digest


@pytest.fixture(scope='module')
def raw():
    core = json.loads((s.ROOT / 'data_governance/dacon_reply_20261112/DATA_PROVENANCE_MANIFEST_APPROVED.json').read_text())['core_candidate']
    return list(csv.DictReader(io.StringIO((s.ROOT / core['download']['local_path']).read_bytes().decode('cp949'))))


def test_region_chart_and_total(raw):
    result = s.run_analysis(s.EXAMPLES[0])
    from collections import Counter
    expected = Counter(r['읍면동 명'] for r in raw)
    assert result['status'] == 'COMPLETED'
    assert {r['구분']: r['등록 행 수'] for r in result['tables']['rows']} == expected
    assert result['denominator_records'] == sum(expected.values())


def test_quality_example_filter_and_name(raw):
    result = s.run_analysis(s.EXAMPLES[1])
    selected = [r for r in raw if r['읍면동 명'] == '한림읍']
    assert result['status'] == 'COMPLETED' and result['normalization']
    assert result['denominator_records'] == len(selected) == 70
    facts = {f['label']: f['value'] for f in result['facts']}
    assert facts['단지명 빈칸'] == sum(not r['단지 명'].strip() for r in selected) == 1
    assert all(raw[r['원본 행 순번'] - 1]['읍면동 명'] == '한림읍' for r in result['tables']['maintenance'])


@pytest.mark.parametrize('q', ['제주시 클린하우스 면적 합계', '한림읍 등록 건수와 인구 합계를 알려줘', '제주시 CCTV 설치 수와 시설 면적을 분석해줘'])
def test_unsupported_metric_never_replaced(q):
    r = s.run_analysis(q)
    assert r['status'] == 'UNSUPPORTED'
    assert not r['facts'] and not r['tables']['rows'] and r['denominator_records'] is None


def test_seogwipo_not_silently_compared():
    r = s.run_analysis(s.EXAMPLES[2])
    assert r['status'] == 'LIMITED'
    assert any(e.get('status') == 'DATA_UNAVAILABLE' for e in r['agent_trace']['events'])
    assert any('서귀포시' in text for text in r['limitations'])
    assert any(e.get('type') == 'replan' for e in r['agent_trace']['events'])
    assert all(ref['source_id'].startswith('portal:15110514:') for ref in r['tables']['source_rows'])


@pytest.mark.parametrize('question,status', [('', 'INVALID_QUESTION'), ('가짜읍 등록 건수', 'NEEDS_CLARIFICATION'),
                                           ('__import__("os")', 'BLOCKED'), ('SELECT * FROM data', 'BLOCKED')])
def test_bad_input(question, status):
    r = s.run_analysis(question)
    assert r['status'] == status and not r['tables']['rows']


def test_quality_global_definitions(raw):
    r = s.run_analysis('제주시 자료 품질')
    vals = {f['label']: f['value'] for f in r['facts']}
    assert vals == {'단지명 빈칸': 4, '완전 중복 초과': 3, '원문 식별키 중복 의심': 18, '공백 정규화 후보': 11}
    assert len(raw) == r['denominator_records']


def test_export_files_actual_bytes_and_source_refs(tmp_path, raw):
    r = s.run_analysis(s.EXAMPLES[1])
    files = s.exports(r)
    for name, (_, content) in files.items():
        p = tmp_path / name
        p.write_bytes(content)
        assert p.stat().st_size > 0
    rows = list(csv.DictReader(io.StringIO(files['maintenance.csv'][1].decode('utf-8-sig'))))
    assert rows and any(row['사유 코드'] == 'blank' and row['컬럼'] == '단지 명' for row in rows)
    for row in rows:
        assert raw[int(row['원본 행 순번']) - 1]['읍면동 명'] == '한림읍'
        assert row['원본 SHA-256'] == r['data']['sha256']
    assert json.loads(files['trace.json'][1])['agent_trace'] == r['agent_trace']
    assert json.loads(files['plan.json'][1])['plan'] == r['agent_trace']['plan']
    assert '분모(등록 행): 70' in files['summary.md'][1].decode()


def test_replay_same_plan_and_numbers():
    a, b = (s.run_analysis(s.EXAMPLES[0]) for _ in range(2))
    assert a['execution_sha256'] == b['execution_sha256']
    assert a['conditions'] == b['conditions'] and a['denominator_records'] == b['denominator_records']


def test_trace_digest_preserved_and_current_go_separate():
    r = s.run_analysis(s.EXAMPLES[0])
    trace = dict(r['agent_trace']); stored = trace.pop('trace_sha256')
    assert stored == digest(trace)
    assert r['current_data_gate'] == 'GO' and trace['official_data_gate'] == 'NO_GO'
    assert r['ui_independent_review'] == 'PENDING_REVIEW'
    assert [e['tool'] for e in trace['events'] if 'tool' in e] == ['catalogue', 'aggregate']


def test_no_secret_in_any_export(monkeypatch):
    monkeypatch.setenv('ECOJEJU_LLM_API_KEY', 'DUMMY_KEY_NEVER_USE_1234')
    r = s.run_analysis('authorization: Bearer DUMMY_BEARER_9876')
    for _, content in s.exports(r).values():
        assert b'DUMMY_BEARER_9876' not in content and b'DUMMY_KEY_NEVER_USE_1234' not in content


def test_map_denied_despite_coordinate_numbers():
    r = s.run_analysis('제주시 좌표 오류 품질')
    assert r['map']['usable'] is False and r['data']['crs'] == 'UNKNOWN'
    assert any('좌표' in f['label'] for f in r['facts'])


def test_no_api_key_no_network(monkeypatch):
    import urllib.request
    monkeypatch.delenv('ECOJEJU_LLM_API_KEY', raising=False)
    monkeypatch.setattr(urllib.request, 'urlopen', lambda *a, **k: pytest.fail('외부 네트워크 금지'))
    r = s.run_analysis(s.EXAMPLES[0])
    assert r['agent_trace']['provider_kind'] == 'OFFLINE_RULE_BASELINE'
    assert r['live_status'] == 'LIVE_SMOKE_TEST_PENDING'


def test_playbook_import_forbidden_basic_analysis(monkeypatch):
    original = builtins.__import__
    def block(name, *args, **kwargs):
        if name.startswith('competition_playbook'):
            raise ImportError('Playbook 사용 불가 fixture')
        return original(name, *args, **kwargs)
    monkeypatch.setattr(builtins, '__import__', block)
    assert s.run_analysis(s.EXAMPLES[0])['status'] == 'COMPLETED'


def test_csv_formula_guard():
    body = s.csv_bytes([{'값': '=cmd()', '다음': ' @SUM(1)'}], ['값']).decode('utf-8-sig')
    row = next(csv.DictReader(io.StringIO(body)))
    assert row['값'].startswith("'=") and row['다음'].startswith("' ")


def test_empty_tables_export_has_header():
    r = s.run_analysis('제주시 클린하우스 면적 합계')
    rows = list(csv.DictReader(io.StringIO(s.exports(r)['analysis.csv'][1].decode('utf-8-sig'))))
    assert rows == []


def test_phrase_does_not_remove_unknown_metric():
    registry, *_ = s.load_context()
    q = '한림읍 면적에서 확인이 필요한 기록을 찾아줘'
    forwarded, reason = s.normalize_question(q, registry)
    assert forwarded == q and reason is None


def test_mismatched_approval_fails_closed(monkeypatch):
    original = s.default_registry
    def modified():
        registry = original()
        registry.entries.clear()
        return registry
    monkeypatch.setattr(s, 'default_registry', modified)
    with pytest.raises(ValueError):
        s.load_context()


def test_source_hash_binding_fails_closed(monkeypatch):
    from dataclasses import replace
    from ecojeju_agent.tools import Registry
    original = s.default_registry
    def changed():
        registry = original()
        entries = [replace(e, dataset=replace(e.dataset, sha256='0'*64)) if e.dataset else e
                   for e in registry.entries.values()]
        return Registry(entries)
    monkeypatch.setattr(s, 'default_registry', changed)
    with pytest.raises(s.UIError, match='APPROVAL_BINDING_MISMATCH'):
        s.run_analysis(s.EXAMPLES[0])


def test_forged_capture_not_accepted_even_with_matching_receipt():
    from copy import deepcopy
    from ecojeju_agent.contracts import AgentError
    registry, ds, *_ = s.load_context()
    args = {'source_id': ds.metadata.source_id}
    result = deepcopy(ds.aggregate())
    result['payload']['record_count'] += 1
    recorder = s.RecordingDispatcher(registry)
    recorder.records = [('aggregate', args, result)]
    fake_trace = {'results': [{'tool': 'aggregate', 'result_sha256': result['result_sha256']}]}
    with pytest.raises(AgentError):
        s.accepted_results(fake_trace, recorder)


def test_coordinate_states_and_references_propagated(raw):
    r = s.run_analysis('한림읍 좌표 오류 품질')
    states = r['tables']['coordinates']
    assert sum(row['등록 행 수'] for row in states) == r['denominator_records'] == 70
    for row in states:
        for ordinal in row['원본 행 참조'].split(','):
            assert raw[int(ordinal)-1]['읍면동 명'] == '한림읍'
