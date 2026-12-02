# Agentic Application Architecture Extension

> **Purpose:** Extending the core `agent-governance-kit` governance framework to build production-grade **LLM Agent Applications** (e.g., AI customer service agents, autonomous researchers, RAG assistants, coding copilots).
> **Target Audience:** Human Architects, Software Engineers, and AI Subagents (`architect`, `sandboxed-coder`).

---

## 1. How Humans & Agents Use This Extension Together

When building an LLM-powered agent app, human engineers and AI agents collaborate using a three-tier design workflow:

1. **Human Architect Defines System Invariants:** 
   * The human defines memory retention policies, cost/token budgets, and high-risk tool boundaries in `constitution.md` and the agent app spec.
2. **AI Architect Drafts the State Graph & Memory Tiering (`agent-app-spec.template.md`):**
   * The `architect` agent designs the ReAct/state machine control flow, specifies Pydantic tool schemas, and maps out Working, Episodic, and Semantic memory layers.
3. **Sandboxed Coder Implements the Runtime Harness:**
   * Following `tasks.md`, the `sandboxed-coder` builds the agent loop, checkpointer persistence, and error-reflection feedback loops, ensuring every tool call is validated via Pydantic.

---

## 2. Core Architectural Pillars for Agent Apps

### Pillar A: Context Economy & Token Budgeting
* **Strict Token Limits:** Set max context windows per turn (e.g., <8,000 tokens for active working memory).
* **Compaction Nodes:** Implement automatic summarization nodes in your state graph when history exceeds threshold.
* **Semantic Tool Routing:** Inject only relevant tool definitions rather than dumping all available tools into every prompt.

### Pillar B: Tiered Memory Management
* **Tier 1 (Working Memory / Hot):** Current user turn, active scratchpad, immediate tool outputs.
* **Tier 2 (Episodic Memory / Warm):** Session conversation history stored in a PostgreSQL/Redis checkpointer.
* **Tier 3 (Semantic Memory / Cold):** Vector database (pgvector / Pinecone) for retrieval-augmented generation (RAG).

### Pillar C: Runtime Harness & Self-Correction
* **Deterministic State Graphs:** No open-ended `while(true)` loops. Use directed graphs with explicit fallback edges.
* **Error Reflection:** Catch tool exceptions (syntax errors, API timeouts) and inject them back into the agent context with a 3-strike circuit breaker.
* **Tool Interception & Sandboxing:** Intercept every LLM tool call with Pydantic schema validation and human-in-the-loop approval for destructive operations.

---

## 3. Step-by-Step Usage Guide for a New Agent App

1. **Initialize Feature Spec:**
   ```bash
   mkdir -p specs/001-agent-feature
   cp .governance/templates/agent-app-spec.template.md specs/001-agent-feature/agent-spec.md
   ```
2. **Complete the Agent Spec:** Define state nodes, memory tiers, and tool schemas. Get human sign-off (`Approved-By: <name>`).
3. **Generate Acceptance Tests:** Use `black-box-evaluator` to write acceptance tests covering agent intent and tool behaviors.
4. **Implement Harness:** Follow `tasks.md` to build the agent loop using the reference harness (`examples/agent_harness_reference.py`).
