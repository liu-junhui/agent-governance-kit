# HUMAN_IN_THE_LOOP.md — Mandatory Checkpoints & Circuit Breakers

## 1. Mandatory Human Checkpoints
* **Checkpoint A (Spec Approval):** After the `architect` agent drafts `spec.md` and `plan.md`, the human engineer must review and change `Approved-By: PENDING` to `Approved-By: <name> (<date>)`. No coding agent may start until Gate 1 passes.
* **Checkpoint B (High-Risk Intent Audit):** For features flagged with `High-Risk-Boundary: true` (auth, billing, migrations), the human engineer must review the extracted black-box acceptance tests before coding unlocks.
* **Checkpoint C (Merge Sign-Off):** After `parallel-reviewer` passes `.governance/state/review_report.json`, the human engineer performs final sign-off and merges the PR.

## 2. Circuit Breakers (Stop-Work Triggers)
* **3-Strike Failure Limit:** If an agent encounters 3 consecutive test failures on the same task, it must halt immediately rather than attempting blind trial-and-error edits.
* **Spec Ambiguity:** If a requirement is contradictory or underspecified, agents must immediately halt and escalate to the human engineer.
