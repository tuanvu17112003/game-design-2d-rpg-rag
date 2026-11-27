"""Fetch playlist inventories, YouTube transcripts/metadata, free web guides, and companion GitHub repos
for the Game Design & 2D Top-Down RPG Practitioner RAG + MCP knowledge base.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import os
import re
import subprocess
import sys
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

from bs4 import BeautifulSoup
import requests

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw_sources"
YT_DIR = RAW / "youtube"
YT_VIDEOS_DIR = YT_DIR / "videos"
WEB_DIR = RAW / "web"
GH_DIR = RAW / "github"

PLAYLISTS = {
    "gmtk_boss_keys": "https://www.youtube.com/playlist?list=PLc38fcMFcV_ul4D6OChdWhsNsYY3NA5B2",
    "gmtk_game_design_101": "https://www.youtube.com/playlist?list=PLc38fcMFcV_vToz9Nvc_YQTNH8hkIQ2uC",
    "gmtk_on_the_level": "https://www.youtube.com/playlist?list=PLc38fcMFcV_sCvRjcKmG8Cby1Q4rG83ew",
    "gmtk_roguelike_design": "https://www.youtube.com/playlist?list=PLc38fcMFcV_usGOlmAdqhkOJeUGoh8JM2",
    "gmtk_indie_design": "https://www.youtube.com/playlist?list=PLc38fcMFcV_vt4RKYlwv6GkKZhpmUMbo4",
    "sakurai_game_essence": "https://www.youtube.com/playlist?list=PLgKCjZ2WsVLScUWJZ7ppkHGlCUIXEj5Io",
    "sakurai_planning_gd": "https://www.youtube.com/playlist?list=PLgKCjZ2WsVLSmJwGC258l2HhWgf-P877B",
    "sakurai_design_specifics": "https://www.youtube.com/playlist?list=PLgKCjZ2WsVLQUWyKv2-ee6ds7uxtFiZeO",
    "sakurai_effects": "https://www.youtube.com/playlist?list=PLgKCjZ2WsVLS_VcVMrFF6eeiI_ER7c6a2",
    "sakurai_ui": "https://www.youtube.com/playlist?list=PLgKCjZ2WsVLTVcEHQFioJF263Ip_yoxen",
    "designdoc_rpg_mechanics": "https://www.youtube.com/playlist?list=PL8K0_g1wdQepnKnkZYY6EQDjbKTCvZwuI",
    "designdoc_boss_design": "https://www.youtube.com/playlist?list=PL8K0_g1wdQeosJzNvs_KFuZa7mqhBYY5T",
    "designdoc_game_mechanics": "https://www.youtube.com/playlist?list=PL8K0_g1wdQepKF0a8eh_4dhhivcSrSKyO",
    "timcain_system_design": "https://www.youtube.com/playlist?list=PLI8W_yHW-3DV-zrnCP0fw3D26Z5OUXJbT",
    "timcain_level_design": "https://www.youtube.com/playlist?list=PLI8W_yHW-3DUHt9I1BoHMJxCV-j2T_d_0",
    "timcain_narrative_design": "https://www.youtube.com/playlist?list=PLI8W_yHW-3DXX2L-3U-CYNKdxh9tuGIto",
}

CURATED_VIDEO_IDS: list[tuple[str, str]] = [
    # Game Feel & Combat
    ("AJdEqssNZ-U", "nijman_art_of_screenshake"),
    ("Fy0aCDmgnxg", "jonasson_purho_juice_it_or_lose_it"),
    ("tycbMSjDDLg", "sakurai_eight_hitstop_techniques"),
    ("OdVkEOzdCPw", "sakurai_stop_for_big_moments"),
    ("FXqEykD5Ub4", "sakurai_risk_and_reward"),
    ("TYh5SJb5gWk", "sakurai_squeeze_and_release"),
    ("IGpEp0R1_xY", "sakurai_how_good_were_players_actions"),
    ("216_5nu4aVQ", "gmtk_secrets_of_game_feel_and_juice"),
    ("8X4fx-YncqA", "gmtk_what_makes_a_good_combat_system"),
    ("I9ZsFT_eqXY", "gmtk_4_ps_of_doom_combat"),
    ("9bbhJi0NBkk", "gmtk_what_makes_good_ai"),
    ("kX8Jn3XPoWQ", "gdc_taking_an_axe_to_god_of_war_gameplay"),
    ("Hul0n2phEHI", "designdoc_multiple_phase_boss_fight"),
    ("Z47fljJVy6M", "designdoc_rpg_battlefields"),
    # Level Design & World Design
    ("ouO1R6vFDBo", "gmtk_boss_keys_alttp_dungeons"),
    ("AezAN2RcO8Y", "gmtk_boss_keys_links_awakening_dungeons"),
    ("dBmIkEvEBtA", "gmtk_mario_4_step_level_design_kishotenketsu"),
    ("a1hHOVIkrcc", "gmtk_boss_keys_sotn_world_design"),
    ("iNEe3KhMvXM", "gdc_ten_principles_for_good_level_design"),
    ("XW7KvppTspc", "gdc_architecture_in_level_design"),
    ("4RlpMhBKNr0", "gdc_level_design_workshop_celeste"),
    ("0xBJwrm9C8w", "gdc_level_design_workshop_puzzle_design"),
    ("eSB29qx6sWw", "gdc_level_design_of_god_of_war"),
    ("-as8kVASgXw", "adammillard_best_open_world_slightly_closed"),
    ("RiDy6CgBKqs", "gdc_derek_yu_spelunky_hd_postmortem"),
    ("sL7v9ct6Gis", "gdc_derek_yu_making_of_spelunky_2"),
    # Game Balancing, Economy & Progression
    ("tR-9oXiytsk", "gdc_ian_schreiber_course_about_game_balance"),
    ("fvyrEhAMUPo", "gdc_josh_sawyer_pillars_attribute_tuning"),
    ("WXQzdXPTb2A", "gmtk_how_games_get_balanced"),
    ("Zrf1cou_yVo", "gmtk_how_video_game_economies_are_designed"),
    ("zFv6KAdQ5SE", "gmtk_dynamic_difficulty_resident_evil_4"),
    ("Ip5pYl-MuYs", "gmtk_point_of_hard_games"),
    ("V4anoUua_Mo", "adammillard_monster_hunter_progression"),
    ("gDQX3jk5xxc", "adammillard_leveling_up_progression_systems"),
    ("SL_aTjKsxok", "timcain_skill_design_in_rpgs"),
    ("G_2kCbPO2sU", "timcain_attribute_design"),
    ("Bxszx60ZwGw", "extracredits_power_creep"),
    ("e31OSVZF77w", "extracredits_perfect_imbalance"),
    ("jVL4st0blGU", "extracredits_depth_vs_complexity"),
    ("ea6UuRTjkKs", "extracredits_challenging_vs_punishing"),
    # Core Game Design, Quests, Narrative & Architecture
    ("QHHg99hwQGY", "gdc_mark_rosewater_20_years_20_lessons"),
    ("iIOIT3dCy5w", "gmtk_how_to_think_like_a_game_designer"),
    ("nAkH86__g0o", "gdc_witcher3_cyberpunk_10_quest_design_lessons"),
    ("f8VIlfTtypg", "gdc_the_design_in_narrative_design"),
    ("pw6tOlmwwYE", "timcain_quest_implementation"),
    ("u7Q2m-82r4c", "timcain_making_good_factions"),
    ("SKEp3fX1JT4", "designdoc_ff9_how_to_pace_a_game"),
    ("MLCAqlPGV_k", "jonastyroller_3_fun_hacks_game_design"),
    ("X93QY7hLaQU", "adammillard_how_good_design_ruins_games"),
    # Tilesets, Dual-Grid, Modular Kits, Procgen, Puzzles, AI & Cameras
    ("jEWFSv3ivTg", "jesscodes_dual_grid_tileset_system"),
    ("mA6PacEZX9M", "joris_dormans_cyclic_dungeon_generation"),
    ("LRp9vLk7amg", "aiandgames_unexplored_cyclic_dungeons"),
    ("QBAM27YbKZg", "gdc_fallout4_modular_level_design"),
    ("oLjVwfUABvw", "gdc_level_and_quest_design_collaboration"),
    ("09r1B9cVEQY", "gdc_blockmesh_and_lighting_tips"),
    ("CpOoTAVeEcU", "gdc_holistic_level_design"),
    ("EDt6XXsRXag", "gmtk_point_and_click_puzzle_design"),
    ("w1_zmx-wU0U", "gmtk_puzzle_solving_or_problem_solving"),
    ("TdWFzpgnljs", "gmtk_how_to_make_a_good_2d_camera"),
    ("bHdi5Ar8GXw", "gmtk_the_challenge_of_cameras"),
    ("b0gvM4q2hdI", "gmtk_adaptive_soundtracks_in_games"),
    ("6VBCXvfNlCM", "aiandgames_behaviour_trees_game_ai"),
    ("kda7rz5qFtI", "halo_combat_evolved_ai_design"),
    ("KAd3lCQFhPc", "adammillard_2000_year_old_puzzle"),
    ("uXleufh2mY0", "designdoc_what_makes_a_good_rpg_town"),
    ("R7rd4-ua2AI", "sakurai_being_kind_to_beginners"),
    ("ZE8v7uVGepM", "extracredits_creating_great_design_docs"),
]

WEB_GUIDES: list[tuple[str, str]] = [
    # The Level Design Book (raw Markdown chapters)
    ("ldb_introduction", "https://book.leveldesignbook.com/introduction.md"),
    ("ldb_process_overview", "https://book.leveldesignbook.com/process/overview.md"),
    ("ldb_preproduction", "https://book.leveldesignbook.com/process/preproduction.md"),
    ("ldb_pacing", "https://book.leveldesignbook.com/process/preproduction/pacing.md"),
    ("ldb_worldbuilding", "https://book.leveldesignbook.com/process/preproduction/worldbuilding.md"),
    ("ldb_scope", "https://book.leveldesignbook.com/process/preproduction/scope.md"),
    ("ldb_combat", "https://book.leveldesignbook.com/process/combat.md"),
    ("ldb_enemy_design", "https://book.leveldesignbook.com/process/combat/enemy.md"),
    ("ldb_encounter_design", "https://book.leveldesignbook.com/process/combat/encounter.md"),
    ("ldb_cover", "https://book.leveldesignbook.com/process/combat/cover.md"),
    ("ldb_map_balance", "https://book.leveldesignbook.com/process/combat/balance.md"),
    ("ldb_layout", "https://book.leveldesignbook.com/process/layout.md"),
    ("ldb_flow", "https://book.leveldesignbook.com/process/layout/flow.md"),
    ("ldb_circulation", "https://book.leveldesignbook.com/process/layout/flow/circulation.md"),
    ("ldb_criticalpath", "https://book.leveldesignbook.com/process/layout/criticalpath.md"),
    ("ldb_typology", "https://book.leveldesignbook.com/process/layout/typology.md"),
    ("ldb_gates", "https://book.leveldesignbook.com/process/layout/typology/gates.md"),
    ("ldb_blockout", "https://book.leveldesignbook.com/process/blockout.md"),
    ("ldb_composition", "https://book.leveldesignbook.com/process/blockout/massing/composition.md"),
    ("ldb_prospect_refuge", "https://book.leveldesignbook.com/process/blockout/massing/prospect-refuge.md"),
    ("ldb_metrics", "https://book.leveldesignbook.com/process/blockout/metrics.md"),
    ("ldb_wayfinding", "https://book.leveldesignbook.com/process/blockout/wayfinding.md"),
    ("ldb_playtesting", "https://book.leveldesignbook.com/process/blockout/playtesting.md"),
    ("ldb_scripting", "https://book.leveldesignbook.com/process/scripting.md"),
    ("ldb_modular_kits", "https://book.leveldesignbook.com/process/blockout/metrics/modular.md"),
    ("ldb_env_art", "https://book.leveldesignbook.com/process/env-art.md"),
    ("ldb_landscape", "https://book.leveldesignbook.com/process/blockout/massing/landscape.md"),
    ("ldb_lighting", "https://book.leveldesignbook.com/process/lighting.md"),
    ("ldb_studies_sp", "https://book.leveldesignbook.com/studies/sp.md"),
    ("ldb_parti", "https://book.leveldesignbook.com/process/layout/parti.md"),
    ("ldb_massing", "https://book.leveldesignbook.com/process/blockout/massing.md"),
    ("ldb_persona", "https://book.leveldesignbook.com/process/blockout/playtesting/persona.md"),
    # Tiled & LDtk Official Docs
    ("tiled_layers", "https://doc.mapeditor.org/en/stable/manual/layers/"),
    ("tiled_automapping", "https://doc.mapeditor.org/en/stable/manual/automapping/"),
    ("tiled_worlds", "https://doc.mapeditor.org/en/stable/manual/worlds/"),
    ("ldtk_layers", "https://ldtk.io/docs/general/layers/"),
    ("ldtk_autolayers", "https://ldtk.io/docs/tutorials/auto-layers/"),
    ("ldtk_world", "https://ldtk.io/docs/general/world/"),
    # Ian Schreiber — Game Balance Concepts (10-Level Free Course)
    ("gbc_01_intro", "https://gamebalanceconcepts.wordpress.com/2010/07/07/level-1-intro-to-game-balance/"),
    ("gbc_02_numeric", "https://gamebalanceconcepts.wordpress.com/2010/07/14/level-2-numeric-relationships/"),
    ("gbc_03_transitive_cost", "https://gamebalanceconcepts.wordpress.com/2010/07/21/level-3-transitive-mechanics-and-cost-curves/"),
    ("gbc_04_probability", "https://gamebalanceconcepts.wordpress.com/2010/07/28/level-4-probability-and-randomness/"),
    ("gbc_05_randomness_wrong", "https://gamebalanceconcepts.wordpress.com/2010/08/04/level-5-probability-and-randomness-gone-horribly-wrong/"),
    ("gbc_06_situational", "https://gamebalanceconcepts.wordpress.com/2010/08/11/level-6-situational-balance/"),
    ("gbc_07_progression_pacing", "https://gamebalanceconcepts.wordpress.com/2010/08/18/level-7-advancement-progression-and-pacing/"),
    ("gbc_08_metrics_stats", "https://gamebalanceconcepts.wordpress.com/2010/08/25/level-8-metrics-and-statistics/"),
    ("gbc_09_intransitive", "https://gamebalanceconcepts.wordpress.com/2010/09/01/level-9-intransitive-mechanics/"),
    ("gbc_10_final_boss", "https://gamebalanceconcepts.wordpress.com/2010/09/08/level-10-final-boss/"),
    # David Sirlin — Balancing Multiplayer & Systems Design
    ("sirlin_balance_1_definitions", "https://www.sirlin.net/articles/balancing-multiplayer-games-part-1-definitions"),
    ("sirlin_balance_2_viable_options", "https://www.sirlin.net/articles/balancing-multiplayer-games-part-2-viable-options"),
    ("sirlin_balance_3_fairness", "https://www.sirlin.net/articles/balancing-multiplayer-games-part-3-fairness"),
    ("sirlin_balance_4_intuition", "https://www.sirlin.net/articles/balancing-multiplayer-games-part-4-intuition"),
    # The Game Design Forum — Reverse Design Case Studies
    ("tgdf_reverse_design_diablo2", "https://thegamedesignforum.com/features/RD_D2_1.html"),
    ("tgdf_reverse_design_ff6", "https://thegamedesignforum.com/features/reverse_design_ff6_1.html"),
    # Red Blob Games — 2D Grids, Pathfinding, Visibility, Damage Probability & Procgen
    ("redblob_astar", "https://www.redblobgames.com/pathfinding/a-star/introduction.html"),
    ("redblob_grid_parts", "https://www.redblobgames.com/grids/parts/"),
    ("redblob_visibility", "https://www.redblobgames.com/articles/visibility/"),
    ("redblob_damage_rolls", "https://www.redblobgames.com/articles/probability/damage-rolls.html"),
    ("redblob_terrain_noise", "https://www.redblobgames.com/maps/terrain-from-noise/"),
    ("redblob_mapgen2", "https://www.redblobgames.com/maps/mapgen2/"),
    ("redblob_hexagons", "https://www.redblobgames.com/grids/hexagons/"),
    # Boris the Brave, Ron Gilbert, 2D Camera & Top-Down Tilesets
    ("boris_wfc_explained", "https://www.boristhebrave.com/2020/04/13/wave-function-collapse-explained/"),
    ("boris_dungeon_isaac", "https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/"),
    ("rongilbert_puzzle_charts", "https://grumpygamer.com/puzzle_dependency_charts/"),
    ("itaykeren_2d_cameras", "https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers"),
    ("slynyrd_topdown_tiles", "https://www.slynyrd.com/blog/2019/8/27/pixelblog-20-top-down-tiles"),
    # MIT OpenCourseWare CMS.608 Game Design
    ("mit_cms608_syllabus", "https://ocw.mit.edu/courses/cms-608-game-design-fall-2010/pages/syllabus/"),
]

GITHUB_REPOS = {
    "game_programming_patterns": "https://github.com/munificent/game-programming-patterns.git",
    "awesome_game_design": "https://github.com/Roobyx/awesome-game-design.git",
    "awesome_level_design": "https://github.com/bytecauldron/awesome-level-design.git",
}

HTTP_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,text/markdown,text/plain;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}


def safe_slug(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", text).strip("._")[:96] or "item"


def html_to_markdown(html_text: str, base_url: str) -> tuple[str, str]:
    """Extract clean readable title and Markdown-like text from an HTML page."""
    soup = BeautifulSoup(html_text, "html.parser")
    title = (soup.title.string or "").strip() if soup.title and soup.title.string else base_url

    for tag in soup(["script", "style", "noscript", "svg", "iframe", "nav", "footer", "header"]):
        tag.decompose()

    main = (
        soup.find("article")
        or soup.find("main")
        or soup.find(
            attrs={"class": re.compile(r"(entry-content|post-content|blog-item-content|markdown-body|book-body)", re.I)}
        )
        or soup.body
        or soup
    )

    lines: list[str] = [f"# {title}", f"Source: {base_url}", ""]
    for el in main.find_all(["h1", "h2", "h3", "h4", "p", "li", "pre", "blockquote"], recursive=True):
        if el.name == "p" and el.find_parent("li") is not None:
            continue
        if el.name == "pre":
            code_txt = el.get_text("\n", strip=True)
            if code_txt:
                lines.append(f"\n```\n{code_txt}\n```\n")
            continue
        txt = re.sub(r"\s+", " ", el.get_text(" ", strip=True)).strip()
        if not txt or len(txt) < 3:
            continue
        if el.name == "h1":
            lines.append(f"\n# {txt}\n")
        elif el.name == "h2":
            lines.append(f"\n## {txt}\n")
        elif el.name in ("h3", "h4"):
            lines.append(f"\n### {txt}\n")
        elif el.name == "li":
            lines.append(f"- {txt}")
        elif el.name == "blockquote":
            lines.append(f"> {txt}")
        else:
            lines.append(txt)

    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return title, text


def format_raw_markdown(raw_md: str, base_url: str, alias: str) -> str:
    """Normalize directly fetched Markdown chapters while preserving structure and Source URL."""
    cleaned = raw_md.replace("\r\n", "\n").strip()
    if f"Source: {base_url}" in cleaned[:600]:
        return cleaned
    lines = cleaned.splitlines()
    if lines and lines[0].startswith("# "):
        return f"{lines[0]}\nSource: {base_url}\n\n" + "\n".join(lines[1:]).lstrip("\n")
    title = alias.replace("_", " ").title()
    return f"# {title}\nSource: {base_url}\n\n{cleaned}"


def fetch_web_guides() -> None:
    WEB_DIR.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update(HTTP_HEADERS)

    ok_count = 0
    fail_count = 0
    for alias, url in WEB_GUIDES:
        if not url.startswith("https://"):
            raise ValueError(f"Refusing non-HTTPS web URL for {alias}: {url}")
        dest = (WEB_DIR / f"{safe_slug(alias)}.md").resolve()
        if not dest.is_relative_to(WEB_DIR.resolve()):
            raise ValueError(f"Unsafe target path rejected: {dest}")

        if dest.exists() and dest.stat().st_size > 300:
            ok_count += 1
            print(f"  [cached] {alias}", flush=True)
            continue

        try:
            resp = session.get(url, timeout=25)
            if resp.status_code != 200:
                fail_count += 1
                print(f"  [http {resp.status_code}] {alias} ({url})", flush=True)
                continue

            content_type = (resp.headers.get("Content-Type") or "").lower()
            is_raw_md = (
                url.endswith(".md")
                or "text/markdown" in content_type
                or "text/plain" in content_type
            )
            if is_raw_md and "<html" not in resp.text[:400].lower():
                md_text = format_raw_markdown(resp.text, url, alias)
            else:
                _, md_text = html_to_markdown(resp.text, url)

            if len(md_text) < 200:
                fail_count += 1
                print(f"  [thin {len(md_text)}c] {alias}", flush=True)
                continue
            dest.write_text(md_text, encoding="utf-8")
            ok_count += 1
            print(f"  [ok {len(md_text)}c] {alias}", flush=True)
            time.sleep(0.25)
        except requests.RequestException as exc:
            fail_count += 1
            print(f"  [err] {alias}: {str(exc)[:140]}", flush=True)

    print(f"Web guides complete: ok={ok_count}, failed/skipped={fail_count}", flush=True)


def clean_vtt(vtt_text: str) -> str:
    """Parse VTT captions into deduplicated readable lines."""
    lines: list[str] = []
    seen_recent: list[str] = []
    tag_re = re.compile(r"<[^>]+>")
    ts_re = re.compile(r"^\d{2}:\d{2}:\d{2}\.\d{3}\s+-->")
    for raw in vtt_text.splitlines():
        s = raw.strip()
        if not s or s == "WEBVTT" or s.startswith(("Kind:", "Language:", "NOTE")) or ts_re.match(s):
            continue
        if s.isdigit():
            continue
        s = tag_re.sub("", s)
        s = re.sub(r"\s+", " ", s).strip()
        if not s:
            continue
        if s in seen_recent[-4:]:
            continue
        seen_recent.append(s)
        lines.append(s)
    return "\n".join(lines)


def inspect_playlists() -> dict:
    YT_DIR.mkdir(parents=True, exist_ok=True)
    summary = {}
    for key, url in PLAYLISTS.items():
        if not url.startswith("https://"):
            raise ValueError(f"Refusing non-HTTPS playlist URL for {key}")
        try:
            proc = subprocess.run(
                ["yt-dlp", "--flat-playlist", "--dump-single-json", url],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=45,
            )
        except subprocess.TimeoutExpired:
            print(f"[TIMEOUT] {key}", file=sys.stderr)
            continue
        if proc.returncode != 0:
            print(f"[ERR] {key}: {proc.stderr[:200]}", file=sys.stderr)
            continue
        data = json.loads(proc.stdout)
        entries = [
            {
                "id": e.get("id"),
                "title": e.get("title"),
                "duration": e.get("duration"),
                "url": e.get("url") or f"https://www.youtube.com/watch?v={e.get('id')}",
            }
            for e in (data.get("entries") or [])
            if e.get("id")
        ]
        summary[key] = {
            "playlist_title": data.get("title"),
            "uploader": data.get("uploader") or data.get("channel"),
            "url": url,
            "count": len(entries),
            "entries": entries,
        }
        print(f"{key}: {len(entries)} videos ({data.get('title')})", flush=True)
    out = YT_DIR / "playlists_index.json"
    out.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    return summary


def fetch_one_video(vid: str, alias: str) -> tuple[str, str]:
    if not re.fullmatch(r"[A-Za-z0-9_-]{6,24}", vid):
        raise ValueError(f"Invalid YouTube video id: {vid!r}")
    safe_alias = re.sub(r"[^A-Za-z0-9_.-]+", "_", alias).strip("._") or vid
    YT_VIDEOS_DIR.mkdir(parents=True, exist_ok=True)
    meta_path = (YT_VIDEOS_DIR / f"{safe_alias}__{vid}.json").resolve()
    if not meta_path.is_relative_to(YT_VIDEOS_DIR.resolve()):
        raise ValueError(f"Unsafe target path rejected: {meta_path}")
    if meta_path.exists():
        return safe_alias, "cached"

    for stale in YT_VIDEOS_DIR.glob(f"_tmp_{vid}*"):
        stale.unlink(missing_ok=True)

    url = f"https://www.youtube.com/watch?v={vid}"
    tmp_prefix = YT_VIDEOS_DIR / f"_tmp_{vid}"
    sub_langs = "en,en-US,en-GB"

    def run_ytdlp(write_subs: bool, write_auto: bool) -> subprocess.CompletedProcess | None:
        cmd = [
            "yt-dlp",
            "--skip-download",
            "--write-info-json",
            "--ignore-errors",
            "--no-abort-on-error",
            "--sleep-requests",
            "1.5",
            "--retries",
            "2",
            "--js-runtimes",
            "node",
            "-o",
            str(tmp_prefix),
            url,
        ]
        if write_subs:
            cmd.extend(["--write-subs", "--sub-langs", sub_langs, "--sub-format", "vtt"])
        if write_auto:
            cmd.extend(["--write-auto-subs", "--sub-langs", sub_langs, "--sub-format", "vtt"])
        try:
            return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90)
        except subprocess.TimeoutExpired:
            return None

    info_file = YT_VIDEOS_DIR / f"_tmp_{vid}.info.json"
    proc = run_ytdlp(write_subs=True, write_auto=True)
    if not info_file.exists():
        time.sleep(2.5)
        proc = run_ytdlp(write_subs=True, write_auto=False)
    if not info_file.exists():
        time.sleep(2.0)
        proc = run_ytdlp(write_subs=False, write_auto=False)

    if not info_file.exists():
        err_lines = [ln for ln in ((proc.stderr if proc else "") or "").splitlines() if "ERROR:" in ln or "429" in ln]
        tail = " | ".join(err_lines)[:180] if err_lines else ((proc.stderr if proc else "timeout") or "")[-180:]
        return alias, f"err:{proc.returncode if proc else -1}:{tail}"

    info = json.loads(info_file.read_text(encoding="utf-8", errors="replace"))
    vtt_files = sorted(YT_VIDEOS_DIR.glob(f"_tmp_{vid}*.vtt"))
    chosen_vtt = None
    for vf in vtt_files:
        if ".en" in vf.name:
            chosen_vtt = vf
            break
    if chosen_vtt is None and vtt_files:
        chosen_vtt = vtt_files[0]

    transcript = ""
    sub_lang = ""
    if chosen_vtt is not None:
        sub_lang = chosen_vtt.stem.split(".")[-1]
        transcript = clean_vtt(chosen_vtt.read_text(encoding="utf-8", errors="replace"))
    for vf in vtt_files:
        vf.unlink(missing_ok=True)
    info_file.unlink(missing_ok=True)

    record = {
        "id": vid,
        "alias": alias,
        "title": info.get("title"),
        "channel": info.get("channel") or info.get("uploader"),
        "upload_date": info.get("upload_date"),
        "duration": info.get("duration"),
        "view_count": info.get("view_count"),
        "webpage_url": info.get("webpage_url") or url,
        "description": info.get("description") or "",
        "chapters": info.get("chapters") or [],
        "tags": (info.get("tags") or [])[:20],
        "sub_lang": sub_lang,
        "transcript": transcript,
    }
    meta_path.write_text(json.dumps(record, indent=2, ensure_ascii=False), encoding="utf-8")
    return alias, f"ok(lang={sub_lang or 'none'},chapters={len(record['chapters'])},chars={len(transcript)})"


def fetch_videos(include_playlists: bool = True, max_total: int = 95) -> None:
    targets: dict[str, str] = {vid: alias for vid, alias in CURATED_VIDEO_IDS}
    if include_playlists:
        idx_path = YT_DIR / "playlists_index.json"
        if idx_path.exists():
            idx = json.loads(idx_path.read_text(encoding="utf-8"))
            pl_caps = [
                ("gmtk_boss_keys", 5),
                ("sakurai_game_essence", 5),
                ("sakurai_design_specifics", 5),
                ("designdoc_rpg_mechanics", 5),
                ("timcain_system_design", 5),
            ]
            for pl_key, cap in pl_caps:
                pl = idx.get(pl_key, {})
                added = 0
                for i, e in enumerate(pl.get("entries", []), 1):
                    if added >= cap or len(targets) >= max_total:
                        break
                    vid = e.get("id")
                    if vid and vid not in targets:
                        targets[vid] = f"{pl_key}_{i:02d}"
                        added += 1
    print(f"Fetching {len(targets)} YouTube videos...", flush=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        futs = [pool.submit(fetch_one_video, vid, alias) for vid, alias in targets.items()]
        for fut in as_completed(futs):
            alias, status = fut.result()
            print(f"  [{status}] {alias}", flush=True)


def clone_github_repos() -> None:
    GH_DIR.mkdir(parents=True, exist_ok=True)
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0"}
    for name, url in GITHUB_REPOS.items():
        if not url.startswith("https://"):
            raise ValueError(f"Refusing non-HTTPS repository URL for {name}")
        safe_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", name).strip("._")
        dest = (GH_DIR / safe_name).resolve()
        if not dest.is_relative_to(GH_DIR.resolve()):
            raise ValueError(f"Unsafe repo destination rejected: {dest}")
        if dest.exists():
            print(f"  [cached] {name}", flush=True)
            continue
        print(f"  [cloning] {name}...", flush=True)
        try:
            proc = subprocess.run(
                ["git", "clone", "--depth", "1", "--single-branch", url, str(dest)],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                env=env,
                timeout=120,
            )
            if proc.returncode == 0:
                md_count = sum(1 for p in dest.rglob("*") if p.suffix.lower() in (".md", ".markdown"))
                print(f"  [cloned] {name}: {md_count} md/markdown", flush=True)
            else:
                print(f"  [err] {name}: {proc.stderr.strip()[:160]}", flush=True)
        except subprocess.TimeoutExpired:
            print(f"  [timeout] {name}", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd in ("playlists", "all"):
        inspect_playlists()
    if cmd in ("web", "all"):
        fetch_web_guides()
    if cmd in ("github", "all"):
        clone_github_repos()
    if cmd in ("videos", "all"):
        fetch_videos()
