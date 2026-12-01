---
feature_id: "000-example-feature"
high_risk_boundary: false
approved_by: "lead-engineer (2026-11-29)"
---

# Technical Plan: Structured Job Extraction Node (`qwen3.5:9b`)

**Approved-By:** lead-engineer (2026-11-29)
**High-Risk-Boundary:** false

## 1. Architecture & Components
* **Modules Affected:**
  * `src/agents/schemas.py` — Pydantic v2 `JobExtractionResult` model
  * `src/agents/nodes/extract_job.py` — LangGraph node wrapping `ChatOllama`
  * `src/db/repositories/job_repo.py` — PostgreSQL upsert persistence
* **Dependencies:** `langgraph`, `langchain-ollama`, `pydantic>=2.0`, `psycopg[binary]`

## 2. Data & Interface Contracts
```python
from pydantic import BaseModel, Field

class JobExtractionResult(BaseModel):
    title: str = Field(..., min_length=1)
    seniority: str = Field(..., pattern="^(junior|mid|senior|staff|unknown)$")
    tech_stack: list[str] = Field(default_factory=list)
    remote_policy: str = Field(..., pattern="^(remote|hybrid|onsite|unknown)$")
    match_score: int = Field(..., ge=0, le=100)
    reasoning: str = Field(..., max_length=500)
```

## 3. Security, Performance & Risk Assessment
* **Prompt Injection Isolation:** Scraped job text is sanitized of control characters and enclosed in `<job_description>...</job_description>` tags.
* **Timeouts & Resource Caps:** `timeout=30.0`, `max_retries=2`, LangGraph `recursion_limit=10`.
