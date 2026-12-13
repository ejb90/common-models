"""Portable material definitions and catalogue adapter boundaries."""

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from common_models.materials.chemistry import expand_elementals, expand_isotopics
from common_models.materials.records import (
    Composition,
    CompositionAmount,
    CompositionComponent,
    MaterialDefinition,
    MaterialState,
    MechanicalProperties,
    ModellingReference,
    ThermalProperties,
)

__all__ = [
    "Composition",
    "CompositionAmount",
    "CompositionComponent",
    "MaterialDefinition",
    "MaterialState",
    "MechanicalProperties",
    "ModellingReference",
    "ThermalProperties",
    "expand_elementals",
    "expand_isotopics",
]


def __getattr__(name: str) -> object:
    """Load optional chemistry expansion helpers when requested.

    Returns:
        The requested expansion function.

    Raises:
        AttributeError: If the name is not exported.
        ModuleNotFoundError: If the chemistry dependencies are not installed.
    """
    if name in {"expand_elementals", "expand_isotopics"}:
        try:
            from common_models.materials import chemistry  # ruff: ignore[import-outside-top-level]
        except ModuleNotFoundError as exc:
            if exc.name not in {"periodictable", "pyparsing"}:
                raise
            message = 'Chemistry expansion requires "common-models[chemistry]".'
            raise ModuleNotFoundError(message) from exc
        return getattr(chemistry, name)
    raise AttributeError(name)
