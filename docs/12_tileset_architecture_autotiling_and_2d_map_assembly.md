---
doc_id: tileset-architecture-autotiling-and-2d-map-assembly
title: Tileset Architecture, Autotiling (Dual-Grid/Wang/Blob) & 2D Top-Down Map Assembly
topic: map-and-tileset-design
kind: design-guide
scope: 2D Top-Down RPG Map Assembly, Tiled & LDtk
difficulty: beginner-to-advanced
tags: tileset, autotile, dual-grid, wang-16, blob-47, tiled, ldtk, layers, elevation, cliffs, tardis-scale, griditis, environmental-dressing
sources:
  - Jess Hammer (jess::codes) — Draw Fewer Tiles by Using a Dual-Grid System
  - Tiled Map Editor Documentation — Layers, Automapping & Worlds
  - LDtk Documentation — Layers, Auto-Layers & World Setup
  - Slynyrd — Pixelblog 20: Top-Down Tiles
  - The Level Design Book — Environment Art & Landscape Massing
---

# Tileset Architecture, Autotiling & 2D Top-Down Map Assembly

Randomly painting tiles onto one flat layer produces jarring grid seams ("griditis"), unreadable cliff heights, players clipping behind roofs or floating over walls, and bloated 300-tile sheets that take months to draw. Veteran 2D map designers structure every map around a **canonical layer stack**, **minimal autotile systems**, **clear 3/4 elevation contracts**, and **organic prop dressing**.

---

## 1. Canonical 7-Layer Stack (Tiled / LDtk / Unity Tilemap)

Never mix floor tiles, walls, roofs, and triggers onto 1–2 layers. Standardize this 7-layer architecture across every room and overworld map:

| Layer Index | Layer Name | Contents | Rendering / Collision Rule |
|---|---|---|---|
| `0` | `Ground_Base` | Solid dirt, grass, stone slab, deep water fill | **No collision**; muted low contrast (`25–45%` contrast) |
| `1` | `Ground_Transition` | Autotiled shorelines, paths, carpets, cobblestone edges | **No collision**; alpha-blended or autotile-masked over Layer 0 |
| `2` | `Ground_Decals` | Cracks, moss patches, puddle reflections, blood/ash, contact shadows | **No collision**; breaks tile repetition |
| `3` | `Walls_Cliffs` | Cliff faces, wall bases, fences, water banks, deep pits | **Solid ground collision** (`CompositeCollider2D` / IntGrid wall) |
| `4` | `Actors_And_Props_YSort` | Player, NPCs, enemies, trees, crates, statues, torches, doors | **Y-sorted by bottom feet pivot** (`y_sort_origin`); feet collider at base |
| `5` | `Overhangs_Roofs` | Tree canopies, archways, bridge railings, building roofs, upper wall tops | **Always renders ABOVE Layer 4** (fade alpha to `35%` when player passes behind) |
| `6` | `Logic_And_Nav` | Door warps, spawn points, aggro triggers, AI waypoints, puzzle conduits | **Editor-only / invisible at runtime** |

---

## 2. Autotile Systems Compared (Dual-Grid vs. Wang 16 vs. Blob 47)

| System | Tiles Needed Per Terrain | Visual Quality & Corner Feel | Best Use Case |
|---|---|---|---|
| **Dual-Grid 15-Tile** (Oskar Stålberg / Jess Hammer) | **`15` tiles** (+`1` empty) per terrain pair | **Organic, rounded, zero sharp 90° pixel corners**; visual tile grid is offset by `(0.5, 0.5)` tile from logic IntGrid | **Top recommendation** for indie 2D RPGs: cuts art workload by `3x` while looking hand-painted |
| **Wang 16 (4-Bit Edge/Corner)** | `16` tiles | Clean orthogonal paths/rooms; slightly boxy corners | Simple dungeon floors, interior walls, roads |
| **Blob 47 (8-Bit Bitmask)** | `47` tiles | Crisp inner + outer corners on same-grid walls | Classic dungeon walls, cliffs requiring exact inner/outer bevels without half-tile offset |

