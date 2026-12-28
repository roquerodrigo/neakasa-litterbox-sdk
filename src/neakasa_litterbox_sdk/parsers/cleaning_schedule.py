"""Mode and interval of the ``cleanCfg`` property."""

from __future__ import annotations

from typing import TYPE_CHECKING

from ..models.cleaning_mode import CleaningMode
from ..utils._json import get_optional_int

if TYPE_CHECKING:
    from ..utils._json import JsonObject


def parse_cleaning_mode(clean_cfg: JsonObject) -> CleaningMode:
    """Return the mode, or ``UNKNOWN`` when it is missing or unmapped."""
    code = get_optional_int(clean_cfg, "cleanType")
    if code is None:
        return CleaningMode.UNKNOWN

    try:
        return CleaningMode(code)
    except ValueError:
        return CleaningMode.UNKNOWN


def parse_cleaning_interval(clean_cfg: JsonObject) -> int | None:
    """Return the interval in the unit of the mode, or ``None`` when it is missing."""
    return get_optional_int(clean_cfg, "cleanParam")
