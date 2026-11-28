#!/usr/bin/env python3
"""A/B: half as many stacked block_display entities per locked chunk.

The pack stacks 6 block displays vertically in the overworld (5 in Nether,
3 in End) because a very tall single display fades. This variant uses 3/3/2
with double height scale to cover roughly the same vertical range.
"""

from __future__ import annotations

import zipfile
from pathlib import Path

SOURCE = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items-tick16).zip"
)
OUTPUT = Path(
    "/home/noxtor7171/chunklock_2.1.0_26.3_horizon(vanilla-logic-new-versions-block-items-tick16-display3).zip"
)
TARGET = "data/chunklock/function/chunk_init/init_locked_chunk.mcfunction"

PLAN = {
    "minecraft:overworld": ([48, 112, 176], 64.001, 32.0005, "minecraft:light_blue_stained_glass"),
    "minecraft:the_nether": ([48, 72, 96], 32.001, 16.0005, "minecraft:yellow_stained_glass"),
    "minecraft:the_end": ([80, 128], 64.001, 32.0005, "minecraft:purple_stained_glass"),
}


def summon(dim: str, y: int) -> str:
    ys, scale, shift, block = PLAN[dim]
    scale_y = f"{scale}f"
    shift_y = f"-{shift}f"
    return (
        f"execute if dimension {dim} run summon block_display ~ {y} ~ "
        "{view_range: 255f, brightness: {sky: 15, block: 15}, "
        "transformation: {left_rotation: [0f, 0f, 0f, 1f], "
        "right_rotation: [0f, 0f, 0f, 1f], "
        f"translation: [-8.0005f, {shift_y}, -8.0005f], "
        f"scale: [16.001f, {scale_y}, 16.001f]}}, "
        f'block_state: "{block}", Tags: [chunklock]}}\n'
    )


def main() -> None:
    with zipfile.ZipFile(SOURCE) as src, zipfile.ZipFile(
        OUTPUT, "w", zipfile.ZIP_DEFLATED
    ) as dst:
        for info in src.infolist():
            data = src.read(info.filename)
            if info.filename == TARGET:
                lines = data.decode("utf-8").replace("\r\n", "\n").splitlines(keepends=True)
                out = []
                for line in lines:
                    if "run summon block_display" in line:
                        continue
                    out.append(line)
                marker = "# Block Display\n"
                assert marker in "".join(out)
                extra = []
                for dim, (ys, _, _, _) in PLAN.items():
                    for y in ys:
                        extra.append(summon(dim, y))
                text = "".join(out)
                text = text.replace(marker, marker + "".join(extra), 1)
                data = text.encode("utf-8")
            dst.writestr(info, data)
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()
