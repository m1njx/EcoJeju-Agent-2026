"""제주 상수·격리 파일 선택을 범용 계산에서 분리한 adapter."""
from pathlib import Path
import json
from .engine import Dataset, EngineError, Field, Metadata

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / 'phase0/final/DATA_PROVENANCE_MANIFEST_HANDOFF.json'


def load_jeju() -> Dataset:
    candidate = json.loads(MANIFEST.read_text(encoding="utf-8"))['core_candidate']
    path = (ROOT / candidate['download']['local_path']).resolve()
    quarantine = (ROOT / 'phase0/codex/phase07/quarantine').resolve()
    if not path.is_relative_to(quarantine) or path.suffix.lower() != '.csv':
        raise EngineError('INVALID_SOURCE', 'manifest 입력은 기존 격리 CSV여야 한다.')
    schema = candidate['file']['actual_schema']
    fields = []
    for name in schema:
        if name.endswith(' 수'):
            spec = Field(name, 'count', 'recorded_count', '필드명에 수로 제공된 비음수 정수 기록; 실물 운영수 보장 없음')
        elif name in ('위도 좌표', '경도 좌표'):
            spec = Field(name, 'decimal', 'degree_candidate', '십진 좌표 기록; 공식 CRS·측량 정확도 미확인')
        elif name == '등록 일시':
            spec = Field(name, 'date', 'calendar_date', '원문 등록 일시; 현장 관측일과 구분')
        else:
            definitions = {'읍면동 명':'원문 읍면동 라벨; 공인 코드·경계 매핑 미검증',
                           '도로명 주소':'원문 주소; 현장 주소 정확도 미보증', '단지 명':'원문 시설 설명; 고유시설 ID 아님'}
            spec = Field(name, definition=definitions.get(name, '원문 문자열'))
        fields.append(spec)
    meta = Metadata(source_id=candidate['source_id'], version=candidate['declared_version_label'],
                    origin=candidate['official_detail_url'], region_column='읍면동 명', fields=tuple(fields),
                    geographic_scope='제주시 원문 등록 범위', region_definition='읍면동 원문 라벨; 코드·경계 미검증',
                    facility_definition='클린하우스 현황 등록 행; 고유시설 여부 미확인',
                    input_kind='PUBLIC_PORTAL_QUARANTINE_UNAPPROVED_FOR_CONTEST')
    ds = Dataset.from_bytes(path.read_bytes(), meta, encoding='cp949')
    if ds.sha256 != candidate['file']['sha256'] or ds.size_bytes != candidate['file']['size_bytes']:
        raise EngineError('OUTDATED', 'manifest와 입력 바이트가 다르다. 자동 최신판 교체 금지')
    if list(ds.headers) != schema or len(ds.rows) != candidate['file']['rows']:
        raise EngineError('OUTDATED', 'manifest와 실제 스키마·행수가 다르다.')
    return ds
