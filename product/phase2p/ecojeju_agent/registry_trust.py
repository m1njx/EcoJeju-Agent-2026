"""호출자가 소유한 Registry 경계. 입력 Trace는 검증 Registry를 선택하지 못한다."""
from contextlib import contextmanager
from contextvars import ContextVar
from .contracts import AgentError

_context = ContextVar('ecojeju_validation_registry', default=None)


def verify_registry(registry):
    from .tools import Registry
    try:
        if not isinstance(registry, Registry):raise ValueError('invalid registry')
        registry.assert_integrity()
        return registry
    except Exception:
        raise AgentError('REGISTRY_ERROR') from None


def trusted_registry(registry=None):
    # 명시 주입 > 신뢰된 애플리케이션 문맥 > 고정 기본 Registry. Trace 필드/환경변수는 사용하지 않는다.
    selected = registry if registry is not None else _context.get()
    if selected is None:
        try:
            from .factory import default_registry
            selected = default_registry()
        except Exception:
            raise AgentError('REGISTRY_ERROR') from None
    return verify_registry(selected)


@contextmanager
def validation_registry(registry):
    """애플리케이션/합성 fixture 호출자가 실제 Registry를 명시적으로 고정하는 범위."""
    token = _context.set(verify_registry(registry))
    try:yield registry
    finally:_context.reset(token)
