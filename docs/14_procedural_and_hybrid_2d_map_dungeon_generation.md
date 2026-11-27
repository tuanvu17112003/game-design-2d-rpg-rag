---
doc_id: procedural-and-hybrid-2d-map-dungeon-generation
title: Procedural & Hybrid 2D Map / Dungeon Generation (Room Stitching, Cyclic Graphs & WFC)
topic: procedural-generation
kind: design-guide
scope: 2D Top-Down RPG & Roguelite Map Generation
difficulty: intermediate-to-advanced
tags: procedural-generation, procgen, cyclic-dungeon, unexplored, binding-of-isaac, enter-the-gungeon, bsp, cellular-automata, wfc, poisson-disk, flood-fill
sources:
  - Joris Dormans — Cyclic Dungeon Generation (Unexplored / EPC2016)
  - Boris the Brave — Dungeon Generation in The Binding of Isaac & Wave Function Collapse Explained
  - Red Blob Games — Terrain from Noise & Polygonal Map Generation (mapgen2)
  - GDC — Derek Yu: Spelunky HD Postmortem & Spelunky 2
---

# Procedural & Hybrid 2D Map / Dungeon Generation

Naive procedural generation—running pure Perlin noise or random rectangle placement—creates **"oatmeal" maps**: monotonous, featureless corridors, dead-end mazes, unreachable quest rooms, and cramped `1`-tile doorways. Great procedural RPGs (*Spelunky*, *Hades*, *Enter the Gungeon*, *Unexplored*) combine **macro graph structure** with **hand-crafted micro room templates**.

---

## 1. The Golden Hybrid Pattern: Graph Structure + Hand-Crafted Rooms

Never generate combat arenas tile-by-tile from raw noise. Use a 2-tier pipeline:
1. **Macro Level (Graph Grammar / Layout Generator)**: Decides room count, branching, cycles, lock-and-key placement, shop/shrine rooms, and boss room distance.
2. **Micro Level (Hand-Crafted Room Templates)**: Picks curated `13×9U` or `17×13U` room blueprints authored by a human designer (with guaranteed cover, flanking lanes, and `>= 2U` doors) and swaps enemy waves/props inside tagged slots.

**Why It Works**: Every single room plays as crisply as a hand-built Zelda room, while the **order, connections, and encounters** stay fresh every run.

---

## 2. Cyclic Dungeon Generation (*Unexplored* / Joris Dormans)

Standard tree-based dungeon generators (`Room -> Branch -> Dead End`) force tedious backtracking. **Cyclic Dungeon Generation** builds dungeons out of **connected loops (cycles)** instead of dead-end trees:

```text
[Entrance] ---> [Combat Room] ---> [Key Vault]
    ^                                   |
    |                                   v
[One-Way Shortcut] <--- [Puzzle/Trap] <-+
    |
    +--- (Key Lock) ---> [Antechamber] ---> [Boss]
```

### Core Cycle Patterns to Implement
- **Lock-and-Key Loop**: Player sees the locked Boss Gate near Entrance, takes the East wing loop, fights through 3 rooms, grabs the Key, and unlocks a **shortcut back to Entrance** right next to the Boss Gate.
- **Risk-Reward Bypass**: A dangerous shortcut through a trap/elite room vs a longer safer flank route.
- **Hazard-Then-Reward Loop**: Entering a loop triggers a lockdown or boulder chase that ends back at safety with loot.

---

## 3. Algorithm Selection Matrix (Use the Right Tool Per Biome)

| Algorithm | Best Used For | Strengths | Fatal Weakness & Fix |
|---|---|---|---|
| **Template Stitching / Grid Expansion** (*Isaac*, *Gungeon*, *Spelunky*) | Action RPG dungeons, interiors, roguelite floors | Preserves hand-crafted combat flow & metrics | Looks boxy if all rooms are `1×1` -> add `2×1`, `1×2`, `2×2` L-shaped rooms |
| **Cyclic Graph Grammar** (*Unexplored*) | Zelda-like puzzle/adventure dungeons | Guarantees loops, shortcuts & lock-key pacing | Harder to pack cleanly onto grid -> use spring/grid relaxation + corridor connectors |
| **BSP (Binary Space Partitioning)** | Classic roguelike rooms, fortresses, catacombs | Zero overlapping rooms; easy rectangular bounds | Straight lifeless hallways -> merge adjacent leaves & carve irregular alcoves |
| **Cellular Automata** | Natural caverns, underground rivers, marshes | Organic curved walls & cavern pockets | Creates disconnected islands -> **must run Flood-Fill** to connect or cull isolated pockets |
| **Wave Function Collapse (WFC)** | Local tile/prop detailing & coherent villages | Respects neighbor adjacency rules automatically | Contradictions/backtracking slow on large maps -> constrain to small chunks (`16×16`) with fallback |
| **Layered Noise + Moisture/Elevation** (*Red Blob Games*) | Overworld continents, biomes, forests | Smooth transitions across elevation & moisture | Unplayable without POI stamping -> carve explicit roads (`A*`) between towns & dungeons |
| **Poisson Disk Sampling** | Scattering trees, rocks, shrines, herb nodes | Natural organic spacing; never clumps on top of itself | Enforce exclusion masks around roads, doors, and `>= 3U` spawn pads |

---

## 4. Mandatory Post-Generation Validation Gates (Zero Broken Seeds)

Every procedural generator **must** run this deterministic validation pass before fading in the player:

1. **Seeded Determinism**: Accept an explicit `uint64 seed` (logged to console/save) so any buggy layout is 100% reproducible.
2. **Flood-Fill / BFS Reachability**: Run BFS from `Player_Spawn`. Assert `100%` of `Required_Keys`, `Quest_Targets`, `Shop`, and `Boss_Door` are reachable *respecting lock-key prerequisites*. If unreachable -> **reject and regenerate** (max retries) or carve an `A*` emergency tunnel.
3. **Corridor Width & Doorway Clearance (`>= 2U`)**: Run a `2×2` morphological clearance check along critical paths so diagonal cave corners never pinch down to `1U` impassable cracks.
4. **Safe Spawn Buffer (`>= 3U`)**: Never place spikes, pits, or active enemy spawns within `3U` of any room entrance or level start.
5. **Pacing & Difficulty Bounds**: Enforce minimum hop distance from `Entrance` to `Boss` (`>= 5` rooms) and ensure at least `1` Shop/Heal shrine sits before the Boss.
