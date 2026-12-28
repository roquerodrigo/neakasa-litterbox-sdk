"""Mode of the automatic cleaning of a Neakasa litter box."""

from __future__ import annotations

from enum import IntEnum


class CleaningMode(IntEnum):
    """When the box cleans on its own.

    The mode also sets the unit of the interval that goes with it: minutes
    after the cat leaves in ``SMART``, hours between two cleanings in
    ``CYCLE``. ``MANUAL`` has no interval. ``UNKNOWN`` stands for a mode the
    device left out or the SDK does not map.
    """

    UNKNOWN = -1
    MANUAL = 0
    SMART = 1
    CYCLE = 2
