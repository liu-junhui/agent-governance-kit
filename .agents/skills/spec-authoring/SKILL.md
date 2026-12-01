# Skill: Spec Authoring (`spec-kit` Standard)

1. Assign sequential feature folder names: `specs/001-<kebab-case-name>/`.
2. Number every functional requirement (`FR-001`, `FR-002`, ...) and write testable **Given / When / Then** scenarios.
3. Explicitly list **Out of Scope** items to prevent agent scope creep.
4. Set `High-Risk-Boundary: true` in `plan.md` whenever a feature modifies authentication, authorization, billing, database migrations, or external state-mutating API calls.
