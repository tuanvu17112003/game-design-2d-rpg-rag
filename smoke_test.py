#!/usr/bin/env python3
"""End-to-end verification tests for Game Design & 2D Top-Down RPG Hybrid RAG CLI & stdio MCP server."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
RAG_SCRIPT = ROOT / "game_design_rag.py"
PYTHON = sys.executable


def run_cli(*args: str) -> dict[str, Any]:
    """Run game_design_rag CLI subcommand and parse JSON output."""
    proc = subprocess.run(
        [PYTHON, "-B", str(RAG_SCRIPT), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return json.loads(proc.stdout)


def send_lsp(proc: subprocess.Popen[bytes], payload: dict[str, Any]) -> None:
    """Send Content-Length framed JSON-RPC message."""
    raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    proc.stdin.write(f"Content-Length: {len(raw)}\r\n\r\n".encode("ascii") + raw)
    proc.stdin.flush()


def recv_lsp(proc: subprocess.Popen[bytes]) -> dict[str, Any]:
    """Read Content-Length framed JSON-RPC message verifying zero stray stdout noise."""
    length = None
    while True:
        line = proc.stdout.readline()
        assert line, "Unexpected EOF waiting for MCP header"
        stripped = line.strip()
        if not stripped:
            if length is not None:
                break
            continue
        assert stripped.lower().startswith(b"content-length:"), f"Stray non-LSP line on stdout: {stripped!r}"
        length = int(stripped.split(b":", 1)[1].strip())
    body = proc.stdout.read(length)
    return json.loads(body.decode("utf-8"))


def main() -> None:
    print("1. Checking CLI stats & topic balance...")
    stats = run_cli("stats")
    doc_count = int(stats["meta"]["doc_count"])
    chunk_count = int(stats["meta"]["chunk_count"])
    pitfall_count = int(stats["meta"]["pitfall_count"])
    vec_count = int(stats["vector_count"])
    tier_counts = stats["tier_counts"]
    topic_counts = stats["topic_counts"]
    assert doc_count >= 19, f"Expected >=19 docs, got {doc_count}"
    assert tier_counts.get("curated", 0) >= 19, f"Expected >=19 curated docs: {tier_counts}"
    assert chunk_count == vec_count and chunk_count >= 60, f"SQLite chunks ({chunk_count}) != Chroma vectors ({vec_count})"
    assert pitfall_count >= 82, f"Expected >=82 pitfalls, got {pitfall_count}"
    assert topic_counts.get("templates-and-blueprints", 0) >= 1, f"templates-and-blueprints underpopulated: {topic_counts}"
    assert topic_counts.get("map-and-tileset-design", 0) >= 1, f"map-and-tileset-design underpopulated: {topic_counts}"
    assert topic_counts.get("asset-and-modular-kits", 0) >= 1, f"asset-and-modular-kits underpopulated: {topic_counts}"
    assert topic_counts.get("procedural-generation", 0) >= 1, f"procedural-generation underpopulated: {topic_counts}"
    assert topic_counts.get("puzzle-and-ai-design", 0) >= 2, f"puzzle-and-ai-design underpopulated: {topic_counts}"
    if (ROOT / "raw_sources").exists():
        assert doc_count >= 170, f"Expected >=170 docs with raw_sources, got {doc_count}"
        for expected_tier in ("curated", "web_guide", "github_source", "youtube_episode"):
            assert tier_counts.get(expected_tier, 0) > 0, f"Expected tier '{expected_tier}' populated: {tier_counts}"
        assert topic_counts.get("level-design", 0) >= 15, f"level-design underpopulated: {topic_counts}"
        assert topic_counts.get("map-and-tileset-design", 0) >= 5, f"map-and-tileset-design underpopulated: {topic_counts}"
        assert topic_counts.get("asset-and-modular-kits", 0) >= 2, f"asset-and-modular-kits underpopulated: {topic_counts}"
        assert topic_counts.get("procedural-generation", 0) >= 4, f"procedural-generation underpopulated: {topic_counts}"
        assert topic_counts.get("puzzle-and-ai-design", 0) >= 4, f"puzzle-and-ai-design underpopulated: {topic_counts}"
    print(f"   OK: {doc_count} docs {tier_counts}, {chunk_count} chunks/vectors, {pitfall_count} pitfalls")
    print(f"   OK topics: {topic_counts}")

    print("2. Checking English & Vietnamese Hybrid Search...")
    for q in (
        "spatial metrics corridor width dungeon boss keys lock graph",
        "cach can bang sat thuong giap hyperbolic trong game rpg top-down",
        "dual grid tileset ldtk tiled 7 layer map assembly tardis",
        "asset manifest modular kit ppu mixels affordances",
        "sinh map ngau nhien cyclic dungeon generation flood fill",
        "enemy ai attack token ring puzzle sokoban reset camera confiner",
        "mau thiet ke blueprint manifest quest state machine",
    ):
        res = run_cli("search", q, "--limit", "4")
        assert res["result_count"] >= 2, f"Too few hits for {q}"
        print(f"   OK '{q[:46]}...' -> top={res['results'][0]['doc_id']} (score={res['results'][0]['score']})")

    print("3. Checking Pitfalls Lookup...")
    for pq in ("subtractive armor", "dump stat", "hitstop", "griditis", "mixel", "sokoban", "attack token", "camera"):
        pres = run_cli("pitfalls", pq, "--limit", "3")
        assert pres["matched_count"] >= 1, f"No pitfall match for {pq}"
        print(f"   OK pitfall '{pq}' -> #{pres['pitfalls'][0]['id']}: {pres['pitfalls'][0]['symptom'][:60]}")

    print("4. Checking Lesson Read & Section Filter...")
    read_res = run_cli("read", "tileset-architecture-autotiling-and-2d-map-assembly", "--section", "Dual-Grid")
    assert "content" in read_res and "Dual-Grid" in read_res["content"], "Expected Dual-Grid section inside tileset guide"
    print(f"   OK tileset section read -> {read_res['returned_chars']} chars")
    tmpl_res = run_cli("read", "ai-agent-game-design-templates-and-blueprints", "--section", "Biome")
    assert "content" in tmpl_res and "Asset_ID" in tmpl_res["content"], "Expected Biome Asset Spec Table inside templates"
    print(f"   OK blueprint section read -> {tmpl_res['returned_chars']} chars")

    print("5. Checking Strict Stdio MCP JSON-RPC 2.0 Session...")
    proc = subprocess.Popen(
        [PYTHON, "-B", str(RAG_SCRIPT), "mcp"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    try:
        send_lsp(proc, {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18"}})
        init_resp = recv_lsp(proc)
        assert init_resp["result"]["protocolVersion"] == "2025-06-18"
        assert init_resp["result"]["serverInfo"]["name"] == "game-design-lessons"

        send_lsp(proc, {"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}})
        send_lsp(proc, {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
        tools_resp = recv_lsp(proc)
        tool_names = [t["name"] for t in tools_resp["result"]["tools"]]
        assert tool_names == [
            "search_game_design_lessons",
            "read_game_design_lesson",
            "get_game_design_pitfalls",
            "list_game_design_topics_and_courses",
        ], f"Unexpected tools: {tool_names}"

        calls = [
            (3, "list_game_design_topics_and_courses", {"tier": "curated"}),
            (4, "get_game_design_pitfalls", {"symptom_or_topic": "tileset o luoi va do cao vach da", "limit": 3}),
            (5, "search_game_design_lessons", {"query": "thiet ke bo kit asset va tileset 2d top-down", "limit": 3}),
            (6, "read_game_design_lesson", {"doc_id": "asset-planning-modular-kits-and-production-bible", "limit": 1200}),
        ]
        for cid, tname, targs in calls:
            send_lsp(proc, {"jsonrpc": "2.0", "id": cid, "method": "tools/call", "params": {"name": tname, "arguments": targs}})
            cresp = recv_lsp(proc)
            assert not cresp["result"].get("isError", False), f"Tool {tname} failed: {cresp}"
            txt = cresp["result"]["content"][0]["text"]
            parsed = json.loads(txt)
            assert parsed, f"Empty tool output for {tname}"
            print(f"   OK MCP tool `{tname}` -> {len(txt)} chars JSON")

        send_lsp(proc, {"jsonrpc": "2.0", "id": 7, "method": "shutdown", "params": {}})
        recv_lsp(proc)
    finally:
        proc.stdin.close()
        stderr_tail = proc.stderr.read().decode("utf-8", errors="replace").strip()
        rc = proc.wait(timeout=15)
        assert rc == 0, f"MCP process exited non-zero ({rc}); stderr={stderr_tail}"
        print(f"   MCP exited cleanly (rc=0; stderr len={len(stderr_tail)})")

    print("\nALL SMOKE TESTS PASSED SUCCESSFULLY.")


if __name__ == "__main__":
    main()
