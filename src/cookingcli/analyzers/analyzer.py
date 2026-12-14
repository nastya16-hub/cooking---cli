"""Класс для хранения и обработки рецепта."""

from typing import Callable, Iterable

class Recipe:
    """Хранит ингредиенты рецепта и историю операций."""

    def __init__(self, ingredients: Iterable[str]) -> None:
        self._ingredients = list(ingredients)
        self._history = []

    def __call__(
        self,
        operation: Callable[[list[str]], list[str]]
    ) -> list[str]:
        """Применяет операцию к ингредиентам и сохраняет её название."""
        self._ingredients = operation(self._ingredients)
        self._history.append(
            getattr(
                operation,
                "name",
                getattr(operation, "__name__", str(operation))
            )
        )
        return self._ingredients

    def __len__(self) -> int:
        """Возвращает количество ингредиентов."""
        return len(self._ingredients)

    def __str__(self) -> str:
        """Возвращает краткое описание рецепта."""
        preview = self._ingredients[:3]
        return (
            f"Recipe(ингредиентов: {len(self._ingredients)}, "
            f"первые 3: {preview})"
        )

    def history(self) -> list[str]:
        """Возвращает историю применённых операций."""
        return list(self._history)

__all__ = ["Recipe"]