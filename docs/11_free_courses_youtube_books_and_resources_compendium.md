---
doc_id: free-courses-youtube-books-and-resources-compendium
title: Free Game Design Courses, Online Books, YouTube Playlists, GDC Talks & GitHub Compendium
topic: courses-catalog
kind: catalog
scope: All Game Design Disciplines & 2D Top-Down RPGs
difficulty: beginner-to-advanced
tags: courses, books, youtube, gdc, level-design, world-design, game-balance, rpg, gmtk, sakurai, tim-cain, red-blob-games, github
sources:
  - Verified live HTTP endpoints, YouTube playlists/videos, and GitHub repositories in fetch_sources.py
---

# Free Game Design Courses, Online Books, YouTube Playlists, GDC Talks & GitHub Compendium

Every resource listed below is **free, publicly accessible, and indexed/fetchable** via `fetch_sources.py` into `raw_sources/` for full local RAG retrieval.

---

## 1. Free Online Books & Structured Courses

| Resource | Author / Institution | Topics Covered | URL |
|---|---|---|---|
| **The Level Design Book** | Robert Yang, Andrew Yoder & contributors | Full level design pipeline: pre-production, pacing, metrics, modular kits, environment art, lighting, layout, flow, circulation, typology, gates, combat, wayfinding, playtesting | https://book.leveldesignbook.com/ |
| **Tiled Map Editor Docs** | Thorbjørn Lindeijer & contributors | Layers, Automapping, and multi-map Worlds for 2D tilemaps | https://doc.mapeditor.org/en/stable/ |
| **LDtk Documentation** | Sébastien Benard (Deepnight) | IntGrid layers, Auto-Layers rule sets, and multi-level World layouts | https://ldtk.io/docs/ |
| **Game Balance Concepts** (10-Level Course) | Ian Schreiber | Complete math & systems balancing course: numeric relationships, transitive cost curves, probability/RNG, situational balance, progression pacing, metrics, intransitive RPS | https://gamebalanceconcepts.wordpress.com/ |
| **Game Programming Patterns** | Robert Nystrom | Type Object, State, Command, Observer, Object Pool, Spatial Partition, Game Loop, Component | https://gameprogrammingpatterns.com/ |
| **Balancing Multiplayer Games** (Parts 1–4) | David Sirlin | Definitions, viable options, fairness, asymmetric balancing, designer intuition | https://www.sirlin.net/articles/balancing-multiplayer-games-part-1-definitions |
| **Reverse Design Series** (*Diablo II*, *FF6*) | Patrick Holleman (The Game Design Forum) | Mathematical & structural deconstruction of classic RPG progression, pacing, and combat | https://thegamedesignforum.com/features/RD_D2_1.html |
| **Red Blob Games Interactive Guides** | Amit Patel | 2D square/hex grids, A* pathfinding, 2D line-of-sight visibility, damage roll probability curves, terrain noise & polygonal map generation | https://www.redblobgames.com/ |
| **Boris the Brave Tech Blog** | Boris the Brave | Wave Function Collapse (WFC) explained, *Binding of Isaac* dungeon generation | https://www.boristhebrave.com/ |
| **Puzzle Dependency Charts** | Ron Gilbert (Grumpy Gamer) | Designing logical, bottleneck-free puzzle dependency graphs | https://grumpygamer.com/puzzle_dependency_charts/ |
| **Scroll Back (2D Cameras)** | Itay Keren (GameDeveloper) | Theory & practice of 2D camera deadzones, look-ahead, room snapping, and framing | https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers |
| **Pixelblog 20: Top-Down Tiles** | Slynyrd | Top-down 3/4 tileset construction, elevation, foliage, and environment readability | https://www.slynyrd.com/blog/2019/8/27/pixelblog-20-top-down-tiles |
| **MIT OCW CMS.608 Game Design** | MIT OpenCourseWare | University syllabus covering game mechanics, cybernetic loops, prototyping, and playtesting | https://ocw.mit.edu/courses/cms-608-game-design-fall-2010/pages/syllabus/ |

---

## 2. Curated YouTube Playlists (Series-Level Courses)

