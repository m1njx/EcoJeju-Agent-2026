"""CSV 원문 불변, 허용 연산만 제공하는 라이브러리. 네트워크·코드 실행 없음."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
import csv
import hashlib
import io
import json
from pathlib import Path
from types import MappingProxyType
from typing import Mapping

VERSION = '0.1.2'
QUALITY_TERMS = {
    'blank_name_records': '단지명 빈칸',
    'exact_duplicate_excess_records': '완전 중복 초과',
    'suspected_identity_groups': '원문 식별키 중복 의심',
    'whitespace_identity_groups': '공백 정규화 후보',
}
MISSING_TOKENS = frozenset({'-', 'N/A', 'NULL', '미상', '알수없음'})
LIMITATIONS = (
    '승인 전 프로토타입이며 공식 데이터 승인 게이트는 NO_GO다.',
    '행 수는 등록 레코드 수이며 고유시설 수·현재 운영·시설 부족을 뜻하지 않는다.',
    '등록 일시는 현장 관측일이 아니며 좌표 범위 통과는 위치 정확도를 보증하지 않는다.',
    'CCTV 0기록을 미설치·사각지대·안전 위험으로 해석하지 않는다.',
)


class EngineError(ValueError):
    def __init__(self, code: str, message: str):
        self.code = code
        super().__init__(message)


@dataclass(frozen=True)
class Field:
    name: str
    dtype: str = 'text'
    unit: str = 'text'
    definition: str = '원문 문자열'


@dataclass(frozen=True)
class Metadata:
    source_id: str
    version: str
    origin: str
    region_column: str
    fields: tuple[Field, ...]
    date_column: str = '등록 일시'
    date_kind: str = 'REGISTERED_AT'
    observation_unit: str = 'source_record'
    facility_definition: str = 'UNKNOWN'
    geographic_scope: str = 'UNKNOWN'
    region_definition: str = 'UNKNOWN'
    definition_verified: bool = False
    identity_columns: tuple[str, ...] = ('읍면동 명', '단지 명', '도로명 주소')
    latitude_column: str = '위도 좌표'
    longitude_column: str = '경도 좌표'
    cctv_column: str = 'CCTV 설치 수'
    bounds: tuple[float, float, float, float] = (32.5, 34.0, 125.5, 127.5)
    crs: str = 'UNKNOWN'
    input_kind: str = 'SYNTHETIC_FIXTURE'


def valid_unit(spec: Field, metadata: Metadata) -> bool:
    if spec.name in (metadata.latitude_column, metadata.longitude_column):
        return spec.dtype == 'decimal' and spec.unit in {'degree', 'degree_candidate'}
    if spec.dtype == 'count':
        return spec.unit == 'recorded_count'
    if spec.dtype == 'date':
        return spec.unit == 'calendar_date'
    return spec.unit not in {'UNKNOWN', ''}


def cell_state(value: str | None) -> str:
    if value is None:
        return 'column_absent'
    if not value.strip():
        return 'blank'
    if value.strip() in MISSING_TOKENS:
        return 'unknown_token'
    return 'present'


def number_state(value: str | None, integer: bool = False) -> tuple[str, Decimal | None]:
    state = cell_state(value)
    if state != 'present':
        return state, None
    try:
        n = Decimal(value.strip())
    except InvalidOperation:
        return 'invalid_type', None
    if not n.is_finite():
        return 'non_finite', None
    if integer and (n < 0 or n != n.to_integral_value()):
        return 'invalid_count', None
    return ('zero_recorded' if n == 0 else 'positive_recorded' if n > 0 else 'negative'), n


def fingerprint(value: object) -> str:
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(',', ':'), allow_nan=False).encode()).hexdigest()


@dataclass(frozen=True)
class Dataset:
    metadata: Metadata
    headers: tuple[str, ...]
    rows: tuple[Mapping[str, str], ...]
    sha256: str
    size_bytes: int

    @classmethod
    def from_bytes(cls, raw: bytes, metadata: Metadata, encoding: str = 'utf-8') -> Dataset:
        try:
            reader = csv.reader(io.StringIO(raw.decode(encoding), newline=''), strict=True)
            headers = tuple(next(reader, ()))
            if not headers or any(not h.strip() for h in headers) or len(set(headers)) != len(headers):
                raise EngineError('INVALID_SCHEMA', '빈 헤더·중복 헤더·헤더 없는 입력은 허용하지 않는다.')
            rows = []
            for ordinal, values in enumerate(reader, 1):
                if len(values) != len(headers):
                    raise EngineError('INVALID_CSV', f'원본 레코드 {ordinal}: 컬럼 수 불일치')
                rows.append(MappingProxyType(dict(zip(headers, values))))
        except (UnicodeDecodeError, csv.Error) as exc:
            raise EngineError('INVALID_CSV', str(exc)) from exc
        names = [f.name for f in metadata.fields]
        if len(set(names)) != len(names) or any(f.dtype not in {'text', 'count', 'decimal', 'date'} for f in metadata.fields):
            raise EngineError('INVALID_CONTRACT', '중복 필드 또는 지원하지 않는 자료형')
        return cls(metadata, headers, tuple(rows), hashlib.sha256(raw).hexdigest(), len(raw))

    def refs(self, ordinals) -> list[dict]:
        result = []
        for ordinal in ordinals:
            if type(ordinal) is not int or not 1 <= ordinal <= len(self.rows):
                raise EngineError('INVALID_REFERENCE', '원본 레코드 순번 범위 오류')
            result.append({'source_id': self.metadata.source_id, 'raw_sha256': self.sha256,
                           'source_record_ordinal': ordinal})
        return result

    def selected(self, region: str | None = None) -> list[int]:
        if region is None:
            return list(range(1, len(self.rows) + 1))
        if type(region) is not str or not region.strip():
            raise EngineError('INVALID_FILTER', '지역은 비어 있지 않은 원문 문자열이어야 한다.')
        column = self.metadata.region_column
        self.require(column)
        if region not in {r[column] for r in self.rows if cell_state(r[column]) == 'present'}:
            raise EngineError('INVALID_REGION', '자료에 없는 지역 원문 라벨')
        return [i for i, r in enumerate(self.rows, 1) if r[column] == region]

    def require(self, *columns: str):
        if any(type(c) is not str or c not in self.headers for c in columns):
            raise EngineError('UNSUPPORTED', '요청 기능에 필요한 실제 컬럼이 없다.')

    def result(self, operation: str, payload: dict, ordinals, conditions: dict,
               unit: str = 'source_record', status: str | None = None) -> dict:
        ordinals = list(ordinals)
        base = {
            'status': status or ('OK' if ordinals else 'NO_DATA'), 'operation': operation,
            'execution_mode': 'PRE_APPROVAL_PROTOTYPE', 'payload': payload,
            'source': {'source_id': self.metadata.source_id, 'version': self.metadata.version,
                       'origin': self.metadata.origin, 'raw_sha256': self.sha256,
                       'input_kind': self.metadata.input_kind},
            'conditions': conditions, 'unit': unit, 'denominator_records': len(ordinals),
            'source_rows': self.refs(ordinals),
            'validation': {'computation': 'DETERMINISTIC', 'independent_review': 'PENDING_REVIEW',
                           'official_data_gate': 'NO_GO'},
            'limitations': list(LIMITATIONS), 'engine_version': VERSION,
        }
        base['result_sha256'] = fingerprint(base)
        return base

    def catalogue(self) -> dict:
        specs = {f.name: f for f in self.metadata.fields}
        columns = []
        for h in self.headers:
            f = specs.get(h)
            columns.append(asdict(f) if f else {'name': h, 'dtype': 'UNKNOWN', 'unit': 'UNKNOWN',
                                               'definition': '미정의 추가 컬럼; 원문 조회·개수 집계만 지원'})
        dates = sorted({r[self.metadata.date_column] for r in self.rows}) if self.metadata.date_column in self.headers else []
        return self.result('catalogue', {
            'columns': columns, 'missing_defined_columns': sorted(set(specs) - set(self.headers)),
            'row_count': len(self.rows), 'observation_unit': self.metadata.observation_unit,
            'reference_dates': dates, 'reference_date_kind': self.metadata.date_kind,
            'facility_definition': self.metadata.facility_definition,
            'geographic_scope': self.metadata.geographic_scope, 'crs': self.metadata.crs,
            'supported_operations': ['catalogue', 'query', 'aggregate_count', 'quality', 'compare'],
            'groupable_columns': list(self.headers),
            'summable_columns': [f.name for f in self.metadata.fields if f.dtype == 'count' and f.unit == 'recorded_count' and f.name in self.headers],
        }, range(1, len(self.rows)+1), {}, status='OK')

    def query(self, region: str | None = None, limit: int = 200, offset: int = 0) -> dict:
        if type(limit) is not int or not 1 <= limit <= 200 or type(offset) is not int or offset < 0:
            raise EngineError('INVALID_PAGINATION', 'limit 1~200, offset 0 이상 정수 필요')
        selected = self.selected(region)
        page = selected[offset:offset + limit]
        return self.result('query', {'matched_records': len(selected),
                                    'records': [{'source_row': self.refs([i])[0], 'values': dict(self.rows[i-1])} for i in page],
                                    'returned_records': len(page), 'page_empty': not page}, selected,
                           {'region': region, 'limit': limit, 'offset': offset})

    def aggregate(self, group_by: str | None = None, region: str | None = None,
                  sum_column: str | None = None) -> dict:
        if group_by is not None:
            self.require(group_by)
        if sum_column is not None:
            self.require(sum_column)
            if not any(f.name == sum_column and f.dtype == 'count' and f.unit == 'recorded_count' for f in self.metadata.fields):
                raise EngineError('INVALID_UNIT', '합계는 recorded_count 단위의 명시된 count 컬럼만 지원')
        ids = self.selected(region)
        buckets = defaultdict(list)
        for i in ids:
            raw = self.rows[i-1][group_by] if group_by else None
            buckets[(raw, cell_state(raw) if group_by else 'all')].append(i)
        groups = []
        for (raw, state), members in sorted(buckets.items(), key=lambda pair: (pair[0][0] or '', pair[0][1])):
            item = {'value': raw, 'value_state': state, 'record_count': len(members),
                    'source_rows': self.refs(members)}
            if sum_column:
                values = [number_state(self.rows[i-1][sum_column], integer=True) for i in members]
                bad = [i for i, (_, n) in zip(members, values) if n is None]
                item.update({'sum': None if bad else int(sum(n for _, n in values)),
                             'sum_unit': 'recorded_count', 'valid_numeric_records': len(members)-len(bad),
                             'invalid_or_missing_source_rows': self.refs(bad)})
            groups.append(item)
        invalid = any(g.get('sum') is None for g in groups) if sum_column else False
        payload = {'record_count': len(ids), 'groups': groups}
        if sum_column:
            total_sum = None if invalid else int(sum(g['sum'] for g in groups if g.get('sum') is not None))
            payload['aggregate_value'] = total_sum
            payload['aggregate_unit'] = 'recorded_count'
        return self.result('aggregate', payload, ids,
                           {'region': region, 'group_by': group_by, 'sum_column': sum_column},
                           status='PARTIAL' if invalid else None)

    def quality(self, region: str | None = None) -> dict:
        ids = self.selected(region)
        selected_rows = [self.rows[i-1] for i in ids]
        fields = {}; issues = []
        specs = {f.name: f for f in self.metadata.fields}
        for h in dict.fromkeys((*self.headers, *specs)):
            buckets = defaultdict(list)
            spec = specs.get(h)
            for i, row in zip(ids, selected_rows):
                value = row.get(h); state = cell_state(value)
                if spec and spec.dtype in {'count', 'decimal'}:
                    state, _ = number_state(value, integer=spec.dtype == 'count')
                elif spec and spec.dtype == 'date' and state == 'present':
                    try:
                        date.fromisoformat(value)
                        state = 'valid_date'
                    except ValueError:
                        state = 'invalid_date'
                buckets[state].append(i)
            fields[h] = {'column_present': h in self.headers,
                         'states': {s: {'count': len(v), 'source_rows': self.refs(v)} for s, v in sorted(buckets.items())}}
            if spec and not valid_unit(spec, self.metadata):
                issues.append({'kind': 'invalid_unit', 'column': h, 'source_rows': self.refs(ids)})
            for state, members in buckets.items():
                if state in {'blank', 'unknown_token', 'column_absent', 'invalid_type', 'non_finite', 'invalid_count', 'invalid_date'}:
                    issues.append({'kind': state, 'column': h, 'source_rows': self.refs(members)})
        exact = defaultdict(list); identity = defaultdict(list); trimmed_identity = defaultdict(list); coords = defaultdict(list)
        coordinate_states = defaultdict(list)
        for i, row in zip(ids, selected_rows):
            exact[tuple(row[h] for h in self.headers)].append(i)
            if all(cell_state(row.get(c)) == 'present' for c in self.metadata.identity_columns):
                identity[tuple(row[c] for c in self.metadata.identity_columns)].append(i)
                trimmed_identity[tuple(row[c].strip() for c in self.metadata.identity_columns)].append(i)
            lat = number_state(row.get(self.metadata.latitude_column))[1]
            lon = number_state(row.get(self.metadata.longitude_column))[1]
            if lat is None or lon is None:
                state = 'missing_or_invalid'
            elif not (-90 <= lat <= 90 and -180 <= lon <= 180):
                state = 'outside_global_range'
            else:
                lo_lat, hi_lat, lo_lon, hi_lon = map(Decimal, map(str, self.metadata.bounds))
                state = 'range_candidate' if lo_lat <= lat <= hi_lat and lo_lon <= lon <= hi_lon else 'outside_review_bounds'
                coords[(lat, lon)].append(i)
            coordinate_states[state].append(i)
        def groups(mapping, distinct_only=False):
            return [{'source_rows': self.refs(v), 'record_count': len(v)} for v in mapping.values()
                    if len(v)>1 and (not distinct_only or len({tuple(self.rows[i-1][h] for h in self.headers) for i in v})>1)]
        exact_groups = groups(exact)
        suspects = groups(identity, True)
        whitespace_groups = [{'source_rows':self.refs(v), 'record_count':len(v)}
                             for v in trimmed_identity.values() if len(v)>1 and
                             len({tuple(self.rows[i-1][c] for c in self.metadata.identity_columns) for i in v})>1]
        coordinate_groups = groups(coords)
        for kind, values in [('exact_duplicate', exact_groups), ('suspected_identity_duplicate', suspects),
                             ('whitespace_identity_candidate', whitespace_groups), ('shared_coordinate', coordinate_groups)]:
            issues.extend({'kind': kind, **v} for v in values)
        for state, members in coordinate_states.items():
            if state != 'range_candidate':
                issues.append({'kind': state, 'source_rows': self.refs(members)})
        cctv = fields.get(self.metadata.cctv_column)
        if cctv is None:
            cctv = {'column_present': False, 'states': {'column_absent': {'count': len(ids), 'source_rows': self.refs(ids)}}}
        payload = {'terminology': dict(QUALITY_TERMS), 'fields': fields, 'exact_duplicate_groups': exact_groups,
                   'exact_duplicate_excess_records': sum(g['record_count']-1 for g in exact_groups),
                   'raw_identity_duplicate_group_count_including_exact':len(groups(identity)),
                   'whitespace_identity_groups':whitespace_groups,
                   'suspected_identity_groups': suspects, 'shared_coordinate_groups': coordinate_groups,
                   'coordinate_states': {s: {'count': len(v), 'source_rows': self.refs(v)} for s,v in sorted(coordinate_states.items())},
                   'cctv': cctv, 'maintenance_candidates': issues,
                   'maintenance_meaning': '원본 정비 검토 후보이며 자동 삭제·좌표 수정·물리 시설 정비 판정 없음'}
        return self.result('quality', payload, ids, {'region': region})


def compare(left: Dataset, right: Dataset) -> dict:
    """사전 비교 판정만 수행. 합산·증감·시설 매칭은 수행하지 않는다."""
    a,b = left.metadata,right.metadata
    reasons=[]; blockers=[]
    for key in ('observation_unit','facility_definition','geographic_scope','region_definition'):
        x,y = getattr(a,key),getattr(b,key)
        if x == 'UNKNOWN' or y == 'UNKNOWN' or x != y:
            blockers.append(key)
    sa={f.name:(f.dtype,f.unit) for f in a.fields if f.name in left.headers}
    sb={f.name:(f.dtype,f.unit) for f in b.fields if f.name in right.headers}
    schema={'left_only':sorted(set(left.headers)-set(right.headers)),
            'right_only':sorted(set(right.headers)-set(left.headers)),
            'type_or_unit_mismatch':sorted(k for k in sa.keys()&sb.keys() if sa[k]!=sb[k]),
            'invalid_declared_units':sorted({f.name for ds in (left,right) for f in ds.metadata.fields
                                             if f.name in ds.headers and not valid_unit(f,ds.metadata)}),
            'left_missing_defined':sorted({f.name for f in a.fields}-set(left.headers)),
            'right_missing_defined':sorted({f.name for f in b.fields}-set(right.headers)),
            'undefined_columns':sorted((set(left.headers)-sa.keys()) | (set(right.headers)-sb.keys()))}
    if any(schema.values()): blockers.append('schema')
    dates=[]
    for ds in (left,right):
        if ds.metadata.date_column not in ds.headers:
            dates.append([])
        else:
            values=sorted({r[ds.metadata.date_column] for r in ds.rows})
            try:
                for value in values: date.fromisoformat(value)
            except ValueError: values=[]
            dates.append(values)
    if a.date_kind != b.date_kind or a.date_kind not in {'ASOF','REGISTERED_AT'} or any(len(d)!=1 for d in dates):
        blockers.append('reference_date_semantics')
    elif dates[0]!=dates[1]: reasons.append('기준시점이 달라 날짜별 분리표만 허용')
    if a.date_kind=='REGISTERED_AT': reasons.append('등록일은 현장 관측시점으로 보장되지 않음')
    if not a.definition_verified or not b.definition_verified: reasons.append('시설·지역 정의의 공식 동일성 미검증')
    decision='NOT_COMPARABLE' if blockers else 'CONDITIONAL' if reasons else 'ALLOWED'
    result = {'decision':decision, 'blockers':blockers,'conditions':reasons,'schema':schema,
            'reference_dates':dates,'date_kinds':[a.date_kind,b.date_kind],
            'sources':[{'source_id':ds.metadata.source_id,'sha256':ds.sha256,'version':ds.metadata.version,
                        'observation_unit':ds.metadata.observation_unit,
                        'facility_definition':ds.metadata.facility_definition,
                        'geographic_scope':ds.metadata.geographic_scope,'region_definition':ds.metadata.region_definition} for ds in (left,right)],
            'official_data_gate':'NO_GO','independent_review':'PENDING_REVIEW',
            'execution_mode':'PRE_APPROVAL_PROTOTYPE','limitations':list(LIMITATIONS),
            'status':'NOT_COMPARABLE' if blockers else 'OK', 'operation':'compare',
            'payload':{'decision':decision,'semantic_comparability':decision,
                       'structural_identity':left.sha256==right.sha256 and left.headers==right.headers and left.rows==right.rows,
                       'combined_calculation_performed':False},
            'unit':'comparability_decision','denominator_records':None,
            'denominators_by_source':[{'role':role,'source_id':ds.metadata.source_id,'records':len(ds.rows)}
                                      for role,ds in [('left',left),('right',right)]],
            'source_rows':left.refs(range(1,len(left.rows)+1))+right.refs(range(1,len(right.rows)+1)),
            'validation':{'computation':'DETERMINISTIC','independent_review':'PENDING_REVIEW',
                          'official_data_gate':'NO_GO'}, 'engine_version':VERSION}
    result['result_sha256']=fingerprint(result)
    return result
