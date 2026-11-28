#!/usr/bin/env python3
"""Give Dappled Forest its own unlock table with poplar wood and shelf mushroom."""

from __future__ import annotations

import json
import zipfile
from pathlib import Path

PACK = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items).zip"
)
POPLAR_TABLE = "data/chunklock/loot_table/generic/wood/poplar.json"
BIOME_TABLE = "data/chunklock/loot_table/biome/dappled_forest.json"
ROLL_FUNCTION = "data/chunklock/function/chunk_items/roll_chunk_unlock_item.mcfunction"
BIOME_LINE = (
    "execute if biome ~ ~ ~ dappled_forest run loot replace entity @s "
    "weapon.mainhand loot chunklock:biome/dappled_forest\n"
)

POPLAR = (
    ("poplar_log", 100),
    ("stripped_poplar_log", 60),
    ("poplar_wood", 40),
    ("stripped_poplar_wood", 30),
    ("poplar_planks", 80),
    ("poplar_slab", 50),
    ("poplar_stairs", 50),
    ("poplar_fence", 30),
    ("poplar_fence_gate", 20),
    ("poplar_door", 20),
    ("poplar_trapdoor", 20),
    ("poplar_button", 20),
    ("poplar_pressure_plate", 20),
    ("poplar_sign", 15),
    ("poplar_hanging_sign", 15),
    ("poplar_boat", 10),
    ("poplar_chest_boat", 10),
    ("poplar_sapling", 15),
    ("orange_poplar_leaves", 30),
    ("red_poplar_leaves", 30),
    ("yellow_poplar_leaves", 30),
)
ONE = [{"function": "minecraft:set_count", "count": 1}]


def loot_table(entries: list[dict]) -> bytes:
    return (json.dumps({"pools": [{"rolls": 1, "entries": entries}]}, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def main() -> None:
    poplar = loot_table(
        [
            {
                "type": "minecraft:item",
                "weight": weight,
                "name": f"minecraft:{item}",
                "functions": ONE,
            }
            for item, weight in POPLAR
        ]
    )
    biome = loot_table(
        [
            {
                "type": "minecraft:loot_table",
                "weight": 100,
                "value": "chunklock:generic/block/dirt",
                "functions": ONE,
            },
            {
                "type": "minecraft:loot_table",
                "weight": 100,
                "value": "chunklock:generic/wood/poplar",
                "functions": ONE,
            },
            {
                "type": "minecraft:item",
                "weight": 20,
                "name": "minecraft:shelf_mushroom",
                "functions": ONE,
            },
            {
                "type": "minecraft:loot_table",
                "weight": 10,
                "value": "chunklock:generic/block/new_versions",
                "functions": ONE,
            },
        ]
    )
    scratch = PACK.with_suffix(".tmp")
    with zipfile.ZipFile(PACK) as src, zipfile.ZipFile(
        scratch, "w", zipfile.ZIP_DEFLATED
    ) as dst:
        for info in src.infolist():
            data = src.read(info.filename)
            if info.filename == ROLL_FUNCTION:
                text = data.decode("utf-8")
                if "dappled_forest" not in text:
                    lines = text.splitlines(keepends=True)
                    for i, line in enumerate(lines):
                        if "if biome ~ ~ ~ dark_forest" in line:
                            lines.insert(i, BIOME_LINE)
                            break
                    else:
                        lines.append(BIOME_LINE)
                    data = "".join(lines).encode("utf-8")
            dst.writestr(info, data)
        added = set()
        for name, data in ((POPLAR_TABLE, poplar), (BIOME_TABLE, biome)):
            if name not in {i.filename for i in src.infolist()}:
                dst.writestr(name, data)
                added.add(name)
    scratch.replace(PACK)
    print(f"updated {PACK}; added {sorted(added)}")


if __name__ == "__main__":
    main()
