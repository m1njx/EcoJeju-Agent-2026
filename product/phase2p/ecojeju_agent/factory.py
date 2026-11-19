"""검증된 한 실제 CSV와 비교 후보 메타데이터만 등록한다."""
import json
from ecojeju.jeju import load_jeju,MANIFEST
from .tools import Entry,Registry
from .runtime import Agent


def default_registry():
    ds=load_jeju();candidate=json.loads(MANIFEST.read_text(encoding="utf-8"))['comparison_candidate']
    return Registry([Entry(ds.metadata.source_id,'제주시',ds.metadata.version,ds,ds.metadata.origin),
                     Entry(candidate['source_id'],'서귀포시',candidate['version_label'],None,candidate['official_detail_url'])])


def default_agent():return Agent(default_registry())
