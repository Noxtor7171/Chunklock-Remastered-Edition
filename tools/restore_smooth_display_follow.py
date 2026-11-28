#!/usr/bin/env python3
"""Move unlock-item displays back to every tick while keeping the 16-tick throttle."""

from __future__ import annotations

import zipfile
from pathlib import Path

SOURCE = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items-tick16-display3).zip"
)
OUTPUT = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items-tick16-display3-smooth).zip"
)
TARGET = "data/chunklock/function/tick.mcfunction"
LINE = (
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
                assert LINE in text
                text = text.replace(LINE, "")
                marker = "# Tick chunk item displays\n"
                text = text.replace(marker, marker + LINE, 1)
                text = text.replace(
                    "# Move unlock item displays to the player's render height (throttled)\n",
                    "",
                )
                data = text.encode("utf-8")
            dst.writestr(info, data)
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
