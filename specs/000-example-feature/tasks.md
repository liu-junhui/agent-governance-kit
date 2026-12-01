# Implementation Tasks: Structured Job Extraction Node (`qwen3.5:9b`)

## Phase 1 — Black-Box Evaluation (`black-box-evaluator`)
- [ ] `T001` Write black-box acceptance tests in `tests/acceptance/test_extract_job.py` covering `FR-001`, `FR-002`, and `FR-003`.
- [ ] `T002` Capture Red-test failure log and lock test hashes via `python scripts/check_gates.py --gate 2 --spec specs/000-example-feature`.

## Phase 2 — Implementation & Unit Tests (`sandboxed-coder`)
- [ ] `T003` Create `JobExtractionResult` in `src/agents/schemas.py` and unit tests in `tests/unit/test_schemas.py`.
- [ ] `T004` Implement `extract_job_node` in `src/agents/nodes/extract_job.py` with retry and timeout handling.
- [ ] `T005` Run `ruff check`, `mypy`, and `python scripts/check_gates.py --gate 3 --spec specs/000-example-feature`.

## Phase 3 — Adversarial Review & Runtime Verification (`parallel-reviewer`)
- [ ] `T006` Execute adversarial diff audit + runtime check and pass `python scripts/check_gates.py --gate 4 --spec specs/000-example-feature`.
