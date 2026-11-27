---
doc_id: ai-agent-game-design-pitfalls-and-qa-checklist
title: AI Agent Game Design Anti-Patterns, 55-Bug Matrix & Pre-Release QA Gate
topic: troubleshooting-qa
kind: pitfall-catalog
scope: Game Design & 2D Top-Down RPG
difficulty: all
tags: pitfalls, anti-patterns, qa, checklist, level-design, combat, balancing, progression, economy, quests, ui-ux, top-down-rpg
sources:
  - Synthesized across curated guides 00-09
  - The Level Design Book, Ian Schreiber (Game Balance Concepts), David Sirlin, GMTK Boss Keys, Masahiro Sakurai, Vlambeer, Josh Sawyer, Timothy Cain, Robert Nystrom
---

# AI Agent Game Design Anti-Patterns, 55-Bug Matrix & Pre-Release QA Gate

AI agents designing games randomly without veteran frameworks repeatedly make the same structural, mathematical, spatial, and UX mistakes. Every numbered row below maps an observable game-design failure directly to its root cause and proven fix.

---

## 1. Core Loop, Scope & Mechanics Pitfalls

| # | Bug / Symptom | Root Cause | Exact Veteran Fix |
|---|---|---|---|
| 1 | Game feels like an unfocused pile of disconnected systems (crafting, fishing, stamina, 10 stats) | Added features from wishlists without falsifiable Design Pillars or Razor Test | Define 3–4 Design Pillars first and cut or merge any mechanic that does not actively serve a pillar |
| 2 | Core combat or movement is boring until Level 15 when skills unlock | Relied on Macro progression to compensate for a weak Micro loop | Validate the 30-second Micro loop inside an empty graybox room with 1 enemy and 0 upgrades before adding progression |
| 3 | Players optimize the fun out of the game (e.g., waiting 60s between rooms for passive HP regen) | Optimal survival strategy is tedious passive waiting ("fighting human nature") | Refill healing/energy through active play (combat hits, room clears, or limited shrines) instead of slow passive timers |
| 4 | Diagonal movement in 2D top-down is ~41% faster than horizontal/vertical movement | Multiplied unnormalized `(inputX, inputY)` directly by move speed | Normalize or clamp input vector length (`ClampMagnitude(v, 1.0)`) while preserving analog stick partial tilt |
| 5 | Character constantly snags on 2-tile doorways and wall corners | Used full-body rectangle collider with zero corner forgiveness | Shrink ground collider to feet (`~65-75%` tile width) and add `4-6px` corner-nudging raycasts around doorway edges |
| 6 | Opening 15 minutes forces players through 8 modal tutorial text popups | Dumped instructions via text walls instead of level-embedded teaching | Apply 4-step Kishotenketsu (safe intro -> escalation -> twist -> mastery) with brief contextual key glyphs |
| 7 | Verbs feel redundant (5 weapons differing only by +3 ATK; a switch-key used once) | Scaled complexity without depth; single-purpose verbs | Keep 4–6 multi-purpose core verbs that solve combat, traversal, and puzzle challenges simultaneously |
| 8 | Project stalls at 15% with 10 half-built zones and no playable game | Built content breadth before proving a single end-to-end Vertical Slice | Build and playtest 1 complete 30-minute Vertical Slice (1 town, 1 overworld path, 1 dungeon, 1 boss) before scaling |

## 2. Level Design, Spatial Metrics & Dungeon Pitfalls

| # | Bug / Symptom | Root Cause | Exact Veteran Fix |
|---|---|---|---|
| 9 | Corridors feel cramped and player gets body-blocked by 1 enemy | Drew tilemaps without locking Spatial Metrics (`1U` player unit) | Enforce minimum `2.0U` narrow passages, `3-4U` standard combat corridors, and `13x9U+` combat arenas |
| 10 | Player takes unavoidable damage the instant they step through a room door | Placed traps, hazards, or enemy aggro triggers right at the doorway | Maintain a `>= 3.0U` safe entry buffer from every door trigger to the nearest enemy aggro or hazard |
| 11 | Ranged enemies shoot the player from off-screen with zero warning | Enemy aggro/attack range exceeded visible top-down camera viewport | Keep aggro radius (`5-7U`) inside visible screen bounds, add camera look-ahead, and display edge warning arrows |
| 12 | Player gets permanently soft-locked inside a dungeon with 0 small keys left | Two locked doors shared one consumable key type where Door B trapped Key 2 | Validate lock-key flow graphs so consumable keys only unlock same-branch doors, or include spare/non-consumable switches |
| 13 | Players waste minutes walking back through empty cleared dungeon wings | Built pure dead-end tree branches with zero return shortcuts | Connect wing endings back to the hub via one-way gates, drop ledges, or warp pads ("loop-back circulation") |
| 14 | Players repeatedly get lost in symmetrical 4-way rooms | Reused identical room shapes/tiles with no directional landmarks | Add unique landmarks ("weenies") at every junction, vary room silhouettes, and frame exits with strong contrast |
| 15 | Secrets feel like unfair random wall-humping | Placed hidden rooms with zero visual or audio tells | Signpost secrets via cracked stones, subtle floor discolorations, asymmetric torches, or visible unreachable teasers |
| 16 | Dungeon pacing feels exhausting or monotonous (`Combat x8` in a row) | Placed identical combat arenas sequentially without breathing room | Alternate Squeeze and Release: follow intense fights with safe puzzle/lore rooms, chests, or shortcuts |

