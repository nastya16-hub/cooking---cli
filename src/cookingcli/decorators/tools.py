"""Декораторы для функций обработки ингредиентов."""

from functools import wraps
import logging
logger = logging.getLogger("cookingcli")

def count_calls(func):
    """Подсчитывает количество вызовов функции."""
    func
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    wrapper.name = getattr(func, "name", func.__name__)
    return wrapper

def log_calls(func):
    """Выводит информацию о вызове функции и её результате."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        op_name = getattr(func, "name", func.__name__)
        logger.debug("Вызов %s с аргументами args=%s, kwargs=%s", op_name, args, kwargs)
        result = func(*args, **kwargs)
        logger.debug("Результат %s: %s", op_name, result)
        return result

    wrapper.name = getattr(func, "name", func.__name__)
    return wrapper

def retry(times=3):
    """Повторяет вызов функции заданное количество раз."""
    if times < 1:
        raise ValueError("times должно быть >= 1")

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_error = None

            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last_error = exc
                    logger.warning("Попытка %s/%s не удалась: %s", attempt, times, exc)

            raise last_error

        wrapper.name = getattr(func, "name", func.__name__)
        return wrapper

    return decorator

__all__ = ["count_calls", "log_calls", "retry"]