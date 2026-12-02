# Autonomous AI Software Engineering & Test Governance Kit (Production Enterprise Edition)

A production-hardened governance and verification kit built on the converged open standards of **Anthropic (Claude Code)**, **Google (Antigravity / Jules)**, and **GitHub (`spec-kit` / `AGENTS.md`)**.
---

## 1. Why This Kit Exists (The Production Rationale)

In autonomous multi-agent software engineering, unconstrained coding agents suffer from three catastrophic failure modes:
1. **Spec Drift & Vibe Coding:** Agents invent business rules on the fly without human alignment.
2. **Test Weakening (Reward Hacking):** Agents silently modify failing acceptance tests to make them pass instead of fixing production code.
3. **Context Bloat:** Flooding agent context with massive historical instructions degrades reasoning quality.

**v4 solves these problems** by enforcing a strict **7-Step Closed-Loop Lifecycle** backed by cryptographic test hashing (`.governance/state/test_hashes.json`) and tool-isolation frontmatters (`disallowedTools`).

---

## 2. Repository Architecture

```text
.
├── AGENTS.md                              # Universal root agent rules (<150 lines)
├── CLAUDE.md -> AGENTS.md                 # Symlink/mirror for Anthropic Claude Code
├── GEMINI.md -> AGENTS.md                 # Symlink/mirror for Google Antigravity / Gemini CLI
├── constitution.md                        # Permanent project-wide invariants & stack rules
├── DESIGN.md                              # Google-standard UI/visual design tokens
├── HUMAN_IN_THE_LOOP.md                   # Mandatory human checkpoints & circuit breakers
├── .agents/
│   ├── agents/                            # Isolated subagent definitions (YAML frontmatter)
│   │   ├── architect.md
│   │   ├── black-box-evaluator.md
│   │   ├── sandboxed-coder.md
│   │   ├── parallel-reviewer.md
│   │   └── harness-ratchet.md
│   └── skills/                            # On-demand progressive-disclosure workflows
│       ├── spec-authoring/SKILL.md
│       ├── black-box-testing/SKILL.md
│       └── pr-review-audit/SKILL.md
├── .governance/
│   ├── templates/                         # Canonical GitHub spec-kit & bug templates
│   │   ├── spec.template.md
│   │   ├── plan.template.md
│   │   ├── tasks.template.md
│   │   └── bug-spec.template.md
│   └── state/                             # Git-tracked gate state & cryptographic test hashes
├── specs/
│   └── 000-example-feature/               # Example completed feature folder
│       ├── spec.md
│       ├── plan.md
│       └── tasks.md
└── scripts/
    └── check_gates.py                     # Deterministic Python CLI enforcing Gates 1–4
```

---

## 3. Step-by-Step Guidance: How to Run a Feature in Production

### Step 1: Draft the Feature Specification & Plan (Gate 1)
* **Action:** Create a new feature directory and copy template files:
  ```bash
  mkdir -p specs/001-<feature-name>
  cp .governance/templates/spec.template.md specs/001-<feature-name>/spec.md
  cp .governance/templates/plan.template.md specs/001-<feature-name>/plan.md
  cp .governance/templates/tasks.template.md specs/001-<feature-name>/tasks.md
  ```
* **Execution:** Invoke the `architect` agent or use IDE Plan Mode to fill out:
  * `spec.md` with numbered functional requirements (`FR-001`, `FR-002`) and Given/When/Then criteria.
  * `plan.md` with Pydantic/API contracts and `High-Risk-Boundary: true/false`.
  * `tasks.md` with atomic checkboxes (`T001`, `T002`).
* **Human Checkpoint A:** Review the draft. Change `Approved-By: PENDING` to `Approved-By: <your-name> (<date>)`.
* **Why:** **No-Spec, No-Work.** Prevents agents from writing code without prior human alignment.

### Step 2: Generate Isolated Black-Box Acceptance Tests (Gate 2)
* **Action:** Invoke the `black-box-evaluator` subagent.
* **Execution:** The agent reads *only* `spec.md` and `plan.md` (it is blocked from reading `src/` via `disallowedTools: Read(src/**)`). It writes acceptance tests in `tests/acceptance/` tagged with `@pytest.mark.req("FR-001")`.
* **Red Proof:** Run `pytest tests/acceptance > .governance/state/red_test_output.log`, verifying that the test suite fails as expected prior to any code implementation.
* **Why:** Enforces true black-box testing against requirements rather than implementation details.

### Step 3: Cryptographic Test Locking (Gate 2 Sign-Off)
* **Action:** Run `python scripts/check_gates.py --gate 2 --spec specs/001-<feature-name>`
* **Execution:** The script verifies zero `src/` imports in acceptance tests, 100% `FR-XXX` coverage, and writes SHA-256 hashes of all acceptance test files to `.governance/state/test_hashes.json`.
* **Why:** Creates an immutable test rubric that coding agents cannot weaken.

### Step 4: Sandboxed Incremental Implementation (Gate 3 Execution)
* **Action:** Invoke the `sandboxed-coder` subagent.
* **Execution:** Working strictly through `tasks.md`, the coder implements production code in `src/` and unit tests in `tests/unit/`. It is blocked from editing `tests/acceptance/`.
* **Why:** Protects acceptance tests from reward-hacking while allowing autonomous iteration on unit tests and code.

### Step 5: Deterministic Gate 3 Tamper Check
* **Action:** Run `python scripts/check_gates.py --gate 3`
* **Execution:** Recomputes SHA-256 hashes of `tests/acceptance/` and compares them against `.governance/state/test_hashes.json`. Fails immediately if any test was altered.
* **Why:** Guarantees that passing tests represent genuine implementation success, not test tampering.

### Step 6: Parallel Adversarial Review & Runtime Verification (Gate 4)
* **Action:** Invoke the `parallel-reviewer` subagent in a fresh context window.
* **Execution:** Audits `git diff`, runs Playwright end-to-end tests, and writes structured reports to `.governance/state/review_report.json` and `.governance/state/runtime_report.json`.
* **Why:** Multi-perspective code review catches subtle race conditions, security flaws, and spec drift.

### Step 7: Human Merge Sign-Off
* **Action:** Human engineer reviews review reports and merges PR.
* **Why:** Human-in-the-loop accountability for final production deployment.

---

## 4. Building LLM Agent Applications with This Kit

When your feature involves building an **AI Agent Application** (e.g., ReAct loops, RAG search, tool calling), you use the exact same feature triad (`spec.md`, `plan.md`, `tasks.md`), and complete **Section 4 of `plan.md`** covering:

1. **Deterministic State Graphs:** Model agent execution flows as directed graphs (e.g., LangGraph) with explicit fallback edges—never open-ended `while(true)` loops.
2. **Tiered Memory Management:**
   * *Tier 1 (Working Memory / Hot):* Active scratchpad and current turn (<8k tokens).
   * *Tier 2 (Episodic Memory / Warm):* Session checkpointer (PostgreSQL/Redis).
   * *Tier 3 (Semantic Memory / Cold):* RAG vector search (pgvector).
3. **Pydantic Tool Validation & Circuit Breakers:** Validate all tool arguments strictly via Pydantic schemas, and enforce a 3-strike circuit breaker on tool errors.

