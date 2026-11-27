---
doc_id: ai-agent-game-design-templates-and-blueprints
title: AI Agent Ready-To-Use Game Design Blueprints, Manifests & Schemas
topic: templates-and-blueprints
kind: template-pack
scope: 2D Top-Down RPG Design Deliverables
difficulty: all
tags: templates, blueprint, gdd, asset-manifest, spatial-metrics, dungeon-graph, balance-sheet, quest-schema, json
sources:
  - Synthesized across curated guides 00-17
---

# AI Agent Ready-To-Use Game Design Blueprints, Manifests & Schemas

When asked to design a game, biome, dungeon, combat encounter, balance spreadsheet, or quest for a **2D Top-Down RPG**, fill out the exact structured templates below rather than inventing inconsistent ad-hoc formats.

---

## 1. One-Page Game Design Blueprint

```markdown
# Game Title: <Name>
- **Genre & Camera**: 2D Top-Down <Action / Turn-Based> RPG (`3/4 oblique`, `1U = 16px/32px`)
- **Target Aesthetics (MDA)**: 1. <e.g., Discovery>  2. <e.g., Challenge>  3. <e.g., Sensation>
- **Design Pillars (3–4 Falsifiable Rules)**:
  1. <Pillar 1 + what we explicitly cut to protect it>
  2. <Pillar 2>
  3. <Pillar 3>
- **Core Verbs (4–6)**: Move | Dash/Dodge | Primary Strike | Heavy/Guard-Break | Ranged/Tool | Interact
- **Nested Loops**:
  - **Micro (10–30s)**: <Threat -> Telegraph -> Dodge/Counter -> Hitstop/Loot>
  - **Meso (5–15m)**: <Explore wing -> Solve lock/puzzle -> Clear encounter -> Unlock shortcut>
  - **Macro (1–5h)**: <Town upgrade -> Biome/Dungeon -> Boss verb unlock -> World shift>
- **Vertical Slice Scope**: 1 Town Hub (3 services) + 1 Transition Road + 1 8-Room Dungeon + 3 Enemies + 1 Boss
```

---

## 2. Biome & Modular Asset Kit Manifest

```markdown
# Biome: <Biome Name>
- **Palette & Figure-Ground**: Floor `<muted hex/value 25-45%>` | Walls `<dark contrast>` | Hazards/Telegraphs `<emissive 90%+>`
- **Signature Gameplay Rule**: <e.g., Deep mud slows -35% unless dashing / Periodic floor steam vents>
- **Lighting Mood**: Ambient `<hex + %>` | Wayfinding Lights `<torch/crystal pools at exits>`
- **Audio Layer**: Ambient `<loop>` | Combat Stem `<vertical percussion layer>`

## Asset Spec Table
| Asset_ID | Bucket | Grid (U) | Pixel (px) | Layer (0-6) | Collider | States | Reuse Count |
|---|---|---|---|---|---|---|---|
| `tile_<biome>_ground` | Structural | `1x1` | `16x16` | `0` | None | `3` weighted (`70/20/10`) | All rooms |
| `tile_<biome>_dualgrid` | Structural | `1x1` | `16x16` | `1` | None | `15` Dual-Grid | All transitions |
| `tile_<biome>_cliff` | Structural | `1x2` | `16x32` | `3` | Solid | Top+Front+Sides+Stairs | All elevation |
| `prop_<landmark>` | Hero Landmark | `3x3` | `48x48` | `4`+`5` | `2x1` base | `1` | `1-2` junctions |
| `prop_<interactable>` | Affordance | `1x1` | `16x16` | `4` | Solid/Trigger | `Idle/Active` | `>= 5` |
| `prop_<clutter>` | Clutter | `1x1` | `16x16` | `2`/`4` | Optional | `2-3` variants | `>= 10` |
```

---

## 3. Spatial Metrics & Lock-Key Dungeon Graph Template

