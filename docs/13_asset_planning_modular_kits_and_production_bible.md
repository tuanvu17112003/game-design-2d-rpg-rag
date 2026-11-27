---
doc_id: asset-planning-modular-kits-and-production-bible
title: Asset Planning, Modular Kits, Affordances & 2D Production Bible
topic: asset-and-modular-kits
kind: architecture-guide
scope: Game & Level Asset Planning (2D Top-Down RPG)
difficulty: beginner-to-advanced
tags: asset-manifest, modular-kit, affordance, landmarks, mixels, pivot, texel-density, lighting-direction, scope-control
sources:
  - The Level Design Book — Modular Kit Design & Environment Art
  - GDC — Fallout 4's Modular Level Design
  - GDC — Level and Quest Design Collaboration (Skyrim to Starfield)
  - Slynyrd & FinalBossBlues — Top-Down Environment Production Workflows
---

# Asset Planning, Modular Kits, Affordances & 2D Production Bible

Without an **Asset Manifest** and **Modular Kit Contract**, AI agents and small teams generate dozens of mismatched one-off sprites: houses at different pixel scales ("mixels"), interactive chests indistinguishable from background crates, and 40 unique props used once. Veteran teams design **reusable modular kits** locked to strict spatial and visual specs before commissioning or generating art.

---

## 1. The 4-Bucket Biome Asset Manifest

Before authoring any region, categorize every visual asset into 4 strict buckets with hard scope caps:

| Bucket | Purpose | Budget per Biome | Design Rules |
|---|---|---|---|
| **1. Structural Modular Kit** | Floors, walls, cliffs, bridges, stairs, fences | `1` tileset (`~48–64` tiles) + `2–3` wall trims | Must snap cleanly to `1U` grid (`16px` or `32px`); zero gaps or z-fighting |
| **2. Hero Landmarks** | Focal orientation points ("weenies") | `1–2` per major zone/junction | High silhouette recognition (statue, fountain, giant dead tree, ruin gate) |
| **3. Interactive Affordances** | Gameplay-bearing objects | `6–10` shared across game | Doors, chests, levers, cracked walls, shrines, breakable pots—**must pop visually** |
| **4. Modular Clutter & Foliage** | Environmental storytelling & mood | `8–12` reusable props | Rocks, bushes, barrels, banners, lanterns—grouped into Rule-of-3 clusters |

**Scope Rule**: Never create a bespoke prop used in only 1 room unless it is a critical **Boss / Story Landmark**. Every standard prop must appear in **at least 3–5 places** across the biome.

---

## 2. Modular Kit Engineering Contracts (*Level Design Book* + *Fallout 4* GDC)

1. **Grid & Power-of-Two Snap (`16px` or `32px` = `1U`)**:
   - Every architectural wall, doorway, bridge, and rug segment must be an exact integer multiple of `1U` (`1×1`, `2×1`, `2×2`, `3×2`), with doorways standardized to **`2U` or `3U`** width so any doorway swaps seamlessly during iteration.
2. **Uniform Pixel / Texel Density (Zero Mixels)**:
   - Lock a single canonical **Pixels Per Unit (`PPU`)** across the entire game (e.g., `16px = 1U` or `32px = 1U`). Never mix `16px` tiles with `64px` high-res boss sprites or scaled `0.73x` bushes.
3. **Standardized Pivot & Footprints**:
   - **Tilemap Tiles**: Top-left or grid-center consistently.
   - **Y-Sorted Props & Actors**: Pivot strictly at **bottom-center feet contact point** (`(0.5, 0.0)` in Unity bottom-up or `(w/2, h)` top-down).
   - **Collision Footprint**: Document exact walkable vs blocked tile footprint on every multi-tile prop (`e.g., Oak Tree = 3×3 visual sprite, 1×1 trunk collider at base, 3×2 canopy overhang on Layer 5`).
4. **Unified Light Direction**:
   - Lock one global key-light direction across all assets (typically **top-down-left ~11 o'clock** or **top-center** for flip-safe symmetric props). Never mix top-left shaded rocks with bottom-right shaded trees.

---

## 3. Visual Affordance: Gameplay Props vs. Static Decor

Players must separate **interactables** from **background clutter** in under `150ms`:

| Prop Category | Visual Separation Technique | Example |
|---|---|---|
| **Breakable / Lootable** | Higher value contrast, subtle shine/rim outline, distinct color accent | Crack-lined pot with warm gold rim vs dull gray stone rubble |
| **Interactive Switch / Lever** | High-saturation accent color (cyan/amber rune), idle pulse/glow, clear floor conduit | Glowing rune pedestal wired to gate vs unlit decorative pillar |
| **Secret / Destructible Wall** | Subtle crack glyph + slight shadow shift + consistent motif | Cracked mortar pattern identical everywhere destructible walls appear |
| **Solid Hazard** | Warm danger hue (red/orange/magenta) + animated tell (bubbles, sparks, spikes) | Spikes with metallic glint & recessed holes vs harmless floor pebbles |

---

## 4. Asset Reuse Multipliers (5x Content From 1 Kit)

How small teams ship rich RPGs without 1,000 bespoke sprites:
- **9-Slice UI & Modular Rugs/Bridges**: Stretch cleanly without redrawing per room size.
- **Tint / Palette Swap Trims**: Author 1 clean stone ruin kit -> swap moss/ice/lava moss overlays + palette ramp to cover 3 dungeon wings.
- **Modular Building Facades**: Separate `Roof Cap` + `Wall Body` + `Door/Window` + `Signpost` so 4 wall types × 3 roofs × 4 signs generate 48 distinct town houses!
- **Destructible / State Variants**: Give interactive objects 2–3 clear states (`Idle -> Highlight/Primed -> Activated/Broken`) rather than invisible logic flips.

---

## 5. Cross-Pipeline Handoff Contract (Design -> Art -> Engine)

Before requesting art from `pixel-art-topdown-lessons` or wiring prefabs in `unity-2d-topdown-lessons`, emit an **Asset Spec Row** containing:
`Asset_ID | Bucket | Grid_Size (U) | Pixel_Size (px) | Layer (0–6) | Collider_Size | States | Biome_Reuse_Count`.
If a proposed asset has `Biome_Reuse_Count < 3` and isn't a Hero Landmark, cut or merge it!
