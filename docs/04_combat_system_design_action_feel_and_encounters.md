---
doc_id: combat-system-design-action-feel-and-encounters
title: Combat System Design, 60 FPS Frame Budgets, Game Feel & Encounter Architecture
topic: combat-system-design
kind: design-guide
scope: 2D Top-Down Action & Tactical RPG Combat
difficulty: beginner-to-advanced
tags: combat, game-feel, hitstop, screenshake, telegraphing, frames, i-frames, knockback, input-buffering, enemy-archetypes, boss-design
sources:
  - Jan Willem Nijman (Vlambeer) — The Art of Screenshake
  - Martin Jonasson & Petri Purho — Juice It or Lose It
  - Masahiro Sakurai — Eight Hit Stop Techniques, Risk & Reward, Stop for Big Moments
  - Game Maker's Toolkit — What Makes a Good Combat System, Secrets of Game Feel, The 4 Ps of DOOM's Combat
  - Design Doc — Multiple Phase Boss Fights & RPG Battlefields
  - The Level Design Book — Combat, Enemy & Encounter Design
---

# Combat System Design, 60 FPS Frame Budgets, Game Feel & Encounter Architecture

Bad combat feels either **unresponsive and mushy** (zero feedback, unclear hitboxes) or **unfair and chaotic** (instant frame-1 enemy attacks, stunlocks, bullet spam). Great combat is a **readable conversation**: *Enemy Telegraphs -> Player Reads & Decides -> Player Executes -> Crisp Impact Feedback -> Clear Outcome*.

---

## 1. The 3-Phase Attack Frame Anatomy (60 FPS Reference)

Every attack—player or enemy—must follow a deterministic **Wind-Up -> Active -> Recovery** state machine. Never spawn an enemy hitbox on frame 1!

| Phase | Player Light Attack | Player Heavy Attack | Enemy Standard Attack | Enemy Heavy / Boss Slam |
|---|---|---|---|---|
| **Wind-Up (Telegraph)** | `50–85ms` (`3–5f`) snappy startup | `250–450ms` (`15–27f`) charge/pullback | **`350–550ms` (`21–33f`)** visible pose + flash/SFX | **`650–1000ms` (`39–60f`)** ground indicator + audio |
| **Active (Hitbox Live)** | `65–100ms` (`4–6f`) | `100–150ms` (`6–9f`) | `85–135ms` (`5–8f`) | `120–200ms` (`7–12f`) |
| **Recovery (Punish Window)** | `120–180ms` (`7–11f`, cancelable into dash/combo) | `300–450ms` (`18–27f`) commitment | **`450–700ms` (`27–42f`)** clear opening | **`700–1200ms` (`42–72f`)** vulnerable window |

### Critical Fairness Rules
- **Human Reaction Baseline**: Human visual reaction + motor response takes `~200–270ms`. Any enemy strike faster than `300ms` from first visual/audio cue feels impossible to dodge on reaction!
- **Cancel Rules**: Let players cancel late attack recovery into a **Dodge/Dash** (or buffer the next action), while locking **Active** frames so attacks carry real commitment.

---

## 2. Game Feel Engineering (Sakurai & Vlambeer Techniques)

Game feel is **communicating physics and intent**, not random visual noise:

1. **Input Buffering (`100–150ms`)**: If the player presses `Attack` or `Dash` `6–9` frames before their current recovery ends, store the intent and execute immediately on frame 0 of availability. Eliminates "dropped input" frustration.
2. **Sakurai's Hitstop (Freeze Frames)**: Briefly pause the attacker/victim animation (while keeping screen shake/particles alive) at the exact frame of contact:
   - Light hit: **`30–45ms`** (`2–3f`)
   - Heavy crit / finisher: **`65–100ms`** (`4–6f`)
   - Killing blow / parry: **`90–140ms`** (`5–8f`)
   - **Rule**: Never freeze the entire game world in multiplayer or multi-enemy bullet situations if it desyncs projectile timing—prefer per-actor hitstop + subtle camera punch.
