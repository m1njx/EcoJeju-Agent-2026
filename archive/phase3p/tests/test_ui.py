"""실제 Streamlit 스크립트의 AppTest. 실제 브라우저 검증과 구분한다."""
from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest
from phase3p.service import EXAMPLES

APP = Path(__file__).resolve().parents[1] / 'app.py'


def app():
    return AppTest.from_file(str(APP), default_timeout=15).run()


def click(at, key):
    return at.button(key=key).click().run()


def test_initial_page_has_mode_and_examples():
    at = app()
    assert not at.exception
    assert 'EcoJeju-Agent' in at.title[0].value
    assert len([b for b in at.button if b.key and b.key.startswith('example_')]) == 3
    assert any('오프라인' in c.value for c in at.caption)


@pytest.mark.parametrize('index,status', [(0, 'COMPLETED'), (1, 'COMPLETED'), (2, 'LIMITED')])
def test_example_click_really_runs(index, status):
    at = click(app(), 'example_' + str(index))
    assert not at.exception
    r = at.session_state['analysis']
    assert r['status'] == status and r['question'] == EXAMPLES[index]
    assert len(at.dataframe) >= 2
    assert len(at.get('download_button')) == 5


def test_area_unsupported_has_no_result_metrics():
    at = app()
    at.text_area(key='question').set_value('제주시 클린하우스 면적 합계')
    at.button(key='FormSubmitter:question_form-분석 실행').click().run()
    assert not at.exception
    assert at.session_state['analysis']['status'] == 'UNSUPPORTED'
    assert len(at.metric) == 0


def test_empty_input_clears_old_success():
    at = click(app(), 'example_0')
    at.text_area(key='question').set_value('')
    at.button(key='FormSubmitter:question_form-분석 실행').click().run()
    assert not at.exception and len(at.metric) == 0
    assert any('질문을 입력' in w.value for w in at.warning)


def test_filter_metrics_and_quality_charts():
    at = click(app(), 'example_1')
    assert not at.exception
    assert at.metric[0].value == '70' and at.metric[1].value == '한림읍'
    assert len(at.get('arrow_vega_lite_chart')) == 2
    assert any('CRS' in info.value for info in at.info)
    assert len(at.get('deck_gl_json_chart')) == 0


def test_empty_result_safe_render(monkeypatch):
    from phase3p import service
    original = service.run_analysis
    def empty(q):
        result = original(q)
        result['tables']['rows'] = []
        result['denominator_records'] = 0
        return result
    monkeypatch.setattr(service, 'run_analysis', empty)
    at = click(app(), 'example_0')
    assert not at.exception
    assert any('반환할 분석 표가 없습니다' in msg.value for msg in at.info)


def test_runtime_exception_is_friendly_and_clears_stale(monkeypatch):
    from phase3p import service
    at = click(app(), 'example_0')
    def fail(q):
        raise RuntimeError('Authorization: Bearer DUMMY_EXCEPTION_SECRET')
    monkeypatch.setattr(service, 'run_analysis', fail)
    click(at, 'example_1')
    assert not at.exception
    assert any('분석을 중단' in e.value for e in at.error)
    assert all('DUMMY_EXCEPTION_SECRET' not in e.value for e in at.error)
    assert len(at.metric) == 0
