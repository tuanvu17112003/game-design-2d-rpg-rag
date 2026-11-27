# AI Agent Working Rules — Game Design & 2D Top-Down RPG Development

When designing core loops, mechanics, level layouts, overworld maps, tilesets, modular asset manifests, procedural dungeons, puzzles, enemy/companion AI, cameras, lighting, combat systems, enemy/boss encounters, damage/armor formulas, progression curves, game economies, quests, or RPG UI/UX, **query the `game-design-lessons` MCP server BEFORE guessing numbers, inventing ad-hoc mechanics, or building levels without spatial metrics**.

## Mandatory Retrieval Order

1. **`get_game_design_pitfalls`**: Check known design anti-patterns for the subsystem you are touching (`subtractive armor`, `dump stat`, `hitstop`, `corridor width`, `mudflation`, `fetch quest`, `griditis`, `mixel`, `sokoban`, `attack token`, `camera`).
2. **`search_game_design_lessons`**: Query veteran game design theory, formulas, templates, and patterns (`tier="curated"` first for synthesized rules, metrics tables, math, and templates; `tier="all"` when you want verbatim GDC/GMTK/Sakurai/Tim Cain talks, *The Level Design Book*, *Tiled/LDtk*, *Sirlin*, *Red Blob Games*, or *Game Programming Patterns*). Supports English and Vietnamese queries.
3. **`read_game_design_lesson`**: Read the full curated guide (`00` through `18`) or targeted `section` before finalizing combat frame budgets, tileset/layer stacks, asset manifests, dungeon flow graphs, damage/XP spreadsheets, or quest state machines. Use `18_ai_agent_game_design_templates_and_blueprints.md` for standardized output schemas.
4. **`list_game_design_topics_and_courses`**: Inspect indexed guides, free courses, online books, YouTube playlists, and GitHub repositories.

## Hard Non-Negotiable Rules (Never Violate)

1. **Design Pillars & Razor Discipline**: Define 3–4 falsifiable Design Pillars before adding features; cut any mechanic that contradicts or dilutes a pillar (even if "cool").
2. **Spatial Metrics Before Art**: Lock player footprint (`1U`), corridor width (`2–3U`), arena bounds (`9x7` to `15x11` tiles), dash distance, aggro radius, and viewport visibility BEFORE authoring tilemaps or dungeons.
3. **2D Top-Down Movement & Colliders**: Normalize diagonal movement vectors (`ClampMagnitude`), separate the small feet/ground collider (with corner-sliding forgiveness) from the upper-body hurtbox, and align Y-sort pivots to the feet.
4. **Experience-First Balancing**: Never pick arbitrary `HP`/`ATK`/`DEF` integers in isolation. Anchor desired Hits-To-Kill (`HTK`), Time-To-Kill (`TTK`), and Player Survival Hits (`3–5`), then derive all stat curves backward in a spreadsheet.
5. **No Subtractive Armor Cliffs**: Avoid naive `ATK - DEF` damage formulas unless strictly bounded; prefer hyperbolic (`ATK * K / (K + DEF)`) or capped percentage mitigation so EHP scales predictably without `0`-damage softlocks or one-shot spikes.
6. **Telegraph -> Active -> Punish Combat Contracts**: Every enemy and boss attack must have a readable anticipation telegraph (visual + audio cue) long enough for human reaction (`300–550ms` for standard strikes, `600–1000ms` for heavy slams), paired with deterministic recovery windows.
7. **Game Feel Is Functional Readability**: Use input buffering (`100–150ms`), dodge/attack grace frames, Sakurai-style hitstop (`30–90ms`), directional knockback, and trauma-decayed micro-screenshake to communicate impact without obscuring hazards.
8. **Zero Dump Stats & Anti-Mudflation Economy**: Every RPG attribute must benefit multiple builds cleanly; every currency/item faucet must be paired with meaningful recurring sinks so late-game gold never becomes worthless.
9. **Soft-Lock-Free Quests & Graph-Verified Dungeons**: Model quests as explicit state machines that handle out-of-order item collection or NPC absence; verify dungeon key-lock graphs so players can never waste a small key and permanently soft-lock progression.
10. **Graybox First, Silent Playtest Early**: Prove core feel, pacing, and encounter readability in untextured graybox spaces and run silent playtests before committing polished pixel art or content volume.
