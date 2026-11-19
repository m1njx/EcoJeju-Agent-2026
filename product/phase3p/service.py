"""검증된 Agent/Engine과 UI를 잇는 읽기 전용 어댑터."""
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
for package in ('phase1p', 'phase2p'):
    path = str(ROOT / package)
    if path not in sys.path:
        sys.path.insert(0, path)

from ecojeju_agent.factory import default_registry
from ecojeju_agent.runtime import Agent
from ecojeju_agent.tools import Dispatcher
from ecojeju_agent.interpreter import interpret, sanitize, redact
from ecojeju_agent.validation import verify_result, semantic_digest

EXAMPLES = (
    '제주시 클린하우스 지역별 등록 현황을 보여줘.',
    '한림읍 클린하우스 자료에서 확인이 필요한 기록을 찾아줘.',
    '제주시와 서귀포시를 비교해줘.',
)
MODE = '오프라인 · 규칙 기반 해석 + 실제 데이터 계산'
MAP_REASON = '공식 CRS와 변환 근거가 확인되지 않아 지도 핀을 표시하지 않습니다. 좌표의 수치 범위 통과는 위치 정확도 검증이 아닙니다.'
STATUS_LABELS = {
    'COMPLETED': '분석 완료', 'LIMITED': '비교·판단 제한 / 대안 분석',
    'UNSUPPORTED': '지원하지 않는 분석', 'NEEDS_CLARIFICATION': '질문 확인 필요',
    'BLOCKED': '안전 정책에 따라 중단', 'DATA_UNAVAILABLE': '입력 자료 없음',
    'INVALID_QUESTION': '질문을 입력해 주세요',
}
REASONS = {
    'blank': '빈칸', 'unknown_token': '미상 표기', 'column_absent': '컬럼 부재',
    'invalid_type': '자료형 오류', 'invalid_count': '수량 형식 오류',
    'invalid_date': '날짜 형식 오류', 'non_finite': '비유한 숫자',
    'invalid_unit': '단위 검토', 'exact_duplicate': '완전 일치 중복 그룹',
    'suspected_identity_duplicate': '원문 식별키 중복 의심',
    'whitespace_identity_candidate': '공백 정규화 후보',
    'shared_coordinate': '동일 좌표 그룹', 'missing_or_invalid': '좌표 결측·오류',
    'outside_global_range': '좌표 전역 범위 밖', 'outside_review_bounds': '좌표 검토 범위 밖',
}


class UIError(ValueError):
    def __init__(self, code):
        self.code = code
        super().__init__(code)


def load_context():
    """캐시하지 않는다. 매 실행마다 승인·파일 hash·schema를 다시 검사한다."""
    current = json.loads((ROOT / 'development_policy/DATA_APPROVAL_CURRENT.json').read_text(encoding="utf-8"))
    if current.get('official_data_gate') != 'GO':
        raise UIError('DATA_GATE_NOT_GO')
    # 파일 경로는 사용자 입력으로 받지 않는 고정 프로젝트 증거다.
    manifest = json.loads((ROOT / 'data_governance/dacon_reply_20261112/DATA_PROVENANCE_MANIFEST_APPROVED.json').read_text(encoding="utf-8"))
    core = manifest['core_candidate']
    registry = default_registry()  # 기존 adapter의 원본 bytes/행수/헤더 검사도 그대로 실행한다.
    ds = registry.get(core['source_id']).dataset
    if (ds is None or core['source_id'] not in current['approved_source_ids']
            or ds.sha256 != core['file']['sha256'] or ds.metadata.version != core['declared_version_label']
            or list(ds.headers) != core['file']['actual_schema']
            or not all(g['status'] == 'PASS' for g in current['gates_AF'].values())):
        raise UIError('APPROVAL_BINDING_MISMATCH')
    if hashlib.sha256((ROOT / core['download']['local_path']).read_bytes()).hexdigest() != ds.sha256:
        raise UIError('SOURCE_HASH_MISMATCH')
    return registry, ds, current, core


def normalize_question(question, registry):
    """기존 해석기가 확인 요청한 안전한 품질 표현만 보완한다. 수치 지표는 치환하지 않는다."""
    if type(question) is not str:
        return question, None
    try:
        intent = interpret(question, registry)
    except ValueError:
        return question, None
    phrase = r'확인이?\s*필요한\s*기록'
    if (intent['intent'] != 'clarify' or not re.search(phrase, question)
            or len(intent.get('source_ids', [])) != 1 or '지역' in intent['reason']):
        return question, None
    # 알 수 없는 컬럼/지표/명령이 섞였으면 기존 확인 요청을 유지한다.
    rest = re.sub(phrase, '', question)
    for entry in registry.entries.values():
        rest = rest.replace(entry.area, '')
        if entry.dataset:
            for label in {r[entry.dataset.metadata.region_column] for r in entry.dataset.rows}:
                rest = rest.replace(label, '')
    for word in ('클린하우스', '자료에서', '데이터에서', '자료', '데이터', '찾아줘', '알려줘', '보여줘'):
        rest = rest.replace(word, '')
    if re.sub(r'[\s.,!?을를의에서]', '', rest):
        return question, None
    return re.sub(phrase, '품질 점검 기록', question), '“확인이 필요한 기록”을 품질 점검으로 해석했습니다. 지역과 데이터는 유지합니다.'


