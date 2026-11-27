---
doc_id: enemy-ai-behavior-choreography-and-companions
title: Enemy AI Behavior, Attack Token Choreography, Readability & Companion Design
topic: puzzle-and-ai-design
kind: design-guide
scope: 2D Top-Down RPG Enemy & Companion AI
difficulty: intermediate-to-advanced
tags: enemy-ai, attack-tokens, context-steering, readability, behavior-trees, fsm, tether, leash, companion-ai, halo-ai, gmtk
sources:
  - Game Maker's Toolkit — What Makes Good AI?
  - AI and Games — Behaviour Trees: The Cornerstone of Modern Game AI
  - Halo Combat Evolved AI Design & Implementation (Attack Loops & Barks)
  - The Level Design Book — Enemy Design & Encounters
---

# Enemy AI Behavior, Attack Token Choreography, Readability & Companion Design

Naive RPG enemy AI simply computes `move_toward(player)` and swings whenever `dist < range`. The instant you spawn 5 enemies, they fuse into one overlapping sprite blob, stunlock the player, snag on table corners, or chase players halfway across the overworld. Veteran designers build AI for **readability, spatial choreography, and fair combat pacing**.

---

## 1. AI Readability Over "Optimal Intelligence" (GMTK)

Players cannot appreciate clever AI decisions happening silently inside code—they just think the enemy glitched or cheated. Every AI state change must be **externalized**:
- **Alertness Barks**: `Idle/Patrol` -> `?` curious icon (`0.6s` pause to investigate noise) -> `!` alert icon + audio sting (`0.4s` before charging).
- **Clear Intent Signaling**: When a ranged archer retreats, show a backstep hop; when a support mage buffs allies, draw a glowing tether line to the buffed target so players know *who* to snipe first.
- **Vulnerable / Recovery States**: Let stunned or overheated enemies visibly slump, flash, or vent steam so players recognize their punish opening instantly.

---

## 2. Solving Top-Down Melee Clumping: Attack Tokens & Separation

Never allow 6 melee enemies to stack onto `(player.x, player.y)` simultaneously!

### Pattern A: Combat Attack Token Ring (*Halo* / *Batman Arkham* / *CrossCode*)
1. Maintain a per-encounter **Token Pool** (`max_tokens = 2` on Normal, `3` on Hard).
2. Only enemies holding an active **Attack Token** may enter the inner melee ring (`1.2–1.8U`) and wind up a strike.
3. Enemies **without** a token orbit/strafe cleanly in an **outer staging ring (`3.2–4.5U`)**, taunting or repositioning around flanks until a token frees up.
4. Result: Encounters against 6 foes feel tense, cinematic, and readable instead of a chaotic single-pixel pileup.

### Pattern B: Context Steering + Soft Separation
- Combine **Target Seek** (toward ideal attack slot, not player center) with **Wall/Hazard Avoidance** and **Ally Separation** (`repel within 1.2U` of other enemies).
- Prevents enemies from walking blindly into fire pits or overlapping identically on the Y-sort stack.

---

## 3. Choosing the Right AI Architecture

| Architecture | Best Enemy Tier | Why |
|---|---|---|
| **Simple FSM** (`Patrol -> Alert -> Chase -> Windup -> Attack -> Recover`) | Fodder, slimes, stationary turrets | Zero overhead, crystal-clear debugging, deterministic telegraphs |
| **Behavior Tree (BT)** | Elites, multi-attack knights, multi-phase bosses | Modular reusable subtrees (`CheckLineOfSight -> PickBestRangeSkill -> CooldownGuard`) |
| **Utility Scoring** | Tactical healers, summoners, smart squad leaders | Smoothly weighs *"heal wounded ally at 20% HP"* vs *"flee flanking player"* without brittle `if/else` trees |

---

## 4. Tether, Leash & Anti-Cheese Contracts

1. **Aggro vs. Leash Distances**:
   - `Aggro Radius`: **`5–7U`** (strictly inside visible viewport).
   - `Leash Radius`: **`12–16U`** from spawn anchor (or room boundary).
2. **Fair Leash Reset**: When an enemy exceeds its leash, walk/sprint back smoothly while showing a calm "disengage" icon—**do not snap to 100% HP mid-combat just because the player stepped 1 tile past an invisible line** (give a `3s` grace delay before gradual out-of-combat regen).
3. **Doorway Kiting Guard**: If a ranged player pokes from a doorway, give enemies either a ranged lob/gap-closer or retreat behind cover inside the room so players can't trivially cheese every room through `1` pixel of a doorframe.

---

## 5. Companion & Escort AI Rules

Bad companion AI ruins RPGs by blocking doorways, ruining stealth, or dying off-screen:
- **Zero Body-Block**: Disable solid player-vs-companion collision (or let the player push smoothly through companions) so companions **never** trap you in a 2U hallway.
- **Formation Offset**: Position followers `1.8–2.5U` behind/beside the player's movement vector, rubberbanding cleanly with a teleport/dash if `> 10U` away or stuck for `> 1.5s`.
- **Stealth Respect**: Companions must remain invisible to enemy detection triggers until the **player** initiates combat or gets spotted.
- **Clear Player Command**: Offer a simple 1-button stance toggle (`Aggressive / Stay Back / Focus Target`) so companions feel helpful rather than chaotic.