## 3. World Design, Overworld & Biome Pitfalls

| # | Bug / Symptom | Root Cause | Exact Veteran Fix |
|---|---|---|---|
| 17 | Overworld travel feels empty and boring between towns and dungeons | Left long stretches of plain grass exceeding top-down camera context | Space meaningful Points of Interest (`POI`: ruins, NPCs, shrines, secrets, patrols) every `10-20` seconds of travel |
| 18 | Regions feel identical except for green vs. purple grass recolors | Reskinned tiles without changing traversal hazards, sightlines, or ecology | Require every biome to define 1 unique hazard/traversal rule, distinct cover geometry, custom enemy ecology, and audio |
| 19 | Players wander into endgame zones and get 1-shot without realizing why | Missing visual/environmental soft-gate danger cues | Telegraph high-tier zones via scorched/darkened terrain, armored enemy silhouettes, warning signs, or gate guardians |
| 20 | Invisible walls or arbitrary "You shouldn't go this way yet" popups | Blocked paths with artificial boundaries instead of systemic world gates | Replace invisible walls with consistent Hard Tool Gates (`2U` chasms, cracked boulders, locked seals) |
| 21 | Players forget which locked doors they saw 40 minutes ago in large worlds | World exceeds 20 interconnected rooms with no map memory aid | Provide an auto-updating fog-of-war minimap that marks visited rooms, locked gate icons, and fast-travel nodes |
| 22 | Town hub feels tedious to resupply because shop, inn, and smith are scattered | Spread essential town services across multiple distant screens | Place Rest/Save, Shop, and Upgrade Smith within `1` screen (`<= 12-16` tiles) of the town entrance/waypoint |

## 4. Combat System, Game Feel & Boss Pitfalls

| # | Bug / Symptom | Root Cause | Exact Veteran Fix |
|---|---|---|---|
| 23 | Enemies hit the player instantly with no reaction time ("cheap hits") | Spawned enemy hitboxes on frame 1 or wind-up `< 250ms` | Enforce `350-550ms` readable visual+audio wind-ups for standard attacks (`650-1000ms` for heavy slams) before active frames |
| 24 | Melee attacks feel weightless, floaty, and disconnected | Missing hitstop, hit-flash, directional knockback, and audio punch | Add Sakurai hitstop (`30-90ms`), `2-3f` white hit-flash, directional particles/knockback, and pitch-varied impact SFX |
| 25 | Players complain controls "drop inputs" during rapid combos or dodges | Ignored action inputs pressed slightly before recovery frames finished | Implement a `100-150ms` (`6-9f`) input buffer and allow late recovery cancels into dodge/dash |
| 26 | Two overlapping enemies kill the player from 100% HP in 2 frames | Zero post-hit mercy invulnerability and unlimited simultaneous attackers | Grant `0.5-0.8s` post-damage i-frames and enforce an AI attack-token ring (`max 2-3` active attackers) |
| 27 | Hits that visually clipped the edge of player cloak still deal damage | Hurtbox matched full sprite rectangle and enemy hitboxes were oversized | Shrink player hurtbox (`~70-80%` sprite core) and keep player attack hitboxes slightly generous (`+15-25%`) |
| 28 | Heavy screenshake obscures projectiles and causes player nausea | Used long high-amplitude random shake on every light hit | Use short (`80-180ms`) quadratic trauma-decayed directional micro-shake and expose a `0-100%` settings slider |
| 29 | Boss fight feels unfair or frustrating to retry | Off-screen boss leaps, input-reading counters, or 3-minute boss runback | Telegraph off-screen strikes on-screen first, use deterministic timers/spacing instead of input reading, and put checkpoints by the boss door |
| 30 | Boss phase transitions hit the player unfairly during roar/transformation | Left boss contact damage or active hazards live during phase cutscene | Grant brief clean transition separation (`1.0-1.5s` safe telegraph pushback) before Phase 2 attacks begin |

