"""Evaluation protocols and optional backend adapters."""

from common_models.backends.build123d import Build123dBackend
from common_models.backends.protocols import (
    Backend,
    BackendCapabilities,
    EvaluatedObject,
    EvaluatedResult,
)

__all__ = [
    "Backend",
    "BackendCapabilities",
    "Build123dBackend",
    "EvaluatedObject",
    "EvaluatedResult",
]
