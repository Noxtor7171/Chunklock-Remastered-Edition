#!/usr/bin/env python3
"""Add items/blocks introduced in 26–26.3 to the working Chunklock pack.

The new ids are derived from the real client jars: every item/block model file
present in 26.3 but absent in 1.21.11. They go into one new loot table, which
is referenced from each biome table with a small weight. Nothing else in the
working pack is changed.
"""

from __future__ import annotations

import json
import zipfile
from pathlib import Path

BASE = Path("/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic).zip")
OUTPUT = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items).zip"
)
OLD_JAR = Path(
    "/home/noxtor7171/.local/share/PrismLauncher/libraries/com/mojang/minecraft/"
    "1.21.11/minecraft-1.21.11-client.jar"
)
NEW_JAR = Path(
    "/home/noxtor7171/.local/share/PrismLauncher/libraries/com/mojang/minecraft/"
    "26.3/minecraft-26.3-client.jar"
)
REGISTRIES = Path(
    "/home/noxtor7171/.local/share/horizon-launcher/versions/"
    "nightly-2026-11-22-2b77287/.local/horizon-client/26.3/registries.json"
)
NEW_TABLE = "data/chunklock/loot_table/generic/block/new_versions.json"
NEW_ENTRY = {
    "type": "minecraft:loot_table",
    "weight": 10,
    "value": "chunklock:generic/block/new_versions",
}


def asset_ids(jar: Path, folder: str) -> set[str]:
    with zipfile.ZipFile(jar) as z:
        return {
            n.split("/")[-1][:-5]
            for n in z.namelist()
            if n.startswith(folder) and n.endswith(".json")
        }


def main() -> None:
    old_items = asset_ids(OLD_JAR, "assets/minecraft/items/")
    new_items = asset_ids(NEW_JAR, "assets/minecraft/items/")
    old_blocks = asset_ids(OLD_JAR, "assets/minecraft/blockstates/")
    new_blocks = asset_ids(NEW_JAR, "assets/minecraft/blockstates/")
    # Technical / collectible / mob-specific items are a silly price for a
    # chunk unlock.  Maps are removed explicitly at the reporter's request.
    excluded = (
        "_map",
        "spawn_egg",
        "_bucket",
        "music_disc_",
        "armor_stand",
        "command_block",
        "structure_block",
        "barrier",
        "bedrock",
        # wool-based blocks are needlessly expensive as an unlock price
        "wool",
        "cushion",
    )
    added_items = sorted(
        i
        for i in new_items - old_items
        if not any(word in i for word in excluded)
    )
    added_blocks = sorted(
        b
        for b in new_blocks - old_blocks
        if not any(word in b for word in excluded)
    )
    registry = json.loads(REGISTRIES.read_text())
    item_registry = set(registry["minecraft:item"]["entries"])
    added_items = [i for i in added_items if f"minecraft:{i}" in item_registry]

    table = {
        "pools": [
            {
                "rolls": 1,
                "entries": [
                    {
                        "type": "minecraft:item",
                        # sulfur blocks belong to rare geyser/biome pockets:
                        # five times rarer than the other new items
                        "weight": 1 if "sulfur" in i else 5,
                        "name": f"minecraft:{i}",
                    }
                    for i in added_items
                ],
            }
        ]
    }
    table_bytes = (json.dumps(table, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

    biomes_changed = 0
    with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(
        OUTPUT, "w", zipfile.ZIP_DEFLATED
    ) as dst:
        for info in src.infolist():
            data = src.read(info.filename)
            if (
                info.filename.startswith("data/chunklock/loot_table/biome/")
                and info.filename.endswith(".json")
            ):
                doc = json.loads(data)
                entries = doc["pools"][0]["entries"]
                if not any(e.get("value") == NEW_ENTRY["value"] for e in entries):
                    entries.append(NEW_ENTRY)
                    data = (json.dumps(doc, ensure_ascii=False, indent=2) + "\n").encode(
                        "utf-8"
                    )
                    biomes_changed += 1
            dst.writestr(info, data)
        dst.writestr(NEW_TABLE, table_bytes)
    print(
        f"wrote {OUTPUT}: {len(added_items)} new items "
        f"({len(added_blocks)} of them blocks), {biomes_changed} biome tables updated"
    )


if __name__ == "__main__":
    main()
