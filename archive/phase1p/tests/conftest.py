from pathlib import Path
import pytest
from ecojeju.engine import Dataset, Field, Metadata

@pytest.fixture
def metadata():
    return Metadata('fixture:synthetic:v1','v1','가상 테스트 전용','읍면동 명', (
        Field('읍면동 명'),Field('도로명 주소'),Field('단지 명'),
        Field('위도 좌표','decimal','degree_candidate'),Field('경도 좌표','decimal','degree_candidate'),
        Field('CCTV 설치 수','count','recorded_count'),Field('등록 일시','date','calendar_date')),
        facility_definition='가상 등록 행', geographic_scope='가상 범위', region_definition='가상A/B')

@pytest.fixture
def synthetic(metadata):
    return Dataset.from_bytes((Path(__file__).parent/'fixtures/synthetic.csv').read_bytes(),metadata)
