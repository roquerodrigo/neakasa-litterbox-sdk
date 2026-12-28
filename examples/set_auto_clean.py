"""Toggle scheduled auto-cleaning on the device.

Picks the first device on the account (override with
``NEAKASA_DEVICE_NAME`` in ``.env`` for multi-device accounts). Pass
``off`` (default ``on``) to disable. The mode and the interval are
preserved; ``set_cleaning_schedule.py`` changes them. Run with::

    uv run python examples/set_auto_clean.py
    uv run python examples/set_auto_clean.py off
"""

from __future__ import annotations

import asyncio
import sys

from _session import authenticate, configure_logging, pick_device_name
from neakasa_litterbox_sdk import NeakasaError


async def main() -> int:
    configure_logging()
    enabled = sys.argv[1].lower() != "off" if len(sys.argv) > 1 else True

    try:
        client, _ = await authenticate()
        device_name = await pick_device_name(client)
        await client.set_auto_clean(device_name, enabled)
    except NeakasaError as exc:
        print(f"SDK error: {exc}", file=sys.stderr)

        return 1

    print(f"Auto-clean {'enabled' if enabled else 'disabled'} on {device_name}.")

    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