### How Dual-Grid Works
1. Store gameplay logic and collision on the **World Grid** (`IntGrid`: `0 = Dirt`, `1 = Grass`).
2. Render visuals on a **Display Grid offset by `(-0.5, -0.5)` tiles**, where each display cell samples the **4 surrounding world cells** (Top-Left, Top-Right, Bottom-Left, Bottom-Right -> `2^4 = 16` combinations, `15` visible + `1` empty).
3. Result: Even 1-tile-wide paths automatically get smooth rounded corners and natural overhangs without drawing 47-tile corner edge cases.

---

## 3. Minimal Viable Biome Tileset Budget (`~48–64` Core Tiles)

Avoid drawing 300 bespoke tiles for one biome. Cover 90% of a region cleanly with this tight manifest:
- **Base Ground (`4–6` tiles)**: `1` main neutral tile (`70%` weight) + `2–3` subtle noise variants (`20%`) + `1–2` rare accent tiles (`10%`, pebbles/clover).
- **Primary Transition Autotile (`15` Dual-Grid or `16` Wang)**: e.g., Grass <-> Dirt Road or Stone <-> Moss.
- **Water / Chasm Autotile (`15` tiles)**: Shore edges + `2–3` animated foam/ripple frames.
- **Wall / Cliff Kit (`12–16` tiles)**: Top cap, `1U` or `2U` vertical front face, left/right side edges, inner/outer bottom corners, staircase (`>= 2U` wide).
- **Ground Decals (`6–8` tiles)**: Cracks, leaf litter, flagstones, scorch marks.

---

## 4. 3/4 Top-Down Elevation, Cliffs & Interior "TARDIS" Scale

### Making Elevation Read Unambiguously
Players fall off ledges or walk into invisible walls when cliff height is ambiguous:
1. **Consistent Cliff Height**: Use **`1.0 U` (`16/32px`)** for low step ledges and **`2.0 U` (`32/64px`)** for impassable cliffs/dungeon walls. Never mix arbitrary `13px` and `29px` wall heights on the same map.
2. **Three-Part Vertical Read**: Every elevated plateau needs **(a) Top Cap rim**, **(b) Shaded Vertical Front Face**, and **(c) Soft Ground Contact Shadow** at the base.
3. **Staircases & Bridges**: Make stairs `>= 2U` wide with distinct horizontal step lines and side rails so players immediately spot elevation connections.

### The Interior-to-Exterior "TARDIS" Rule
In 2D top-down RPGs (*A Link to the Past*, *Stardew Valley*, *Pokémon*), a house exterior might look compact (`4×4` tiles) on an overworld street, yet entering the door loads an interior room **`1.5x–2.5x` larger** (`11×9` to `15×11` tiles):
- Why: Camera padding, comfortable movement around tables/NPCs, and readable furniture layouts require far more tile area inside than looks natural on a tight town street!

---

## 5. Breaking "Griditis" & Environmental Prop Dressing

Maps feel robotic when rooms are strict rectangles filled with evenly spaced trees. Fix "griditis" in 4 steps:
1. **Stagger Room Silhouettes**: Cut alcoves, bay corners, pillars, or beveled edges into rectangular arenas (`15×11` with `2×2` corner pillars feels dynamic; bare `15×11` feels like a spreadsheet).
2. **Weighted Random Floor Variants**: Scatter subtle tile variants at `70% / 20% / 10%` weights (never `33% / 33% / 33%`, which looks noisy!).
3. **Rule of 3 Prop Clusters (Large -> Medium -> Small)**: Group props around corners and landmarks instead of random uniform scatter:
   - `1` **Large Anchor** (oak tree, ruin pillar, market stall)
   - `1–2` **Medium Supports** (crates, bench, bush)
   - `2–3` **Small Scatter** (pebbles, flowers, fallen leaves, mushrooms)
4. **Preserve Combat Clearances**: Keep prop clusters along walls, corners, and intentional cover islands—never drop random `1×1` stump colliders inside `2–3U` combat choke points.