## 5. Game Balancing, Math & Economy Pitfalls

| # | Bug / Symptom | Root Cause | Exact Veteran Fix |
|---|---|---|---|
| 31 | Damage suddenly jumps from `1` to `10+` after 1 sword upgrade, or fast weapons deal `1` dmg | Used naive subtractive armor (`ATK - DEF`) with flat reduction cliffs | Switch to hyperbolic mitigation (`ATK * K / (K + DEF)`) so Effective HP scales smoothly and fast/slow weapons stay fair |
| 32 | Armor stacking near 80-95% makes player virtually immortal | Used uncapped linear `%` damage reduction (`1 - DEF%`) | Cap percentage mitigation low (`<= 60%`) or use hyperbolic `K / (K + DEF)` where EHP scales linearly |
| 33 | Mid-game enemies turn into 25-hit HP sponges or player 1-shots everything | Picked `HP/ATK/DEF` arbitrarily per zone without anchoring `HTK` | Anchor target Hits-To-Kill (`3-5` grunt, `10-16` elite) and Player Survival (`3-5` hits) in a spreadsheet from Level 1 to Max |
| 34 | One weapon/skill dominates 95% of encounters while 10 others are useless | Failed to cost stats via power budget or create intransitive counters | Enforce equal point budgets per tier and design rock-paper-scissors encounter counters (shields, zoners, rushers) |
| 35 | 20% crit/drop chance streaks 12 failures in a row and feels "rigged" | Used pure independent Bernoulli RNG for player-facing procs | Use Pseudo-Random Distribution (`PRD` / pity counter) or bell-curve damage rolls (`rand(0.9, 1.1)`) |
| 36 | Players hoard 999,999 gold by mid-game with nothing worth buying ("Mudflation") | Currency faucets far exceed meaningful recurring sinks | Pair every gold/drop faucet with recurring sinks (consumable restocks, quadratic upgrade tiers, crafting, town investments) |
| 37 | Infinite-gold exploit via buying ingredients, crafting, and selling output | Crafted item sell price exceeded total buy price of raw ingredients | Enforce `sell_price <= 0.25-0.35 * buy_price` and verify crafted sell value `<` sum of ingredient buy costs |
| 38 | Players hoard healing potions and soft-lock or refuse to use consumables | Consumables are scarce finite items with no renewable baseline | Provide a renewable baseline heal (shrine-refilled flasks or hit-charged heal) alongside bonus consumables |

## 6. Progression, Attributes & Quest Pitfalls

| # | Bug / Symptom | Root Cause | Exact Veteran Fix |
|---|---|---|---|
| 39 | Warriors always dump `INT` and Mages dump `STR` ("Dump Stat trap") | Attributes only scaled a single narrow class mechanic | Ensure every core attribute (`Might`, `Agility`, `Vitality`, `Focus`) benefits all builds with distinct secondary utilities |
| 40 | Level-ups feel invisible (`+2 HP, +1 ATK`) while enemies scale at the exact same rate | Pure vertical inflation creating a "Treadmill Illusion" | Pair modest vertical gains with horizontal unlocks (new passives, weapon movesets, relic synergies) and visible earlier mastery |
| 41 | Players hit a sudden 2-hour XP grind wall at Level 10 | Arbitrary steep exponential XP curve (`L^3`) with low quest XP | Anchor XP curves to Battles-To-Level (`3-5` early, `8-15` mid) and award `40-60%` of level XP via quests/exploration |
| 42 | Inventory fills with 50 nearly identical "+1% trash" swords | Dropped high-volume low-value gear instead of curated rewards | Drop fewer, meaningful sidegrades/materials and place unique build items in fixed chests, quests, or vendors |
| 43 | Quest breaks permanently if player clears the dungeon before talking to NPC | Implemented quests as fragile linear `if talkedToNPC` boolean flags | Model quests as resilient state machines supporting out-of-order item discovery and fallback turn-in states |
| 44 | Every side quest is an uninspired "Kill 10 slimes / Fetch 5 herbs" chore | Treated quests as filler XP dispensers without narrative stakes | Give quests 4 beats: Hook -> Investigation/Action -> Complication/Twist -> Choice or Visible World Impact |
| 45 | Escort NPC dies in spikes or walks painfully slower than the player | Tied mission fail state to fragile slow pathfinding AI | Match escort speed to player run speed, rubberband off-screen, and make escort NPCs invulnerable outside brief clear defense beats |
| 46 | Players skip all dialogue and still don't know where to go next | Buried 1 critical clue inside 6 paragraphs of purple prose | Cap dialogue boxes to `1-3` crisp lines (`<= 180` chars) and surface explicit objective clues in the Quest Journal |

