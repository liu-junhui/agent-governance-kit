# Skill: Black-Box Acceptance Testing

1. Read `specs/<feature-id>/spec.md` and `plan.md` exclusively. **Do not read `src/`**.
2. Write acceptance tests in `tests/acceptance/` or `tests/e2e/`.
3. Tag every test function with `@pytest.mark.req("FR-001")` matching the spec IDs.
4. Run `pytest tests/acceptance` against the unmodified codebase, verify failure, and save tracebacks to `.governance/state/red_test_output.log`.
