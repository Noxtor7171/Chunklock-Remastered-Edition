#!/usr/bin/env python3
"""Replace random set_count ranges with weighted fixed-count loot entries.

Horizon's set_count always takes the lower bound of a range. Vanilla's
weighted loot entry selection works, so a range {min:1,max:2} is expressed
as two entries: one with count 1 and one with count 2, with the original
weight split between them.
"""

from __future__ import annotations

import copy
import json
import zipfile
from pathlib import Path

SOURCE = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items).zip"
)
OUTPUT = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items-countfix).zip"
)


def fixed_count_functions(functions: list, value: int) -> list:
    out = copy.deepcopy(functions)
    for fn in out:
        if isinstance(fn, dict):
            count = fn.get("count")
            if isinstance(count, dict) and "min" in count and "max" in count:
                fn["count"] = value
    return out


def expand_entry(entry: dict) -> list[dict]:
    ranges = []
    for fn in entry.get("functions", []) or []:
        count = fn.get("count") if isinstance(fn, dict) else None
        if isinstance(count, dict) and "min" in count and "max" in count:
            lo, hi = int(count["min"]), int(count["max"])
            if hi > lo:
                ranges = list(range(lo, hi + 1))
            break
    if not ranges:
        return [entry]

    weight = entry.get("weight", 1)
    if not isinstance(weight, (int, float)):
        weight = 1
    weight = int(weight)
    # Keep the original total weight roughly intact.
    base = weight // len(ranges)
    remainder = weight - base * len(ranges)
    out = []
    for i, value in enumerate(ranges):
        clone = copy.deepcopy(entry)
        clone["weight"] = base + (1 if i < remainder else 0)
        clone["functions"] = fixed_count_functions(entry.get("functions", []), value)
        out.append(clone)
    return out


def main() -> None:
    changed = 0
    with zipfile.ZipFile(SOURCE) as src, zipfile.ZipFile(
        OUTPUT, "w", zipfile.ZIP_DEFLATED
    ) as dst:
        for info in src.infolist():
            data = src.read(info.filename)
            if "/loot_table/" in info.filename and info.filename.endswith(".json"):
                doc = json.loads(data)
                for pool in doc.get("pools", []):
                    entries = pool.get("entries", [])
                    new_entries = []
                    for entry in entries:
                        expanded = expand_entry(entry)
                        if len(expanded) != 1:
                            changed += 1
                        new_entries.extend(expanded)
                    pool["entries"] = new_entries
                data = (json.dumps(doc, ensure_ascii=False, indent=2) + "\n").encode(
                    "utf-8"
                )
            dst.writestr(info, data)
    print(f"wrote {OUTPUT}; expanded {changed} entries")


if __name__ == "__main__":
    main()