## 7. UI/UX, Readability & Playtesting Pitfalls

| # | Bug / Symptom | Root Cause | Exact Veteran Fix |
|---|---|---|---|
| 47 | Player takes hits from projectiles they couldn't see against busy grass/floors | Ground tiles had high contrast/saturation matching actors and bullets | Mute floor contrast/saturation; give projectiles bright cores + dark rims so screenshots pass the Squint Test |
| 48 | Combat HUD blocks corners or hides approaching enemies | Oversized ornate frames covering `> 20%` of viewport | Keep HUD compact (`<= 12%` screen edges) and move transient cues (damage, cast bars, statuses) into world space |
| 49 | Players cannot tell if a new item is an upgrade without doing mental math | Item tooltips lacked numeric diffs or used vague words ("slightly boosts") | Show exact numeric values and green/red stat-diff comparisons directly on hover/selection |
| 50 | Repetitive footstep/sword SFX becomes irritating within 3 minutes | Played a single identical `.wav` file at fixed pitch on every trigger | Randomize pitch (`0.92-1.08`), cycle `3-4` SFX variations, and duck footsteps/ambience below Priority-1 combat cues |
| 51 | Hard boss or puzzle feels unfair because the player lacks feedback on why they failed | Missing audio/visual parry, armor-clink, or immunity tell | Play distinct metallic "clink" + zero-damage icon when hitting invulnerable shields so players learn immediately |
| 52 | Designer insists "the puzzle is obvious" while 4 of 5 playtesters get stuck | Tested only with insider knowledge and talked testers through roadblocks | Run **silent playtests** with fresh eyes; never explain controls or solutions aloud—fix every hesitation >5s in design |
| 53 | Death penalty wastes 20 minutes of exploration and causes player churn | Sparse save points + unskippable pre-boss cutscenes | Auto-save at room/zone transitions, place respawn shrines outside bosses, and auto-skip seen cutscenes on retry |
| 54 | Game forces mouse precision on gamepad or locks keyboard users out of menus | Designed UI exclusively for one input device | Support full keyboard/gamepad focus navigation + zero-delay hover tooltips and remappable bindings |
| 55 | Late-game content breaks save compatibility or balance after patch tweaks | Hardcoded stats/quests inside scene objects instead of data tables | Externalize enemies, items, loot, and quests into versioned Type Object tables with an Event Bus decoupling UI/Audio |

## 8. Tileset, Map Assembly & Asset Kit Pitfalls

| # | Bug / Symptom | Root Cause | Exact Veteran Fix |
|---|---|---|---|
| 56 | Map looks like a sterile tiled checkerboard ("griditis") | Painted square rooms on 1 flat layer with uniform 33/33/33 tile noise and no prop clusters | Break rectangles with alcoves/pillars, use weighted floor variants (`70/20/10`), Dual-Grid transitions, and Rule-of-3 prop clusters |
| 57 | Sprites look mismatched ("mixels") with blurry or inconsistent pixel sizes | Mixed `16px` tiles, `64px` actors, and fractional sprite scaling | Enforce one strict `PPU` (`16px` or `32px = 1U`) across all tiles, actors, and props with zero arbitrary scaling |
| 58 | Player renders behind floor decals or walks on top of tree canopies | Combined ground, walls, actors, and roofs onto 1–2 layers | Use the 7-layer stack (`Ground -> Transition -> Decals -> Walls/Cliffs -> Y-Sort Actors/Props -> Overhangs/Roofs -> Logic`) |
| 59 | Players cannot tell if a cliff edge is walkable ground or an impassable drop | Missing consistent vertical cliff height and contact shadows | Standardize `1U`/`2U` cliff faces with top cap rim + shaded vertical face + base drop shadow + `>=2U` stairways |
| 60 | House/inn interiors feel suffocating and camera clips outside black void | Built interior tilemaps at the exact exterior building footprint (`4x4`) | Apply TARDIS interior scale (`1.5x–2.5x` exterior footprint) and clamp camera bounds to interior room confiners |
| 61 | Art production stalls after drawing 200 one-off props used once each | Authored bespoke room art without an Asset Manifest or reuse minimum | Partition assets into Structural Kit, Hero Landmarks, Affordances, and Clutter; cut or merge non-landmarks used `<3` times |
| 62 | Players ignore switches/chests or try to pick up background rocks | Interactive affordances shared identical contrast/colors with static clutter | Give interactables high-saturation accents, rim highlights, and state animations while keeping decor muted |
| 63 | Characters pop awkwardly in front of trees/tables when walking behind them | Placed Y-sort pivot at sprite center instead of bottom feet contact point | Anchor Y-sort pivot strictly at bottom-center feet (`y_sort_origin`) and match ground collider to base footprint |
| 64 | Tile borders show ugly seams or missing corner transitions on 1-tile paths | Used incomplete 16-tile set on same-grid corners without inner/outer cases | Switch to a **Dual-Grid 15-Tile** half-offset system or full 47-tile Blob autotile |
| 65 | Player walks through solid fences or collides with thin air beside walls | Visual tile placement drifted out of sync with hand-painted collision box layer | Generate collisions from structural wall layers / LDtk IntGrid / Tiled tile-collision shapes automatically |