class RecordingDispatcher(Dispatcher):
    """실제 반환값을 기록한다. Agent 자체 검증 뒤 receipt가 일치하는 결과만 UI로 내보낸다."""
    def __init__(self, registry):
        super().__init__(registry)
        self.records = []

    def execute(self, name, args, allowed_sources, bound_region=None):
        result = super().execute(name, args, allowed_sources, bound_region)
        self.records.append((name, dict(args), result))
        return result


def accepted_results(trace, recorder):
    accepted = []
    for name, args, result in recorder.records:
        receipt = next((r for r in trace['results']
                        if r['tool'] == name and r['result_sha256'] == result.get('result_sha256')), None)
        if receipt:
            verify_result(name, args, result, recorder.registry)
            accepted.append(result)
    return accepted


def make_tables(results):
    rows, maintenance, summaries, references, coordinates = [], [], [], [], []
    for result in results:
        operation = result['operation']
        p = result['payload']
        if operation == 'catalogue':
            continue
        for ref in result['source_rows']:
            if ref not in references:
                references.append(ref)
        if operation == 'aggregate':
            for group in p['groups']:
                row = {'구분': group['value'] if group['value'] is not None else '선택 범위 전체',
                       '등록 행 수': group['record_count'], '분모(등록 행)': result['denominator_records'],
                       '지표': result['conditions'].get('sum_column') or '등록 행 수',
                       '단위': 'recorded_count' if 'sum' in group else 'source_record',
                       '원본 행 참조': ','.join(str(ref['source_record_ordinal']) for ref in group['source_rows'])}
                if 'sum' in group:
                    row['수량 기록 합계'] = group['sum']
                rows.append(row)
        elif operation == 'query':
            rows.extend({'원본 행 순번': r['source_row']['source_record_ordinal'], **r['values']}
                        for r in p['records'])
        elif operation == 'quality':
            blank = p['fields'].get('단지 명', {}).get('states', {}).get('blank', {}).get('count', 0)
            summaries = [
                {'진단': '단지명 빈칸', '값': blank, '단위': '등록 행'},
                {'진단': '완전 중복 초과', '값': p['exact_duplicate_excess_records'], '단위': '등록 행'},
                {'진단': '원문 식별키 중복 의심', '값': len(p['suspected_identity_groups']), '단위': '그룹'},
                {'진단': '공백 정규화 후보', '값': len(p['whitespace_identity_groups']), '단위': '그룹'},
            ]
            rows = summaries[:]
            coordinates = [{'검사 상태': state, '등록 행 수': value['count'],
                            '원본 행 참조': ','.join(str(ref['source_record_ordinal']) for ref in value['source_rows'])}
                           for state, value in p['coordinate_states'].items()]
            for group_id, issue in enumerate(p['maintenance_candidates'], 1):
                for ref in issue['source_rows']:
                    maintenance.append({'후보 그룹': group_id, '확인 사유': REASONS.get(issue['kind'], issue['kind']),
                                        '사유 코드': issue['kind'], '컬럼': issue.get('column', ''),
                                        '원본 행 순번': ref['source_record_ordinal'],
                                        '데이터 ID': ref['source_id'], '원본 SHA-256': ref['raw_sha256'],
                                        '적용 지역': result['conditions'].get('region') or '제주시 전체'})
    return sanitize({'rows': rows, 'maintenance': maintenance, 'quality_summary': summaries, 'coordinates': coordinates,
                     'source_rows': references})


