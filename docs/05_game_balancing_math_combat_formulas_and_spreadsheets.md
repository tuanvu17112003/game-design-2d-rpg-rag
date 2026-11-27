---
doc_id: game-balancing-math-combat-formulas-and-spreadsheets
title: Game Balancing Math, Combat Formulas, Cost Curves & Spreadsheets
topic: game-balancing
kind: design-guide
scope: RPG Combat Math & Systems Balancing
difficulty: beginner-to-advanced
tags: game-balance, htk, ttk, ehp, armor-formula, cost-curves, intransitive, probability, prd, crit, spreadsheet, ian-schreiber, josh-sawyer, sirlin
sources:
  - Ian Schreiber — Game Balance Concepts (Levels 1–10: Numeric, Cost Curves, Probability, Intransitive, Metrics)
  - GDC — Josh Sawyer: Pillars of Eternity and Proper Attribute Tuning
  - David Sirlin — Balancing Multiplayer Games (Parts 1–4)
  - Red Blob Games — Probability & Damage Rolls
  - Game Maker's Toolkit — How Games Get Balanced
---

# Game Balancing Math, Combat Formulas, Cost Curves & Spreadsheets

Guessing RPG numbers (`"let's give the player 100 HP, sword 15 ATK, slime 40 HP, knight 12 DEF"`) creates broken difficulty spikes, `0`-damage armor walls, and dead skills. Veteran balance engineers work **backward from desired player experience** using **Hits-To-Kill (`HTK`)**, **Effective HP (`EHP`)**, and **Spreadsheets**.

---

## 1. Experience-First Balancing (Anchor HTK & TTK First)

Never invent raw `HP`, `ATK`, and `DEF` first. Start with **combat pacing targets** at each stage of the game:

| Enemy Tier | Target `HTK` (Player Hits to Kill) | Target `TTK` (Seconds) | Player Survival (`Hits to Die`) |
|---|---|---|---|
| **Fodder / Swarmer** | `1 – 2` hits | `0.5 – 1.5s` | `6 – 8` hits |
| **Standard Grunt** | `3 – 5` hits | `2.5 – 5.0s` | `4 – 5` hits |
| **Elite / Mini-Boss** | `10 – 16` hits | `12 – 25s` | `3 – 4` hits |
| **Chapter Boss** | `35 – 60` hits (across phases) | `60 – 120s` | `3 – 5` hits (with heals extending to `8–12`) |

### Derivation Example (Level 1 Baseline)
Suppose a player swings `2` times/sec dealing `10` base damage (`20 DPS`), and you want a Standard Grunt to die in `4` hits:
- Set Grunt `EHP = 4 * 10 = 40`.
- If the Grunt attacks every `1.5s` and should kill an unhealed player in `4` hits, and Player has `100 HP`, set Grunt `Damage = 100 / 4 = 25`.

---

## 2. Damage & Armor Mitigation Formulas Compared

Choosing the wrong mitigation formula is the #1 RPG math bug:

| Formula | Equation | Behavior & EHP Scaling | Verdict |
|---|---|---|---|
| **Naive Subtractive** | $\text{Dmg} = \max(1,\; \text{ATK} - \text{DEF})$ | **Cliff / Phase Transition**: If `ATK` grows from `10` to `20` against `DEF=10`, damage jumps from `1` to `10` (**10x DPS spike!**). Multi-hit fast weapons deal `1` dmg while slow hammers crush. | **AVOID** for general scaling (only usable in tiny bounded integer tactical games like *Paper Mario* with `DEF 0–3`). |
| **Hyperbolic / Multiplicative (Recommended)** | $\text{Dmg} = \text{ATK} \times \frac{K}{K + \text{DEF}}$ | **Smooth Linear EHP**: Every `+K` armor adds exactly `+100%` of base HP to Effective HP (`EHP = HP * (1 + DEF / K)`). Zero cliff, never hits `0`, no diminishing survival value! | **GOLD STANDARD** for Action & Classic RPGs (e.g., `K = 100`: `100 DEF` = `50%` reduction = `2x EHP`; `200 DEF` = `66.7%` = `3x EHP`). |
| **Linear % Reduction** | $\text{Dmg} = \text{ATK} \times (1 - \min(0.75, \text{DEF}\%))$ | **Exponential EHP Explosion**: Going from `80%` to `90%` doubles survivability; going from `90%` to `95%` doubles it again! | **DANGEROUS** unless hard-capped low (e.g., `<= 60%`) or displayed transparently as capped resist. |
| **Ratio / Polynomial (Josh Sawyer / Grazing)** | $\text{Dmg} = \text{ATK} \times \frac{\text{ATK}}{\text{ATK} + \text{DEF}}$ | Scales purely by `ATK/DEF` ratio; fast vs slow weapons treat armor fairly without flat subtraction penalty. | Great when attack speed varies wildly across daggers and greatswords. |

