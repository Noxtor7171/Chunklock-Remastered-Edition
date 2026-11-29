# Chunklock Remastered Edition

<img align="right" src="pack.png" alt="Chunklock Remastered Edition" title="Chunklock Remastered Edition" height="72" />

![Chunklock Remastered Edition](https://github.com/Noxtor7171/Chunklock-Remastered-Edition/raw/refs/heads/main/pack.png)

> **Unofficial fork.** This is not the official Chunklock project and is not
> endorsed by its authors. It is based on
> [Chunklock](https://modrinth.com/datapack/chunklock) by **Delta Lore &
> Quillbee**, licensed **Apache-2.0**.

A brand new way to play Minecraft.

Support for [Horizon](https://github.com/horizon-rust/horizon) is being added
gradually and is **still very experimental**. Vanilla Minecraft comes first:
every change in this fork must preserve vanilla behaviour before it adds
Horizon compatibility.

## Supported versions

Minecraft Java Edition **26.3** only. Older versions are intentionally not
targeted: the upstream Chunklock release already serves 1.20.x / 1.21.x, and
this fork's whole purpose is 26.x content plus Horizon compatibility. Splitting
effort across versions we cannot test would only add risk.

## Original description (from the upstream Modrinth page)

![Chunklock Remastered logo](https://github.com/Noxtor7171/Chunklock-Remastered-Edition/raw/refs/heads/main/docs/assets/logo_chunklock_re.png)

The logo here is a colour-corrected derivative of the upstream
[Chunklock logo](https://cdn.modrinth.com/data/Z5JdfNas/images/030d36916263adfbc920ee5fbf904bb773eff044.png)
made for this unofficial fork. The original remains the property of Delta
Lore & Quillbee.

# A Brand New Way to Play Minecraft

## Made By Delta Lore & Quillbee

## Known Limitations

Chunklock does NOT play well with Optifine, please keep that in mind if you are experiencing issues with chunk boundaries not rendering or partially rendering.

The Lunar client also does not play well with Chunklock. You will not see the item displays when using the Lunar client. This is a bug with their client and not Chunklock.

Chunklock has been reported to not work with Viabackward, a Spigot plugin.

## Overview

Chunklock offers a fresh and challenging gameplay twist by locking every chunk in the world, except for the one you start in. To unlock new chunks, you must pay a cost in items, with the required items determined by the biome of the chunk. This concept transforms Minecraft into a resource management and exploration-driven adventure, encouraging you to explore diverse biomes and strategically gather resources.

## Key Features

- **Unlock the Unknown**: Your Minecraft world starts small, with only one unlocked chunk. As you venture forth, you'll need to gather specific items unique to each biome to unlock new chunks. This dynamic approach ensures every journey is unique and keeps you on your toes.

- **Resource Management**: Chunklock emphasizes resource management and strategy. To progress, you must carefully plan and prioritize which biomes to explore first, optimizing your resource gathering to unlock more chunks efficiently.

- **Multiplayer Compatibility**: Whether you prefer cooperative play or competitive challenges, Chunklock fully supports multiplayer. We recommend a maximum of 6 players and at least 8GB of RAM. 

- **Regular Updates**: Quillbee and I are committed to keeping Chunklock up-to-date with Minecraft's latest versions, ensuring compatibility and a fresh experience with each update.

- **Works With Any Seed**: Chunklock is desgined to be played on any Minecraft map. It's just a datapack!

- **Compatibility**: Chunklock has been tested alongside popular datapacks like Skyblock Infinite, ensuring a working and fun gameplay experience for those who love to mix and match their Minecraft adventures.

## Important Commands

All of Chunklock's commands are /triggers that can be run by players with OP permission. Here are the following commands:

`/trigger ChunkDifficulty` - Changes the difficulty of chunklock. You can only run this command in a fresh world with no chunks unlocked.

`/trigger ChunkSpreadPlayers` - Spread players around the world in a 1000 x 1000 area, respecting teams. This will also set the player's spawns where they are teleported to.

`/trigger ChunkHideUnlockTitle` - Do not show a title message when new chunks are unlocked. This is per-player.

`/trigger ChunkShowUnlockTitle` - Show a title message when new chunks are unlocked. This is per-player.

`/trigger ChunkReroll` - Easy mode only. Reroll a chunk for free. You must be close to and facing the chunk you'd like to reroll.

`/trigger ChunkUninstall` - remove Chunklock. See the uninstall section before for more details.


## How to Get Started

Installing Chunklock is a breeze. Simply add the datapack to your world's datapacks folder, and you're ready. There are no client-side resource packs required, making it accessible for both single-player and multiplayer experiences.

## How to Uninstall

If you accidentally install Chunklock in a world and you’d like to entirely remove it, you can run `/trigger ChunkUninstall`. Note: this will only remove locked chunks that are currently loaded in the world. To delete any leftover borders or items you can run `/kill @e[tag=chunklock]` while near those objects.

## Curious as to How Chunklock Was Made?

Check out Quillbee's Video! https://youtu.be/ApBjs3GE4cI?si=b8sng9FdoOAzVaRt

## Changes in this fork

Applied as separate commits, in order, after the verbatim upstream import:

1. **Horizon compatibility core** — bare loot ids are namespaced
   (`minecraft:item`, `minecraft:loot_table`, `minecraft:set_count`), display
   `view_range` is raised from `0.2` to `20.0`, and chunk counters use a macro
   that writes a literal number (Horizon does not resolve a score text
   component on text displays).
2. **26–26.3 content** — a `new_versions` loot table with items and blocks
   introduced in 26.x, referenced from every biome table.
3. **Dappled Forest** — its own unlock table with poplar wood and shelf
   mushroom, plus the matching roll line.

The compat-only build keeps vanilla loot logic untouched: no count rewrites,
no loot-dialect migration and no tick/display throttling.

## Which zip to use

Both are Minecraft 26.3 datapacks using the vanilla pack format `[121,0]`.

- **`chunklock-remastered-26.3-play.zip`** — the practical build for
  playing. It has the same compatibility fixes plus three optimisations: a
  16-tick throttle for the heavy section, 3/3/2 stacked block displays instead
  of 6/5/3, and unlock-item displays following the player every tick. On
  Horizon this measured about **18.65 ms** instead of 26.5 ms after 11 unlocked
  chunks.
- **`chunklock-remastered-26.3-compat.zip`** — the compat-only build. It keeps
  the upstream schedule: the heavy section runs every 4 ticks
  (`ChunklockTickCounter matches ..3` in `tick.mcfunction`), and locked chunks
  use all 14 original stacked `block_display` entities (6 in the Overworld,
  5 in the Nether, 3 in the End). No optimisations. Use it when vanilla
  fidelity matters more than tick cost.

`pack.png` is kept here only for the icon shown above and is excluded from
the zips. The unpacked source in this repository is what `./build.sh` packages
as the compat zip; `tools/` holds the scripts that generated each step so all changes
remain inspectable. The play zip is the earlier A/B build kept as the
ready-to-use alternate.

## Licence

Apache License 2.0 — see [LICENSE](LICENSE). See [NOTICE](NOTICE) for the
upstream attribution and the list of substantive changes.
