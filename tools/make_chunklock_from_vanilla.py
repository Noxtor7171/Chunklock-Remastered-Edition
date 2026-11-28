#!/usr/bin/env python3
"""Apply only the Horizon compatibility fixes to the original vanilla pack.

Base: chunklock_2.1.0_26.3.zip (all loot logic untouched, light-blue borders).
Changes:
  * bare loot ids -> minecraft: namespaced ids (Horizon's strict codec)
  * display view_range 0.2 -> 20.0 (icons are otherwise invisible)
  * chunk counters use a macro that writes a literal number instead of a
    score text component that Horizon doesn't resolve on text displays
"""

from __future__ import annotations

import json
import re
import zipfile
from pathlib import Path

SOURCE = Path("/home/noxtor7171/chunklock_2.1.0_26.3.zip")
OUTPUT = Path("/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic).zip")

PREFIXES = (
    (re.compile(r'("type"\s*:\s*")item(\s*")'), r"\1minecraft:item\2"),
    (re.compile(r'("type"\s*:\s*")loot_table(\s*")'), r"\1minecraft:loot_table\2"),
    (re.compile(r'("function"\s*:\s*")set_count(\s*")'), r"\1minecraft:set_count\2"),
)
VIEW_RANGE = (re.compile(r"view_range:\s*0\.2f?"), "view_range: 20.0f")

SIDES = (
    ("west", "West"),
    ("south", "South"),
    ("north", "North"),
    ("east", "East"),
)
SET_TEXT = '$data modify entity @s text set value {"text":"$(count)","color":"white"}\n'
DISPLAYS = "@e[tag=chunkUnlockItemCountDisplay,tag=chunkSide{side}]"
MARKER = "@e[type=minecraft:marker,tag=chunkMarker,tag=locked,sort=nearest,limit=1,y=80]"
UPDATE = (
    "execute as {displays} store result storage chunklock:count count int 1 "
    "run scoreboard players get {marker} ChunklockChunkItemCount\n"
    "execute as {displays} run function chunklock:chunk_items/set_count_text "
    "with storage chunklock:count\n"
)


def main() -> None:
    with zipfile.ZipFile(SOURCE) as src, zipfile.ZipFile(
        OUTPUT, "w", zipfile.ZIP_DEFLATED
    ) as dst:
        for info in src.infolist():
            data = src.read(info.filename)
            if info.filename.endswith(".json"):
                text = data.decode("utf-8")
                for pattern, replacement in PREFIXES:
                    text = pattern.sub(replacement, text)
                json.loads(text)
                data = text.encode("utf-8")
            elif info.filename.endswith(".mcfunction"):
                text = data.decode("utf-8")
                text = VIEW_RANGE[0].sub(VIEW_RANGE[1], text)
                for suffix, tag_side in SIDES:
                    name = (
                        "data/chunklock/function/chunk_items/"
                        f"update_chunk_item_{suffix}.mcfunction"
                    )
                    if info.filename == name:
                        replacement = UPDATE.format(
                            displays=DISPLAYS.format(side=tag_side), marker=MARKER
                        )
                        lines = []
                        for line in text.splitlines(keepends=True):
                            if (
                                "text set value {score:" in line
                                and "ChunklockChunkItemCount" in line
                            ):
                                lines.append(replacement)
                            else:
                                lines.append(line)
                        text = "".join(lines)
                        break
                data = text.encode("utf-8")
            dst.writestr(info, data)
        dst.writestr(
            "data/chunklock/function/chunk_items/set_count_text.mcfunction",
            SET_TEXT.encode("utf-8"),
        )
    print(f"wrote {OUTPUT} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
