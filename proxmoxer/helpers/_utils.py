"""Tools shared by the helpers."""

from __future__ import annotations

from enum import Enum
from typing import Any


class StrEnum(str, Enum):
    """Enum of strings, whose members are written as their value."""

    __str__ = str.__str__


def to_list(value: Any) -> list[str] | None:
    """
    Read a list from an answer of the API.

    Args:
        value: List, object (whose names are wanted) or comma-separated string, depending on
            the endpoint

    Returns:
        List, or None if there is no value
    """
    if not value:
        return None
    return value.split(",") if isinstance(value, str) else list(value)