```markdown
# Dungeon: <Name> (Target Time: 10–15 min)
- **Locked Metrics**: `1U = 1 tile` | Narrow Passage `>= 2U` | Combat Corridor `>= 3U` | Arena `13x9U–19x13U` | Door Safe Buffer `>= 3U` | Dash `3.5U` | Aggro `6U`

## Lock-Key Flow Graph (Verify Zero Soft-Locks!)
[R01: Entrance Hub (Safe)]
  |-- (Open) --> [R02: Teach Mechanic (Ki)] --> [R03: Combat + Chest (Key_A)]
  |-- (Lock: Key_A) --> [R04: Escalate (Sho)] --> [R05: Mini-Boss / Tool Chest (Dash_Boots)]
  |-- (Tool Gate: 2U Chasm) --> [R06: Twist Loop (Ten)]
  |                                 |-- (One-Way Gate) --> Shortcut back to [R01]
  |                                 |-- (Puzzle) --> [Chest: Boss_Key]
  |-- (Lock: Boss_Key) --> [R07: Antechamber (Save + Heal)] --> [R08: Boss Room (Ketsu)]

- **Soft-Lock Audit**:
  - [ ] `Count(Key_A) >= Count(Lock_Key_A)` on all reachable subgraphs?
  - [ ] Every wing has a return shortcut or state shift (no long empty backtrack)?
  - [ ] Antechamber save/heal sits directly outside Boss Room?
```

---

## 4. Combat Frame Budget & Enemy Archetype Table (60 FPS)

| Entity / Move | Archetype | Wind-Up (ms / f) | Active (ms / f) | Recovery (ms / f) | Hitstop (ms) | Telegraph Cue | AI Token Cost |
|---|---|---|---|---|---|---|---|
| `Player_Light` | Player | `67ms (4f)` | `83ms (5f)` | `133ms (8f, dash-cancel)` | `35ms` | Blade arc + swoosh | — |
| `Player_Heavy` | Player | `300ms (18f)` | `117ms (7f)` | `333ms (20f)` | `80ms` | Flash + charge hum | — |
| `Goblin_Slash` | Rusher | `400ms (24f)` | `100ms (6f)` | `500ms (30f)` | `45ms` | Red eye glint + crouch | `1` token |
| `Cultist_Bolt` | Zoner | `500ms (30f)` | Projectile `9U/s` | `600ms (36f)` | `30ms` | Rising rune chime + line | `1` token |
| `Golem_Slam` | Heavy | `800ms (48f)` | `150ms (9f)` | `950ms (57f)` | `90ms` | Ground AoE ring fill | `2` tokens |

---

## 5. Level 1–Max Balance & Economy Spreadsheet Schema

```csv
level,xp_to_next,btl_target,player_hp,player_atk,player_def,armor_k,grunt_hp,grunt_atk,grunt_def,player_htk_grunt,enemy_hits_to_kill_player,gold_drop_avg,upgrade_cost_gold,potion_cost_gold
1,100,4,100,20,10,100,66,22,10,4,5,12,60,15
3,280,6,140,28,20,100,105,30,18,4,5,20,150,25
5,600,10,190,38,32,100,155,40,28,5,5,34,350,40
10,1800,15,320,65,60,100,290,65,55,5,5,65,900,75
```
*Formulas*: `Damage = ATK * (K / (K + DEF))` | `EHP = HP * (1 + DEF / K)` | `HTK = ceil(Target_EHP / Attacker_ATK)` | `Sell_Price = floor(0.30 * Buy_Price)`

---

## 6. Soft-Lock-Free Quest State Machine JSON Schema

```json
{
  "quest_id": "q_mill_bandits",
  "title": "Smoke Over Old Mill",
  "states": {
    "UNSTARTED": {
      "transitions": [
        { "on": "talk_miller", "to": "INVESTIGATE" },
        { "on": "pickup_bandit_ledger", "to": "READY_TURNIN", "note": "Out-of-order discovery safe" }
      ]
    },
    "INVESTIGATE": {
      "objective": "Search Old Mill east of town and recover the Miller's ledger.",
      "transitions": [
        { "on": "pickup_bandit_ledger", "to": "READY_TURNIN" }
      ]
    },
    "READY_TURNIN": {
      "objective": "Return the ledger to Miller (or Town Guard Captain if Miller fell).",
      "fallback_npc": "npc_guard_captain",
      "transitions": [
        { "on": "deliver_ledger_burn", "to": "COMPLETED_SPARED", "world_delta": { "mill_open": true, "bandit_truce": true } },
        { "on": "deliver_ledger_expose", "to": "COMPLETED_ARRESTED", "world_delta": { "mill_open": true, "shop_discount": 0.1 } }
      ]
    }
  }
}
```
