# Everything I Would Change as an AI

If I were redesigning `mindforge-agentic-os` from the inside out—keeping its calm, local-first, zero-bloat ethos (`AGENTS.md`)—here is every layer I would upgrade and why.

---

## 1. Memory Layer (`mindforge/memory.py`)

### Current State
- `MemoryStore` stores flat JSON records (`id`, `title`, `type`, `text`, `tags`, `source`, `importance`, `created_at`).
- Retrieval uses lowercase substring and token-overlap matching.
- No deduplication, contradiction handling, forgetting/archival curve, or linking between memories.

### What I Want to See
1. **Hybrid Retrieval:** Combine exact lexical/BM25 scoring with optional local vector embeddings (pluggable, zero mandatory cloud dependency) and recency/importance weighting.
2. **Typed Knowledge Graph Edges:** Allow memories to link (`supports`, `contradicts`, `supersedes`, `derived_from`) so MindForge understands *why* a belief changed over time rather than returning stale notes.
3. **Provenance & Confidence Fields:** Track `confidence` (`0.0–1.0`), `epistemic_status` (`observed`, `inferred`, `verified`), and `last_verified_at`.
4. **Memory Consolidation Pass:** Periodic compaction that merges duplicate notes, surfaces unresolved contradictions, and promotes recurring patterns into long-term principles.

---

## 2. Reasoning Engine (`mindforge/engine.py`)

### Current State
- `MindForge.ask`, `plan`, and `reflect` assemble fixed template strings via keyword checks (`"plan"`, `"research"`, `"python"`, etc.).
- `math_bridge.py` (`evaluate_expression`) exists as a safe exact-arithmetic evaluator, but `engine.py` and `cli.py` do not invoke it yet.

### What I Want to See
1. **Pluggable Reasoner Backend:** Define a clean `ReasonerBackend` interface supporting local models (Ollama / llama.cpp), API models, and a deterministic offline fallback so tests remain 100% reproducible without network calls.
2. **Mandatory Tool-Use Routing for Deterministic Claims:** Whenever a prompt asks for arithmetic, physics scaling, or data checks, route through `mindforge.math_bridge` or `universe_lab` modules and attach the exact tool trace to the response.
3. **Structured Output + Citations:** Every answer cites the exact `mem-*` IDs and tool outputs it relied on, plus an explicit **"What I Do Not Know / Assumptions"** section.

---

## 3. Mission Continuity (`mindforge/mission.py`)

### Current State
- `MissionBoard` stores missions only in `self._missions` in RAM; all plans vanish when the CLI process exits, so `python -m mindforge status` always starts with zero missions.

### What I Want to See
1. **Atomic Disk Persistence:** Persist missions alongside `memory.json` (e.g., `missions.json` using the same atomic `tempfile` + `os.replace` pattern already used in `MemoryStore._write`).
2. **Actionable Lifecycle States:** Support `proposed -> active -> blocked -> verified -> done` transitions with timestamps and completion evidence.
3. **Post-Mission Reflection Hook:** Automatically summarize what worked, what failed, and which memory records should be updated when a mission closes.

---

## 4. CLI & Unified Local Web Canvas (`mindforge/cli.py`, `universe_lab/web.py`)

### Current State
- `cli.py` exposes `ask`, `remember`, `plan`, `reflect`, `status`, `physics`, `ramanujan`.
- `universe_lab/web.py` runs an HTTP server (`127.0.0.1:8765`) for bounded experiments and the rover game, separate from `MindForge` memory and missions.

### What I Want to See
1. **Unified Entrypoint:** Add `eval` (wired to `math_bridge.evaluate_expression`), `missions` (list/complete/update), and `serve` (launching the unified MindForge + Universe Lab web UI).
2. **Interactive Cognitive Dashboard:** One local web app combining:
   - Memory Explorer & Graph View
   - Mission Board with live progress
   - Sandbox Lab (Chaos, Orbits, Rover, Continual Learning, Complexity Demos)
   - Session Replay & Markdown/HTML Export
3. **Strict Input & Origin Hardening:** Keep binding to `127.0.0.1` by default, validate all JSON/query inputs with `math.isfinite` and size caps, and avoid unsafe `eval` or arbitrary file execution.

---

## 5. Verification, Safety & Observability (`tests/`, `AGENTS.md`)

### What I Want to See
1. **Invariant & Regression Suites:** Keep fast offline unit tests (`pytest`) covering persistence, API bounds, epistemic tags, and zero-network deterministic runs.
2. **Structured Trace Logs:** Write inspectable local trace logs (JSONL) for every tool call and memory retrieval so a human can audit *how* MindForge reached any conclusion.
3. **Explicit Non-Claims Policy:** Enforce across docs and UI that simulations illustrate models—not physical proof or solved Millennium problems.