| Channel | Playlist | Focus | Playlist URL |
|---|---|---|---|
| **Game Maker's Toolkit** | *Boss Keys* (26 videos) | 2D/3D Zelda & Metroidvania dungeon/world flow graphs, lock-and-key design | https://www.youtube.com/playlist?list=PLc38fcMFcV_ul4D6OChdWhsNsYY3NA5B2 |
| **Game Maker's Toolkit** | *Game Design 101* | Foundational mechanics, balance, difficulty, game feel, economies | https://www.youtube.com/playlist?list=PLc38fcMFcV_vToz9Nvc_YQTNH8hkIQ2uC |
| **Game Maker's Toolkit** | *On the Level* | Spatial layout, puzzle rooms, and pacing breakdowns | https://www.youtube.com/playlist?list=PLc38fcMFcV_sCvRjcKmG8Cby1Q4rG83ew |
| **Game Maker's Toolkit** | *Roguelike Game Design* | Run progression, randomness, procedural rooms, replayability | https://www.youtube.com/playlist?list=PLc38fcMFcV_usGOlmAdqhkOJeUGoh8JM2 |
| **Masahiro Sakurai on Creating Games** | *[B] Game Essence* | Risk-reward, squeeze-and-release, pacing, challenge | https://www.youtube.com/playlist?list=PLgKCjZ2WsVLScUWJZ7ppkHGlCUIXEj5Io |
| **Masahiro Sakurai on Creating Games** | *[C] Planning & Game Design* (30 videos) | Concepting, scope, core mechanics, project direction | https://www.youtube.com/playlist?list=PLgKCjZ2WsVLSmJwGC258l2HhWgf-P877B |
| **Masahiro Sakurai on Creating Games** | *[D] Design Specifics* (18 videos) | Hitstop, input feel, frame timing, camera, combat specifics | https://www.youtube.com/playlist?list=PLgKCjZ2WsVLQUWyKv2-ee6ds7uxtFiZeO |
| **Masahiro Sakurai on Creating Games** | *[H] Effects* & *[J] UI* | Visual impact, HUD clarity, menu responsiveness | https://www.youtube.com/playlist?list=PLgKCjZ2WsVLTVcEHQFioJF263Ip_yoxen |
| **Design Doc** | *RPGs and RPG Mechanics* | Turn-based/action RPG battlefields, pacing, stats, progression | https://www.youtube.com/playlist?list=PL8K0_g1wdQepnKnkZYY6EQDjbKTCvZwuI |
| **Design Doc** | *Boss Design* & *Game Mechanics* | Multi-phase bosses, telegraphs, player agency | https://www.youtube.com/playlist?list=PL8K0_g1wdQeosJzNvs_KFuZa7mqhBYY5T |
| **Timothy Cain** | *System / Level / Narrative Design* | Fallout/Arcanum/Pillars co-creator on RPG skills, attributes, quests, factions | https://www.youtube.com/playlist?list=PLI8W_yHW-3DV-zrnCP0fw3D26Z5OUXJbT |

---

## 3. Essential Individual GDC Talks & Deep-Dive Lectures

### Game Feel & Combat Design
- **Jan Willem Nijman (Vlambeer)** — *The Art of Screenshake*: `https://www.youtube.com/watch?v=AJdEqssNZ-U`
- **Martin Jonasson & Petri Purho** — *Juice It or Lose It*: `https://www.youtube.com/watch?v=Fy0aCDmgnxg`
- **Masahiro Sakurai** — *Eight Hit Stop Techniques* (`tycbMSjDDLg`), *Stop for Big Moments!* (`OdVkEOzdCPw`), *Risk and Reward* (`FXqEykD5Ub4`), *Squeeze and Release* (`TYh5SJb5gWk`)
- **GMTK** — *What Makes a Good Combat System?* (`8X4fx-YncqA`), *The 4 Ps of DOOM's Combat* (`I9ZsFT_eqXY`), *What Makes Good AI?* (`9bbhJi0NBkk`)
- **GDC** — *Taking an Axe to God of War Gameplay*: `https://www.youtube.com/watch?v=kX8Jn3XPoWQ`
- **Design Doc** — *What Makes A Good Multiple Phase Boss Fight?* (`Hul0n2phEHI`), *RPG Battlefields* (`Z47fljJVy6M`)

### Level Design, World Design, Tilesets, Assets & Procedural Maps
- **GMTK Boss Keys** — *A Link to the Past* (`ouO1R6vFDBo`), *Link's Awakening* (`AezAN2RcO8Y`), *Symphony of the Night* (`a1hHOVIkrcc`)
- **GMTK** — *Super Mario 3D World's 4 Step Level Design (Kishotenketsu)* (`dBmIkEvEBtA`), *How to Make a Good 2D Camera* (`TdWFzpgnljs`), *The Challenge of Cameras* (`bHdi5Ar8GXw`)
- **jess::codes (Jess Hammer)** — *Draw Fewer Tiles by Using a Dual-Grid System* (`jEWFSv3ivTg`)
- **Joris Dormans / AI and Games** — *Cyclic Dungeon Generation (Unexplored)* (`mA6PacEZX9M`, `LRp9vLk7amg`)
- **GDC** — *Fallout 4's Modular Level Design* (`QBAM27YbKZg`), *Level & Quest Design Collaboration* (`oLjVwfUABvw`), *Blockmesh & Lighting Tips* (`09r1B9cVEQY`), *Holistic Level Design* (`CpOoTAVeEcU`), *Ten Principles for Good Level Design* (`iNEe3KhMvXM`), *Architecture in Level Design* (`XW7KvppTspc`), *Designing Celeste* (`4RlpMhBKNr0`), *Solving Puzzle Design* (`0xBJwrm9C8w`)
- **GDC (Derek Yu)** — *Spelunky HD Postmortem* (`RiDy6CgBKqs`), *Making of Spelunky 2* (`sL7v9ct6Gis`)
- **Design Doc** — *What Makes a Good RPG Town?* (`uXleufh2mY0`)
- **Adam Millard** — *Why The Best Open World Is A (Slightly) Closed World* (`-as8kVASgXw`), *2000 Year Old Puzzle* (`KAd3lCQFhPc`)

