"""Choose when the device cleans on its own.

Picks the first device on the account (override with
``NEAKASA_DEVICE_NAME`` in ``.env`` for multi-device accounts). Takes the
mode and the interval: ``smart`` waits that many minutes after the cat
leaves (1-60), ``cycle`` cleans every so many hours (1-24). Run with::

    uv run python examples/set_cleaning_schedule.py smart 10
    uv run python examples/set_cleaning_schedule.py cycle 6
"""

from __future__ import annotations

import asyncio
import sys

from _session import authenticate, configure_logging, pick_device_name
from neakasa_litterbox_sdk import CleaningMode, NeakasaError


async def main() -> int:
    configure_logging()
    try:
        mode = CleaningMode[sys.argv[1].upper()]
        interval = int(sys.argv[2])
    except IndexError, KeyError, ValueError:
        print("Usage: set_cleaning_schedule.py smart|cycle <interval>", file=sys.stderr)

        return 2

    try:
        client, _ = await authenticate()
        device_name = await pick_device_name(client)
        await client.set_cleaning_schedule(device_name, mode, interval)
    except NeakasaError as exc:
        print(f"SDK error: {exc}", file=sys.stderr)

        return 1

    print(f"Cleaning schedule of {device_name}: {mode.name} / {interval}.")

    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
