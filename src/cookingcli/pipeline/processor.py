"""Класс конвейера для последовательной обработки ингредиентов."""

from typing import Callable, Iterable, Iterator
import logging
logger = logging.getLogger("cookingcli")

class CookingPipeline:
    """Последовательно выполняет операции над ингредиентами."""

    def __init__(
        self,
        operations: Iterable[Callable]
    ) -> None:
        self._operations = list(operations)

    def process(self, ingredients: Iterable[str]) -> list[str]:
        """Прогоняет ингредиенты через все операции конвейера."""
        current = list(ingredients)

        for operation in self._operations:
            current = operation(current)
            op_name = getattr(
                operation,
                "name",
                getattr(operation, "__name__", str(operation))
            )
            logger.debug("Этап %s -> %s", op_name, current)
        return current

    def __len__(self) -> int:
        """Возвращает количество операций в конвейере."""
        return len(self._operations)

    def __iter__(self) -> Iterator[Callable]:
        """Позволяет перебирать операции конвейера."""
        return iter(self._operations)

__all__ = ["CookingPipeline"]