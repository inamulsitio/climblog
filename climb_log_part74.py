# === Stage 74: Проверка типов ===
# Project: ClimbLog
import functools
import inspect
from typing import Callable, Any


def type_check(*expected: tuple) -> Callable:
    """Decorator that validates argument types at runtime for public functions.

    Usage:
        @type_check((int,), (str,))
        def f(a, b): ...

    Each positional parameter is checked against the corresponding tuple of
    allowed types. The first parameter (self) is skipped automatically.
    """

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            signature = inspect.signature(func)
            bound = signature.bind_partial(*args, **kwargs)
            bound.apply_defaults()

            for param_name, value in bound.arguments.items():
                if param_name == "self":
                    continue
                allowed = expected.get(param_name)
                if allowed is not None and not isinstance(value, allowed):
                    raise TypeError(
                        f"Argument '{param_name}' of '{func.__name__}' must be "
                        f"one of {allowed}, got {type(value).__name__}"
                    )
            return func(*args, **kwargs)

        return wrapper

    return decorator