## 9. Procedural Map & Puzzle Design Pitfalls

| # | Bug / Symptom | Root Cause | Exact Veteran Fix |
|---|---|---|---|
| 66 | Procedural dungeon feels like soulless oatmeal noise or cramped mazes | Generated rooms/corridors purely from Perlin noise or raw Drunkard's Walk | Combine macro graph generation with hand-crafted room templates (`13x9U+`) preserving cover and `>=2U` doorways |
| 67 | Procedural seed spawns Boss Door or Key behind an unreachable wall | Skipped post-generation graph/grid connectivity verification | Run deterministic Flood-Fill / BFS from Spawn respecting lock-key gates; reject and re-roll broken seeds |
| 68 | Procedural branches force long empty backtracking through cleared rooms | Built pure tree graph instead of cyclic loops | Use Cyclic Dungeon Generation (*Unexplored*) to pair lock-key paths with return shortcuts |
| 69 | Player pushes a Sokoban block into a corner and soft-locks the entire save | Puzzle blocks stay permanently stuck with no room reset mechanism | Auto-reset push-blocks on room exit or provide a visible reset floor switch near the puzzle entrance |
| 70 | Pulling a lever opens a distant door, leaving the player confused on what changed | Triggered off-screen gate with zero camera feedback or visual wiring | Draw visible floor conduits (`Switch -> Door`) and pan camera smoothly (`0.6–1.0s`) with an audio cue to off-screen unlocks |
| 71 | Players brute-force puzzle switches randomly instead of having an "Aha!" moment | Used >8 identical levers or "moon logic" clues unrelated to core verbs | Limit active puzzle elements to `3–5` clear pieces, teach the single rule safely first, and anchor solutions to core verbs |
| 72 | Buggy procedural layout cannot be reproduced or debugged from QA reports | Called unseeded `Random()` during generation | Pass and log an explicit `uint64` run seed so every generated map is 100% deterministic |
| 73 | Cave generator pinches diagonal corners down to impassable 1-tile cracks | Used Cellular Automata without minimum morphological clearance pass | Run a `2x2` corridor widening/clearance pass along all critical A* paths between rooms |

## 10. Enemy AI, Companion, Camera & Lighting Pitfalls

