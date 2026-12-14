"""Пакет CookingCLI для обработки ингредиентов."""

from .factories import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline,
)

from .decorators import (
    count_calls,
    log_calls,
    retry,
)

from .analyzers import Recipe
from .pipeline import CookingPipeline

__version__ = "1.0.0"

__all__ = [
    "__version__",
    "create_slicer",
    "create_marinator",
    "create_heater",
    "create_pipeline",
    "count_calls",
    "log_calls",
    "retry",
    "Recipe",
    "CookingPipeline",
]