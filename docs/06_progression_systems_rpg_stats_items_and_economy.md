---
doc_id: progression-systems-rpg-stats-items-and-economy
title: Progression Systems, RPG Attributes, Loot Tables & Game Economy Design
topic: progression-and-economy
kind: design-guide
scope: RPG Progression, Stats, Gear & Economy
difficulty: beginner-to-advanced
tags: progression, xp-curve, attributes, dump-stat, gear, loot, economy, faucets, sinks, mudflation, josh-sawyer, tim-cain, gmtk
sources:
  - GDC — Josh Sawyer: Pillars of Eternity and Proper Attribute Tuning
  - Timothy Cain — Skill Design & Attribute Design in RPGs
  - Game Maker's Toolkit — How Video Game Economies Are Designed
  - Adam Millard — Leveling Up Progression Systems & Monster Hunter Progression
  - Extra Credits — Power Creep
---

# Progression Systems, RPG Attributes, Loot Tables & Game Economy Design

RPGs thrive on meaningful growth, yet careless progression creates **XP grinds, useless "dump" stats, inventory trash floods, and hyper-inflated economies ("mudflation")** where gold loses all value by mid-game. Veteran RPG designers anchor progression to **horizontal choice expansion**, **balanced attribute utility**, and **closed-loop resource sinks**.

---

## 1. Vertical vs. Horizontal Progression

| Dimension | Vertical Progression (`+ATK`, `+HP`, `+10% Damage`) | Horizontal Progression (New Verbs, Passives, Synergies) |
|---|---|---|
| **Player Feel** | Tangibly stronger; old zones feel conquerable; numbers climb | Playstyle expands; new tactical solutions unlock; choices multiply |
| **Risk If Overused** | Enemy HP inflates to match -> **Treadmill Illusion** (fighting the same goblin for 4 hits at Level 1 and Level 50) | Complexity overload if 30 active buttons are dumped on the player without slot limits |
| **2D Top-Down Best Practice** | Use **modest vertical steps** (`+10–15%` per tier) so earlier enemies visibly drop faster | Pair every major dungeon/chapter with **1 new verb, weapon archetype, or passive relic slot** |

### The "Milestone Unlock" Rule
Players remember **what changed how they play** (e.g., *Dash now leaves a fire trail*, *Charged slash shoots a shockwave*, *Boomerang pulls distant loot*), not *"+3.5% crit chance"*. Reserve small flat stats for cheap town upgrades; tie exploration/boss rewards to transformative horizontal perks.

---

## 2. XP Curves & Level-Up Pacing

Do not copy a random polynomial (`level^3 * 100`) without checking **Battles-To-Level (`BTL`)**.

1. **Anchor Battles-To-Level (`BTL`) First**:
   - Levels `1 -> 3` (onboarding): **`3 – 5` fights** (`~2–4` minutes per level) so players immediately experience leveling feedback.
   - Levels `4 -> 12` (core mid-game): **`8 – 15` fights** (`~10–18` minutes per level).
   - Endgame (`13+`): **`15 – 25` fights** or milestone-capped per chapter to prevent over-leveling trivializing bosses.
2. **Smooth Formula Pattern**:
   $$\text{XP}_{\text{next}}(L) = \text{Base} \times L^p + \text{Offset}$$
   With $p \in [1.5, 2.1]$ (e.g., `100 * L^1.7`), XP requirements rise steadily without creating a sudden Level-10 brick wall.
3. **Anti-Grind Safeguards**:
   - Scale XP earned from trivial under-leveled enemies down (`-50%` when `+4` levels above target) so grinding slimes for 2 hours is discouraged naturally.
   - Grant **Quest / Exploration / Boss Completion XP** (`40–60%` of level budget) so explorers and quest-solvers stay on curve without repetitive mob farming.

---

## 3. Attribute System Design (Josh Sawyer & Tim Cain Rules)

In GDC's *Proper Attribute Tuning* (*Pillars of Eternity*) and Tim Cain's *Attribute Design* lectures, the cardinal sin of RPG stats is the **God Stat vs. Dump Stat trap** (e.g., Warriors always max `STR` and dump `INT` to `1` because `INT` gives zero value to a Warrior).

### Rules for Every Core Attribute
1. **3 to 5 Attributes Maximum for Indie Top-Down RPGs**: e.g., **Might** (weapon/skill power + stagger), **Agility** (attack/cast cadence + dodge cooldown/crit), **Vitality** (Max HP + healing potency), **Focus/Arcana** (mana/energy pool + status/elemental potency).
2. **Every Stat Helps Every Build**:
   - If *Might* boosts **all** damage (physical *and* spell power), mages don't dump Might.
   - If *Focus* increases **skill cooldown speed / resource gain on hit** *and* elemental buildup, melee builds still want Focus.
3. **Linear / Diminishing Returns Over Exponential Scaling**: Avoid crit chance or cooldown reduction scaling linearly to `100%` (infinite stunlock/invulnerability); cap or use hyperbolic diminishing returns (`CDR = Stat / (Stat + K)`).
4. **Visible Derived Previews**: On the level-up screen, show **exact resulting changes** (`HP: 120 -> 135`, `Sword Dmg: 18 -> 21`), never opaque numbers alone.

---

## 4. Gear, Loot Tables & Rarity Budgets

- **Zero Inventory Trash Flood**: Dropping 25 worthless gray daggers every dungeon turns gameplay into a tedious sell-all chore. Drop **fewer, curated items**, crafting materials, or auto-salvage/auto-pickup gold shards.
- **Sidegrades Over Pure Upgrades**: Every rare weapon or charm should alter a dynamic (*"Heavy Hammer: high stagger + slower recovery"* vs *"Twin Blades: fast multi-hit + low poise damage"*).
- **Guaranteed Milestone Rewards**: Never lock key progression gear or build-defining items behind `1%` pure RNG boss drops. Put unique items in **hand-placed chests, quest rewards, or boss token vendors**; reserve RNG for bonus consumables/materials/affix rolls.

---

## 5. Closed-Loop Game Economy (Faucets, Sinks & Anti-Mudflation)

Using GMTK & Machinations resource-flow modeling:

```text
[FAUCETS (Money/Materials Enter)]
  Enemy Drops + Chests + Quest Rewards + Selling Spare Gear
         |
         v
[PLAYER WALLET]  <-- Danger: If Faucets >> Sinks, money becomes worthless ("Mudflation")
         |
         v
[SINKS (Money Permanently Leaves)]
  1. Consumable Restock (Potions, Bombs, Buff Food)
  2. Gear Upgrade Tiers (Quadratic material + gold cost)
  3. Respec / Enchant / Shrine Blessings / Fast-Travel Unlock
  4. Town / Base Upgrades (Visual & mechanical permanence)
```

### Mandatory Economy Invariants
1. **Buy/Sell Spread (`>= 3:1` or `4:1`)**: Sell price must always be strictly lower than buy price (`20%–35%` of buy value), and crafting output sell price must **never exceed input ingredient buy cost** (prevents infinite-gold crafting loops).
2. **Proportional Sinks Across Every Chapter**: If Chapter 3 enemies drop `4x` more gold than Chapter 1, Chapter 3 upgrades, charms, and top-tier potions must scale proportionally—or keep gold bounded (`10–500g` total economy) across the whole game!
3. **Never Starve Basic Consumables**: Keep basic healing/survival accessible via renewable **in-combat refills** (like *Estus* flasks refilling at shrines or energy orbs on hit) so players don't hoard potions forever out of anxiety ("*Too Good To Use Syndrome*") or soft-lock broke before a boss.
