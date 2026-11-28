#!/usr/bin/env python3
"""Rename loot-table `function` keys to 26.3's `type`.

The Chunklock pack was written for an older loot JSON dialect where loot
functions use "function". Minecraft 26.3 and Horizon both read loot functions
from "type"; with "function" the whole set_count is silently ignored, which is
why every unlock price was 1 instead of sometimes 2.
"""

from __future__ import annotations

import json
import zipfile
from pathlib import Path

SOURCE = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items).zip"
)
OUTPUT = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items-lootfix).zip"
)


def rename(obj):
    if isinstance(obj, dict):
        out = {}
        for key, value in obj.items():
            if key == "function":
                out["type"] = rename(value)
            else:
                out[key] = rename(value)
        # 26.3 loot entries put their function(s) in "modifier", not in the
        # older "functions" array. Horizon reads entry["modifier"].
        fns = out.pop("functions", None)
        if isinstance(fns, list) and fns and out.get("type") != "minecraft:sequence":
            if len(fns) == 1:
                out["modifier"] = fns[0]
            else:
                out["modifier"] = {"type": "minecraft:sequence", "functions": fns}
        return out
    if isinstance(obj, list):
        return [rename(x) for x in obj]
    return obj


def main() -> None:
    changed = 0
    with zipfile.ZipFile(SOURCE) as src, zipfile.ZipFile(
        OUTPUT, "w", zipfile.ZIP_DEFLATED
    ) as dst:
        for info in src.infolist():
            data = src.read(info.filename)
            if "/loot_table/" in info.filename and info.filename.endswith(".json"):
                doc = json.loads(data)
                fixed = rename(doc)
                if fixed != doc:
                    changed += 1
                data = (json.dumps(fixed, ensure_ascii=False, indent=2) + "\n").encode(
                    "utf-8"
                )
            dst.writestr(info, data)
    print(f"wrote {OUTPUT}; {changed} loot tables updated")


if __name__ == "__main__":
    main()
