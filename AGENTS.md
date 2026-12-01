# AGENTS.md — Repository Governance & Engineering Rules

> Universal instructions for all AI coding agents (OpenCode, Cursor, Claude Code, Antigravity). Keep this file concise (<150 lines) and static across tasks.

## 1. Build, Lint & Test Commands
* **Install dependencies:** `uv sync` (or `pip install -e ".[dev]"`)
* **Run white-box unit tests:** `pytest tests/unit -v`
* **Run black-box acceptance tests:** `pytest tests/acceptance -v`
* **Run Playwright E2E tests:** `pytest tests/e2e -v`
* **Typecheck & Lint:** `ruff check . && mypy src`
* **Run Governance Gates:** `python scripts/check_gates.py --gate <1|2|3|4> --spec specs/<feature-id>`

## 2. Repository Boundaries & Architecture
* `src/` — Production application code (FastAPI, LangGraph, Postgres/pgvector, Next.js).
* `tests/unit/` — White-box unit tests authored and maintained by the Coding Agent.
* `tests/acceptance/` — **IMMUTABLE** black-box requirement tests authored by the Black-Box Evaluator Agent.
* `tests/e2e/` — **IMMUTABLE** browser/runtime tests authored by the Black-Box Evaluator Agent.
* `specs/<feature-id>/` — Per-feature `spec.md`, `plan.md`, and `tasks.md` contracts.
* `.governance/` — Templates and SHA-256 test integrity state.

## 3. Hard Stop-Work Rules (Non-Negotiable)
1. **No-Spec, No-Work (Gate 1):** Before creating or editing any file in `src/` or `tests/`, verify that `specs/<feature-id>/spec.md`, `plan.md`, and `tasks.md` exist, contain zero `TBD`/`TODO` markers, and have a valid `Approved-By:` human signature. If missing, **STOP immediately** and ask the human to complete/approve them.
2. **Strict Black-Box Isolation (Gate 2):** When acting as `black-box-evaluator`, **NEVER** read, import, or inspect `src/`. Write tests strictly from `spec.md`, `plan.md`, and `DESIGN.md`. Tag every acceptance test with `@pytest.mark.req("FR-XXX")`.
3. **Immutable Acceptance Tests (Gate 3):** When acting as `sandboxed-coder`, **NEVER** edit, delete, or weaken files in `tests/acceptance/`, `tests/e2e/`, or `.governance/state/test_hashes.json`. If a black-box test fails, fix `src/`—or halt and escalate if `spec.md` has a contradiction.
4. **3-Strike Circuit Breaker:** If you fail 3 consecutive attempts to pass a test or resolve a bug, **STOP immediately**, log the blocker, and escalate to a human engineer.
5. **No Self-Merge:** AI agents may open Pull Requests and run verification loops, but **NEVER** merge into `main`.

## 4. Deeper Context & Playbooks
* Permanent project invariants: `constitution.md`
* Visual & UI token standards: `DESIGN.md`
* Human intervention checkpoints: `HUMAN_IN_THE_LOOP.md`
* Role definitions & tool permissions: `.agents/agents/*.md`
* Workflow playbooks: `.agents/skills/*/SKILL.md`
