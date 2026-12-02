# Project Constitution (Permanent Invariants)

## 1. Core Stack & Architecture
* **Language & Runtime:** Python 3.11+ / Node.js 20+ strictly typed.
* **Architecture:** Modular domain-driven architecture with clean separation between interface, service, and data layers.
* **Immutability:** Core data structures and state definitions must be immutable or frozen (e.g., Pydantic `frozen=True` or Python `dataclasses(frozen=True)`).

## 2. Security & Data Privacy Invariants
* **Zero Secrets in Code:** API keys, database credentials, and signing secrets must be loaded exclusively via environment variables (`pydantic-settings` or `.env`).
* **Boundary Validation:** Every external input (HTTP request, CLI argument, LLM prompt injection surface) must be validated via strict schema validation (`Pydantic` or `Zod`) before processing.
* **Least Privilege:** Subagents and runtime tools operate under strict tool permissions (no broad file writes or unauthorized system access).

## 3. AI Agent & LLM Invariants (When Applicable)
* **Deterministic State Graphs:** Agent application control flows must be modeled as directed state graphs with explicit fallback edges—never open-ended `while(true)` loops.
* **Tiered Memory Separation:** Strict separation between Working Memory (Hot, <8k tokens), Episodic Memory (Session checkpointer), and Semantic Memory (RAG vector DB).
* **Mandatory Tool Validation:** All LLM tool arguments must be validated via strict Pydantic schemas (`strict=True`) before execution.
* **3-Strike Circuit Breaker:** Agent runtimes must halt and escalate after 3 consecutive tool/test failures.

## 4. Testing & Quality Gates
* **Test-Driven Acceptance:** Acceptance tests must be written, locked, and verified as failing (Red) before production code is written.
* **Test Integrity:** Acceptance and E2E test suites are cryptographically locked via SHA-256 hashes (`.governance/state/test_hashes.json`). Tampering is strictly blocked.
* **Type Safety:** Zero type errors (`mypy --strict` or `tsc --noEmit`). Zero linter warnings (`ruff check`).