3. **Asymmetric Forgiveness (Hitbox vs. Hurtbox)**:
   - Make **player attack hitboxes slightly generous** (`+15–25%` arc/reach vs. visual blade).
   - Make **player hurtboxes slightly smaller** (`~70–80%` of visual sprite) and **enemy projectile hurtboxes slightly smaller** than their glowing core. Near-misses feel heroic; clipped pixels feel rigged.
4. **Trauma-Based Micro-Screenshake (Vlambeer)**: Decay trauma quadratically (`shake = trauma^2`), limit duration to `80–180ms`, use directional kick along attack vector (`2–5px` light, `6–10px` heavy), and provide a **Screen Shake Slider (`0%–100%`)** in Settings.
5. **Visual + Audio Hit Confirmation**: Pair hitstop with a `2–3f` solid white/amber hit-flash shader, directional blood/spark particles (away from hit vector), knockback impulse (`dampened over 120ms`), and pitch-varied impact SFX (`0.92–1.08` pitch jitter).
6. **Dodge I-Frames**: Grant `150–250ms` (`9–15f`) of invulnerability during a `300–400ms` dash, with a clear ghost/silhouette color shift so players immediately see when i-frames start and end.

---

## 3. The Enemy Archetype "Chess Set"

Don't design 15 nearly identical melee enemies with different HP numbers. Build a **6-archetype chess set** where every enemy forces a distinct movement response:

| Archetype | Role in Encounter | Player Response Required | Example 2D Top-Down Enemy |
|---|---|---|---|
| **Fodder / Swarmer** | Momentum, ammo/mana fuel, crowd pressure | Sweep AoE, cleave positioning | Slime, goblin scout (`1–2` hits to kill) |
| **Rusher / Flanker** | Punishes passive backpedaling & sniping | Side-step dodge, parry, stun interrupt | Charging boar, leaping assassin |
| **Ranged / Zoner** | Denies standing still; forces cover use | Weave through lanes, close gap quickly | Skeleton archer, cultist orb-caster |
| **Shield / Heavy** | Disrupts mindless button-mashing | Flank behind, heavy guard-break, bait slam | Shield knight, armored golem |
| **Area Denial / Hazard** | Reshapes arena geometry mid-fight | Reposition, herd enemies into hazards | Bomb beetle, poison puddle caster |
| **Support / Buffer** | Creates target-priority tension | Dive past frontline to snipe priority target | Necromancer summoner, healer priest |

### Encounter Composition Rules (*The Level Design Book* & *DOOM* 4 Ps)
- **Push-Forward Synergy**: Pair **1 Heavy/Anchor + 1–2 Zoners + 2–3 Fodders** so players must stay mobile rather than corner-camping.
- **No Unbounded Stunlocks**: Give the player `0.5–0.8s` post-hit invulnerability (`mercy i-frames`) after taking damage so two overlapping enemies cannot insta-kill from 100% HP in 2 frames.
- **Anti-Cluster Spacing**: Give melee AI a **token/slot ring** (`max 2–3 simultaneous attackers`; others strafe/circle outside melee range) so 6 enemies don't merge into one unreadable overlapping blob.

---

## 4. Multi-Phase Boss Fight Architecture

A great RPG boss tests mastery of the game's core verbs across escalating phases:

1. **Phase 1 — Teach the Vocabulary (`100% -> 65% HP`)**: Introduce 3–4 clean, distinct telegraphed moves individually. Let players learn spacing and punish windows.
2. **Phase 2 — Combine & Accelerate (`65% -> 25% HP`)**: Transition clearly (invulnerable roar/arena shift `1.5s`, zero cheap transition hits). Chain moves into combos, add arena hazards, or summon adds that drop healing orbs.
3. **Phase 3 — Climax / Desperation (`25% -> 0% HP`)**: Faster cadence or signature spectacle attack with longer post-combo exhaustion so the player earns a dramatic finish.
4. **Boss Fairness Contracts**:
   - **Never read inputs unfairly** (no frame-1 counter-dash triggered purely by button press).
   - **No off-screen leaps/lasers** without an on-screen target reticle/line first.
   - **Consistent Stagger / Poise**: Let players see progress toward staggers, or keep boss recovery windows predictable after heavy moves.
   - **Respect Time on Retry**: Place respawn/checkpoint outside the boss door; auto-skip long intro cutscenes after attempt 1.
