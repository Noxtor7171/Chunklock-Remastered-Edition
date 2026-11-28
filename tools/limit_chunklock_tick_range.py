#!/usr/bin/env python3
"""Only tick Chunklock markers/interactions/displays near a player."""

from __future__ import annotations

import zipfile
from pathlib import Path

SOURCE = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items-tick16).zip"
)
OUTPUT = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items-tick16-nearby).zip"
)
TARGET = "data/chunklock/function/tick.mcfunction"
REPLACEMENTS = {
    "execute as @e[type=minecraft:item_display,tag=chunkUnlockItemTypeDisplay] at @s run function chunklock:tick_chunk_item_displays":
        "execute at @a as @e[type=minecraft:item_display,tag=chunkUnlockItemTypeDisplay,distance=..64] at @s run function chunklock:tick_chunk_item_displays",
    "execute as @e[type=marker,tag=chunkMarker] at @s run function chunklock:tick_chunk_marker":
        "execute at @a as @e[type=marker,tag=chunkMarker,distance=..64] at @s run function chunklock:tick_chunk_marker",
    "execute as @e[type=minecraft:interaction,tag=chunklock] at @s run function chunklock:tick_chunk_interactions":
        "execute at @a as @e[type=minecraft:interaction,tag=chunklock,distance=..64] at @s run function chunklock:tick_chunk_interactions",
}


def main() -> None:
    with zipfile.ZipFile(SOURCE) as src, zipfile.ZipFile(
        OUTPUT, "w", zipfile.ZIP_DEFLATED
    ) as dst:
        for info in src.infolist():
            data = src.read(info.filename)
            if info.filename == TARGET:
                text = data.decode("utf-8").replace("\r\n", "\n")
                for old, new in REPLACEMENTS.items():
                    assert old in text, old
                    text = text.replace(old, new)
                data = text.encode("utf-8")
            dst.writestr(info, data)
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