| # | Bug / Symptom | Root Cause | Exact Veteran Fix |
|---|---|---|---|
| 74 | Five melee enemies fuse into one overlapping sprite blob and stunlock player | Every enemy ran raw `move_toward(player)` with no slot limit or separation | Implement a Combat Attack Token ring (`max 2–3` active attackers; others orbit at `3–4U`) plus ally separation forces |
| 75 | Enemies chase the player across 4 screens or snap to 100% HP mid-fight at leash edge | Missing or overly strict tether/leash state machine | Set `5–7U` aggro and `12–16U` leash with a `3s` disengage grace delay before smooth retreat and gradual regen |
| 76 | Players think AI enemies "teleported" or "cheated" without warning | AI switched from patrol to charge/buff silently with no visual/audio bark | Externalize AI states with `?` / `!` alert barks (`0.4–0.6s` anticipation) and visible buff tethers |
| 77 | Companion NPC traps the player inside a 2-tile doorway or alerts stealth guards | Companion had solid player collision and triggered enemy detection | Disable player-vs-companion solid collision, keep followers behind player, and exempt companions from stealth aggro |
| 78 | Camera shows black void outside map walls or jitters on micro-movements | Missing room confiner bounds and camera deadzone damping | Clamp camera strictly inside active room confiners and apply a small central deadzone (`1.5x1U`) with smooth damping |
| 79 | Aim look-ahead makes players dizzy when flicking mouse cursor rapidly | Uncapped look-ahead offset snapping instantaneously to cursor distance | Cap aim look-ahead `<= 25%` of screen half-width and smooth-damp transitions |
| 80 | Atmospheric darkness or fog hides enemy projectiles and telegraphs | Ambient light dropped near `0%` without emissive hazard contrast | Keep `12–20%` ambient silhouette contrast, `4.5–6U` lantern radius, and unlit/emissive enemy eyes and projectiles |
| 81 | Background music loops robotically across calm towns and intense boss fights | Used one static audio loop regardless of encounter state | Use vertical music stems (fade in percussion on combat aggro) and quantized transitions for Boss Phase 2 |
| 82 | AI agent invents chaotic ad-hoc GDD, stat tables, or asset specs every session | Authored design docs from scratch without structured schema templates | Use the standardized templates in `docs/18_ai_agent_game_design_templates_and_blueprints.md` |

---

## 11. Mandatory Pre-Production & Pre-Release Game Design QA Gate

Verify all **16 items** before signing off a 2D Top-Down RPG milestone or vertical slice:

1. **Pillars & Elegance**: Are 3–4 Design Pillars documented, and does every system pass the Razor Test with high Depth-to-Complexity?
2. **Micro Loop Graybox**: Does movement + 1 combat encounter feel crisp in an untextured graybox room (diagonal normalized, corner nudging, `40–70ms` acceleration)?
3. **Spatial Metrics Locked**: Are `1U` footprint, `2–4U` corridor widths, `>= 3U` safe door buffers, and on-screen aggro (`5–7U`) enforced across all maps?
4. **7-Layer Map & Autotiles**: Are Tiled/LDtk maps split cleanly across Layers `0–6` with consistent `1U/2U` elevation, TARDIS interior scale, Dual-Grid/Wang/Blob autotiles, and zero griditis?
5. **Asset Manifest & Zero Mixels**: Is every biome backed by a 4-bucket Modular Kit Manifest (`PPU` uniform, bottom-center feet pivots, clear interactive affordances, `>= 3` reuse)?
6. **Graph-Verified Dungeons & Procgen**: Are hand-crafted lock-and-key graphs proven soft-lock-free, and do procedural maps enforce seeded determinism + Flood-Fill reachability?
7. **Distinct Biomes & Hubs**: Does every biome introduce a unique gameplay/hazard rule, and do towns cluster core services within 1 screen?
8. **Zero-Soft-Lock Puzzles**: Do push-block/state puzzles include instant room/button reset, visible floor conduits, and off-screen door camera feedback?
9. **Readable Combat & AI Choreography**: Do attacks have `>= 350ms` telegraphs, Hitstop, input buffering (`100–150ms`), Attack Token rings (`max 2–3` attackers), and non-blocking companions?
10. **Spreadsheet-Verified Balance**: Are `HTK`, `TTK`, `EHP`, and Player Survival Hits flat/smooth in a Level `1..Max` spreadsheet using hyperbolic or capped armor math?
11. **No Dump Stats & Closed Economy**: Does every attribute serve multiple builds, and do recurring currency sinks prevent mudflation and buy/sell arbitrage?
12. **Resilient Quests & Concise Text**: Do quest state machines handle out-of-order discovery, keep dialogue `<= 3` lines/box, and update a clear Quest Log?
13. **Camera & Confiners**: Is camera movement clamped inside room bounds (zero black void) with smooth deadzone/damping and safe room-transition pauses?
14. **Squint-Test Readability & Lighting**: Do floor tiles stay low-contrast while hazards, telegraphs, and projectiles pop unmistakably even in dark biomes?
15. **Adaptive Audio & Accessibility**: Are combat telegraphs audibly distinct, SFX pitch-varied, music adaptive, and Screen Shake / Volume / Difficulty sliders exposed?
16. **Silent Playtest Cleared**: Have at least 2–3 fresh playtesters completed the Vertical Slice end-to-end without verbal designer hints?
