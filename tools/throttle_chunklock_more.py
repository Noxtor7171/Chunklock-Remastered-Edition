#!/usr/bin/env python3
"""A/B: Chunklock heavy work every 16 ticks; item-display repositioning too."""

from __future__ import annotations

import zipfile
from pathlib import Path

SOURCE = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items).zip"
)
OUTPUT = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items-tick16).zip"
)
TARGET = "data/chunklock/function/tick.mcfunction"
DISPLAY_LINE = (
    "execute as @e[type=minecraft:item_display,tag=chunkUnlockItemTypeDisplay] "
    "at @s run function chunklock:tick_chunk_item_displays\n"
)


def main() -> None:
    with zipfile.ZipFile(SOURCE) as src, zipfile.ZipFile(
        OUTPUT, "w", zipfile.ZIP_DEFLATED
    ) as dst:
        for info in src.infolist():
            data = src.read(info.filename)
            if info.filename == TARGET:
                text = data.decode("utf-8").replace("\r\n", "\n")
                assert DISPLAY_LINE in text
                text = text.replace(DISPLAY_LINE, "")
                text = text.replace(
                    "execute if score #global ChunklockTickCounter matches ..7 run return 0",
                    "execute if score #global ChunklockTickCounter matches ..15 run return 0",
                )
                marker = "# Tick chunk markers\n"
                assert marker in text
                text = text.replace(
                    marker,
                    "# Move unlock item displays to the player's render height (throttled)\n"
                    + DISPLAY_LINE
                    + marker,
                )
                data = text.encode("utf-8")
            dst.writestr(info, data)
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
