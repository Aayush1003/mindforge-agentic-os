# Phased Roadmap & Measurable Success Criteria

To follow `AGENTS.md` ("improve this repository in small, measurable steps"), the redesign belongs in four incremental phases—each independently testable and reversible.

---

## Phase 1: Continuity & Deterministic Wiring (Low Risk, High Impact)

- **Scope:**
  - Persist `MissionBoard` to disk atomically alongside `memory.json`.
  - Expose `python -m mindforge eval "<expr>"` wired to `mindforge.math_bridge.evaluate_expression`.
  - Add mission lifecycle commands (`done`, `list`) in `mindforge/cli.py`.
- **Success Criteria:**
  - Missions survive CLI restarts and appear in `python -m mindforge status`.
  - 100% of arithmetic evaluations in `eval` return exact rational fractions without `eval()`/`exec()`.

---

## Phase 2: Provenance-Backed Memory & Epistemic Tagging

- **Scope:**
  - Extend `MemoryStore` records with `confidence`, `epistemic_status`, and `links` (`supports` / `contradicts` / `supersedes`).
  - Upgrade `MemoryStore.search` to score lexical relevance + recency + importance, returning citation IDs.
  - Update `MindForge.ask` and `reflect` to attach cited memory IDs and explicit assumptions.
- **Success Criteria:**
  - Every `ask` / `reflect` output references exact `mem-*` IDs when relevant memory exists.
  - Contradicting entries are surfaced rather than silently concatenated.

---

## Phase 3: Unified Local Canvas & Shareable Artifacts

- **Scope:**
  - Merge `MindForge` memory/mission views into the local HTTP interface (`127.0.0.1`).
  - Add one-click export of a self-contained **Session & Evidence Card** (`.md` / `.html`).
  - Add an interactive **Continual Learning (Task A / Task B Forgetting)** simulation in `universe_lab/`.
- **Success Criteria:**
  - First-time user reaches an interactive Memory + Mission + Simulation experience in under 30 seconds with one command.
  - Exported cards reproduce exact inputs, outputs, and seed parameters cleanly.

---

## Phase 4: Pluggable Reasoning & Co-Op Discovery

- **Scope:**
  - Add an optional `ReasonerBackend` adapter (local LLM or remote API) with offline deterministic fallback.
  - Add JSONL audit traces for every tool invocation and memory lookup.
  - Launch community-contributed **Co-Op Frontier Modules** in `universe_lab/open_problems/`.
- **Success Criteria:**
  - Test suite continues to pass 100% offline with zero external API keys required.
  - Every AI-synthesized claim clearly separates retrieved evidence, computed results, and open conjecture.

---

## Non-Goals (What MindForge Should Explicitly Refuse to Become)

- **Not a black-box cloud wrapper:** Local memory, local inspection, and offline testability always come first.
- **Not an autonomous hype machine:** Never claim unverified breakthroughs, fake proofs, or magical physics.
- **Not a dependency labyrinth:** Keep the core runnable with minimal standard-library-first Python so anyone on any machine can inspect and run it.
