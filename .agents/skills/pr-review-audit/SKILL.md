# Skill: PR Review & Runtime Audit

1. Execute in a fresh context window. Inspect `git diff` against `specs/<feature-id>/spec.md` and `constitution.md`.
2. Check for security vulnerabilities, race conditions, and spec drift.
3. Run test suites and verify runtime behavior via Playwright.
4. Write structured JSON reports to `.governance/state/review_report.json` and `.governance/state/runtime_report.json`.