---

## 3. Transitive Cost Curves & Intransitive Mechanics (Ian Schreiber)

### Transitive Cost Curves (How Much Should Upgrades Cost?)
When Option B is strictly better than Option A (`+1`, `+2`, `+3` tiers), **Linear power MUST NOT have Linear cost** if income scales exponentially, and **Linear cost with Exponential power** breaks late game:

- **Ian Schreiber's Rule**: Match cost growth steeper than power growth (e.g., if DPS grows linearly `+15%` per tier, cost grows quadratically or exponentially `100, 250, 500, 900, 1500` so players experience meaningful upgrade decisions instead of instantly maxing everything).
- **Point-Buy / Power Budget Formula**: Assign an explicit **Cost Function** to stats in your balance sheet (`1 HP = 0.2 pts`, `1 ATK = 2.0 pts`, `1% Crit = 1.5 pts`, `1 MoveSpeed = 5.0 pts`). Every weapon or charm at Tier `T` shares the same point budget (`e.g., 50 pts`), forcing **sidegrade trade-offs** instead of strict dominance.

### Intransitive Mechanics (Rock-Paper-Scissors & Viable Options)
David Sirlin & Ian Schreiber warn against single "best" builds:
- Create **triangular counters**: e.g., *Heavy Shields* counter *Fast Projectiles*, *Piercing/Magic* counters *Heavy Shields*, *Fast Rush/Interrupt* counters *Slow Casters*.
- **Sirlin's Viable Options Rule**: Two builds are balanced not when they have identical numbers, but when a skilled player has a genuine reason to pick either across real encounters. If Option A beats Option B in 95% of rooms, Option B is dead content.

---

## 4. Probability, Variance & Critical Hits (Red Blob Games + Schreiber)

1. **Expected Value (`EV`) Always First**:
   $$\text{EV}_{\text{hit}} = \text{Base} \times \bigl((1 - p_{\text{crit}}) + p_{\text{crit}} \times M_{\text{crit}}\bigr)$$
   Example: `20%` crit at `2.0x` multiplier = `(0.8 * 1) + (0.2 * 2) = 1.20x` average DPS (`+20%`).
2. **Variance & Bell Curves vs Flat Uniform RNG**:
   - `1d100` (`1–100`) feels wildly chaotic; `3d6` or `Base * rand(0.90, 1.10)` clusters tightly around the average while keeping hits feeling organic.
   - **Never allow random damage variance to turn a deterministic `2`-hit kill into a random `3`-hit coin flip** on standard fodder unless variance is part of the core fantasy.
3. **Pseudo-Random Distribution (PRD / Bad Luck Protection)**:
   True `20%` drop or crit chance has a `10.7%` chance of failing `10` times in a row—players perceive true RNG as "bugged". Use **PRD / Pity Counters**: start slightly lower (`C = 0.055`) and increment `+C` on every non-proc until it hits, resetting on proc, while preserving the exact `20%` long-run mean.
4. **Never Let Player Accuracy Drop Below Fun Thresholds**: Misses on `95%` shots feel atrocious (*XCOM* problem). Prefer **Graze / Glance (`50%` damage)** over total `0`-damage whiffs, or use manual aim/positioning in Action RPGs.

---

## 5. Mandatory Spreadsheet & Simulation Verification

Before shipping combat numbers, verify these 5 columns in a spreadsheet (`Level 1` to `Max Level`):
1. `Player_DPS`, `Player_EHP`, `Player_HTK_vs_Grunt`, `Player_HTK_vs_Boss`
2. `Enemy_DPS`, `Enemy_Hits_To_Kill_Player`
3. Check that **HTK stays within target band** across ALL levels (no sudden 1-shot late game or 30-hit sponge mid-game!).
4. Check **Damage-over-Time (`DoT`) & Multi-Hit Skills** against mitigation so neither ignores armor completely nor gets reduced to `1`.
5. Run a quick **1,000-fight Monte Carlo script** for RNG skills/drops to confirm worst-case 1st-percentile and 99th-percentile streaks stay fair.