def run_analysis(question, *, provider=None):
    registry, ds, current, core = load_context()
    forwarded, normalization = normalize_question(question, registry)
    recorder = RecordingDispatcher(registry)
    limits = getattr(provider, 'legacy_limits', None)
    trace = Agent(registry, provider=provider, limits=limits, dispatcher=recorder).run(forwarded)
    results = accepted_results(trace, recorder)
    analysis = [r for r in results if r['operation'] != 'catalogue']
    tables = make_tables(results)
    limitations = [s for s in trace['limitations']
                   if s != '대회 필수 데이터 인정 UNKNOWN / 공식 게이트 NO_GO']
    missing = [d['area'] for d in trace.get('selected_data', []) if not d['available']]
    if missing:
        limitations.insert(0, '실제 입력이 등록되지 않은 자료: ' + ', '.join(missing) + '. 두 지역의 수치 비교를 실행하지 않았습니다.')
    denominator = analysis[-1]['denominator_records'] if analysis else None
    envelope = {
        'question': redact(question), 'forwarded_question': redact(forwarded), 'normalization': normalization,
        'status': trace['status'], 'status_label': STATUS_LABELS.get(trace['status'], '검증 중단'),
        'mode': MODE, 'live_status': 'LIVE_SMOKE_TEST_PENDING',
        'current_data_gate': current['official_data_gate'], 'ui_independent_review': 'PENDING_REVIEW',
        'data': {'source_id': ds.metadata.source_id, 'sha256': ds.sha256,
                 'version': ds.metadata.version, 'origin': ds.metadata.origin,
                 'hub_url': core['hub_relationship']['canonical_detail_url'],
                 'license': core['rights']['license_current_catalog'],
                 'registered_dates': sorted({r['등록 일시'] for r in ds.rows}),
                 'crs': ds.metadata.crs},
        'denominator_records': denominator, 'conditions': analysis[-1]['conditions'] if analysis else None,
        'facts': trace['final_facts'] if analysis else [], 'limitations': limitations,
        'map': {'usable': False, 'reason': MAP_REASON},
        'tables': tables, 'agent_trace': trace,
        'trace_note': 'Agent 원문의 NO_GO/PRE_APPROVAL 표기는 과거 실행 계약이다. 변조 없이 보존하며 현재 공식 승인 상태는 current_data_gate를 따른다.',
        'verified_result_receipts': [{'operation': r['operation'], 'result_sha256': r['result_sha256'],
                                      'conditions': r['conditions'], 'denominator_records': r['denominator_records']}
                                     for r in results],
    }
    if provider is not None:
        envelope['mode'] = provider.display_mode
        envelope['provider_execution'] = provider.safe_audit()
    envelope = sanitize(envelope)
    envelope['execution_sha256'] = semantic_digest(envelope)
    return envelope


def safe_cell(value):
    text = '' if value is None else str(value)
    # 스프레드시트에서 CSV를 열 때 사용자/데이터 문자열이 수식으로 실행되지 않는다.
    return "'" + text if text.lstrip().startswith(('=', '+', '-', '@', '\t', '\r')) else text


def csv_bytes(rows, empty_headers):
    headers = list(dict.fromkeys(k for row in rows for k in row)) or empty_headers
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=headers)
    writer.writeheader()
    writer.writerows({k: safe_cell(v) for k, v in row.items()} for row in rows)
    return stream.getvalue().encode('utf-8-sig')


def exports(envelope):
    safe = sanitize(envelope)
    plan = {'question': safe['question'], 'forwarded_question': safe['forwarded_question'],
            'normalization': safe['normalization'], 'data': safe['data'],
            'conditions': safe['conditions'], 'plan': safe['agent_trace']['plan'],
            'events': safe['agent_trace']['events'], 'current_data_gate': safe['current_data_gate']}
    description = '\n'.join([
        '# EcoJeju-Agent 분석 결과', '', f"상태: {safe['status']} / {safe['status_label']}",
        f"실행 모드: {safe['mode']}", f"질문: {safe['question']}",
        f"데이터: {safe['data']['source_id']}", f"원본 SHA-256: {safe['data']['sha256']}",
        f"출처: {safe['data']['origin']}", f"이용조건: {safe['data']['license']}",
        f"분모(등록 행): {safe['denominator_records']}",
        '조건: ' + json.dumps(safe['conditions'], ensure_ascii=False), '',
        *[f"- {f['label']}: {f['value']} {f['unit']}" for f in safe['facts'] if f.get('group') is None and f['label'] != '그룹 등록 행 수'],
        '', *['- ' + s for s in safe['limitations']], '', MAP_REASON,
        '데이터 GO / UI 독립 감사 PENDING_REVIEW / LIVE_SMOKE_TEST_PENDING',
    ])
    export_rows = [{**row, '데이터 ID': safe['data']['source_id'], '원본 SHA-256': safe['data']['sha256'],
                    '적용 조건': json.dumps(safe['conditions'], ensure_ascii=False),
                    '집계 분모(등록 행)': safe['denominator_records']}
                   for row in safe['tables']['rows']]
    return {
        'analysis.csv': ('text/csv', csv_bytes(export_rows, ['상태', '결과'])),
        'maintenance.csv': ('text/csv', csv_bytes(safe['tables']['maintenance'], ['원본 행 순번', '확인 사유'])),
        'plan.json': ('application/json', (json.dumps(plan, ensure_ascii=False, indent=2) + '\n').encode()),
        'trace.json': ('application/json', (json.dumps(safe, ensure_ascii=False, indent=2) + '\n').encode()),
        'summary.md': ('text/markdown', description.encode()),
    }
