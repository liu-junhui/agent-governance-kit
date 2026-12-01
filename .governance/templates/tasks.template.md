# Implementation Tasks: <Feature Title>

> Dependency-ordered atomic checklist. Black-box tests (`T001–T002`) must be locked at Gate 2 before implementation tasks (`T003+`) begin.

## Phase 1 — Black-Box Evaluation (`black-box-evaluator`)
- [ ] `T001` Write black-box acceptance tests in `tests/acceptance/test_<feature>.py` covering `FR-001`..`FR-NNN`.
- [ ] `T002` Capture Red-test failure log and lock test hashes via `python scripts/check_gates.py --gate 2`.

## Phase 2 — Implementation & Unit Tests (`sandboxed-coder`)
- [ ] `T003` Define Pydantic/DB models in `src/` and add unit tests in `tests/unit/`.
- [ ] `T004` Implement core workflow logic in `src/` and verify all acceptance tests pass.
- [ ] `T005` Run `ruff check`, `mypy`, and `python scripts/check_gates.py --gate 3`.

## Phase 3 — Adversarial Review & Runtime Verification (`parallel-reviewer`)
- [ ] `T006` Execute adversarial diff audit + Playwright verification and pass `python scripts/check_gates.py --gate 4`.
