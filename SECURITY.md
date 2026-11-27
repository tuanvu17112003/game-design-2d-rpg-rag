# Security & Offline Execution Guarantees

## 1. Zero-Network Query Runtime
- `game_design_rag.py` runs **100% offline** during CLI queries and stdio MCP sessions.
- SQLite is opened strictly in read-only URI mode (`?mode=ro`) so agent queries cannot mutate the knowledge base.
- ChromaDB telemetry, HuggingFace Hub telemetry, and tokenizer parallelism warnings are explicitly disabled.
- All stdout output in `mcp` mode is reserved exclusively for JSON-RPC 2.0 frames (warnings and Chroma initialization logs are redirected to `stderr`).

## 2. Source Fetcher Safety (`fetch_sources.py`)
- Only `https://` URLs are permitted for web guides, YouTube playlists/videos, and GitHub repositories.
- All local destination paths are canonicalized with `.resolve()` and verified via `.is_relative_to(...)` against their intended `raw_sources/` subdirectory to prevent path traversal.
- Git clones run with `GIT_TERMINAL_PROMPT=0` and shallow `--depth 1 --single-branch` arguments (no `shell=True`).
- YouTube video IDs are strictly validated against `[A-Za-z0-9_-]{6,24}` before invoking `yt-dlp`.
