"""Evaluation protocols and optional backend adapters."""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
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


def __getattr__(name: str) -> object:
    """Load the optional CAD backend when requested.

    Returns:
        The requested backend class.

    Raises:
        AttributeError: If the name is not exported.
        ModuleNotFoundError: If the CAD dependency is not installed.
    """
    if name == "Build123dBackend":
        try:
            from common_models.backends.build123d import Build123dBackend  # ruff: ignore[import-outside-top-level]
        except ModuleNotFoundError as exc:
            if exc.name != "build123d":
                raise
            message = 'The CAD backend requires build123d; install "common-models[cad]".'
            raise ModuleNotFoundError(message) from exc
        return Build123dBackend
    raise AttributeError(name)
