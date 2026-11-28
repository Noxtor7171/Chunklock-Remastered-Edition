#!/usr/bin/env python3
"""A/B test: run Chunklock's heavy per-4-tick section every 8 ticks instead."""

from __future__ import annotations

import zipfile
from pathlib import Path

SOURCE = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items).zip"
)
OUTPUT = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items-tickthrottle).zip"
)
TARGET = "data/chunklock/function/tick.mcfunction"
OLD = "execute if score #global ChunklockTickCounter matches ..3 run return 0"
NEW = "execute if score #global ChunklockTickCounter matches ..7 run return 0"


def main() -> None:
    with zipfile.ZipFile(SOURCE) as src, zipfile.ZipFile(
        OUTPUT, "w", zipfile.ZIP_DEFLATED
    ) as dst:
        for info in src.infolist():
            data = src.read(info.filename)
            if info.filename == TARGET:
                text = data.decode("utf-8")
                assert OLD in text, "tick counter line not found"
                data = text.replace(OLD, NEW).encode("utf-8")
            dst.writestr(info, data)
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