### Puzzles, Enemy AI & Adaptive Audio
- **GMTK** — *Point and Click Puzzle Design* (`EDt6XXsRXag`), *Puzzle Solving or Problem Solving?* (`w1_zmx-wU0U`), *Adaptive Soundtracks in Games* (`b0gvM4q2hdI`)
- **AI and Games / Nathan DC** — *Behaviour Trees: Cornerstone of Modern Game AI* (`6VBCXvfNlCM`), *The AI of Halo 1 Combat Evolved* (`kda7rz5qFtI`)

### Game Balancing, Progression & RPG Systems
- **GDC (Ian Schreiber)** — *A Course About Game Balance*: `https://www.youtube.com/watch?v=tR-9oXiytsk`
- **GDC (Josh Sawyer)** — *'Pillars of Eternity' and Proper Attribute Tuning*: `https://www.youtube.com/watch?v=fvyrEhAMUPo`
- **GMTK** — *How Games Get Balanced* (`WXQzdXPTb2A`), *How Video Game Economies Are Designed* (`Zrf1cou_yVo`), *Dynamic Difficulty (RE4)* (`zFv6KAdQ5SE`)
- **Adam Millard** — *Leveling Up Progression Systems* (`gDQX3jk5xxc`), *How Monster Hunter Mastered Progression* (`V4anoUua_Mo`)
- **Timothy Cain** — *Skill Design in RPGs* (`SL_aTjKsxok`), *Attribute Design* (`G_2kCbPO2sU`), *Quest Implementation* (`pw6tOlmwwYE`), *Making Good Factions* (`u7Q2m-82r4c`)
- **Extra Credits** — *Power Creep* (`Bxszx60ZwGw`), *Perfect Imbalance* (`e31OSVZF77w`), *Depth vs Complexity* (`jVL4st0blGU`), *Challenging vs Punishing* (`ea6UuRTjkKs`)

### Core Design, Quests & Narrative
- **GDC (Mark Rosewater)** — *'Magic: the Gathering': 20 Years, 20 Lessons Learned*: `https://www.youtube.com/watch?v=QHHg99hwQGY`
- **GDC** — *10 Key Quest Design Lessons from The Witcher 3 & Cyberpunk 2077* (`nAkH86__g0o`), *The Design in Narrative Design* (`f8VIlfTtypg`)
- **Design Doc** — *Final Fantasy IX: How to Pace a Game*: `https://www.youtube.com/watch?v=SKEp3fX1JT4`

---

## 4. Open-Source GitHub Repositories

| Repository | Contents | URL |
|---|---|---|
| **munificent/game-programming-patterns** | Full Markdown source of Robert Nystrom's *Game Programming Patterns* | https://github.com/munificent/game-programming-patterns |
| **Roobyx/awesome-game-design** | Curated index of GDDs, design bibles, postmortems, books, and tools | https://github.com/Roobyx/awesome-game-design |
| **bytecauldron/awesome-level-design** | Curated index of level design articles, blockout tools, talks, and books | https://github.com/bytecauldron/awesome-level-design |

---

## 5. Recommended Study Sequence for Building a 2D Top-Down RPG
1. **Week 1 (Core & Verbs)**: Read guides `00` and `01`, watch Sakurai *Game Essence*, Rosewater *20 Lessons*, and GMTK *Kishotenketsu*. Build the 1-room movement + slash graybox.
2. **Week 2 (Combat & Feel)**: Read guides `04` and `08`, watch Nijman *Screenshake*, Sakurai *Hitstop*, and GMTK *Combat Systems*. Tune frames, hitboxes, and enemy telegraphs.
3. **Week 3 (Level & World)**: Read guides `02` and `03` + *The Level Design Book* (`metrics`, `layout`, `flow`, `gates`), watch GMTK *Boss Keys (ALttP)*. Draw dungeon key-lock graphs and graybox 1 mini-dungeon.
4. **Week 4 (Balance, Progression & Quests)**: Read guides `05`, `06`, `07`, `09`, `10` + Ian Schreiber *Game Balance Concepts* + Josh Sawyer *Attribute Tuning*. Build your `Level 1..Max` spreadsheet and silent-playtest your Vertical Slice.
