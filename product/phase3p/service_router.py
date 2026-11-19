"""기본 단일 Agent를 보존하는 명시적 다중 출처 Feature Flag 경계."""
import os
from phase3p import service as legacy

EXAMPLES=legacy.EXAMPLES
MODE=legacy.MODE
MAP_REASON=legacy.MAP_REASON
load_context=legacy.load_context

def multi_source_configuration():
    """표준 변수 우선, 로컬 실행 안내에 쓰인 별칭 호환. 명시적 true만 허용."""
    canonical='ECOJEJU_MULTI_SOURCE_ENABLED'
    alias='ECOJEJU_ENABLE_MULTI_SOURCE'
    selected=canonical if canonical in os.environ else alias if alias in os.environ else None
    value=os.environ[selected].strip().lower() if selected else None
    # 임의 설정 문자열을 진단 UI/로그에 재출력하지 않는다.
    return {'enabled':value=='true','flag_name':selected,
            'setting':value if value in ('true','false') else 'unset' if value is None else 'unsupported',
            'canonical_present':canonical in os.environ,'alias_present':alias in os.environ}

def multi_source_enabled():
    # 기본 OFF와 기존 1/on/오타 거절 계약 유지. 표준 false는 별칭 true보다 우선한다.
    return multi_source_configuration()['enabled']

def run_analysis(question):
    from phase3p.provider_runtime import selected_mode, run_selected
    if selected_mode() != 'OFFLINE':
        return run_selected(question, multi_source_enabled())
    if not multi_source_enabled():return legacy.run_analysis(question)
    from phase3p.multi_service import run_analysis as multi
    return multi(question)

def exports(result):
    if result.get('_multi_source'):
        if not multi_source_enabled():raise legacy.UIError('MULTI_MODE_DISABLED')
        from phase3p.multi_service import exports as multi_exports
        return multi_exports(result)
    if multi_source_enabled():
        from phase3p.multi_service import legacy_exports
        return legacy_exports(result)
    return legacy.exports(result)

def catalogue():
    if not multi_source_enabled():return []
    from phase3p.multi_service import catalogue as multi_catalogue
    return multi_catalogue()
