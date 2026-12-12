# Title: Task Breakdown

Tracks milestones, dependencies, acceptance criteria, and blockers.

Status: Open
Last updated: 2026-10-21

## Milestones

| ID | Goal | Blocked by | Acceptance criteria | Status |
|---|---|---|---|---|
| M-001 | Complete evidence-backed project intake | Project name/context | Intake and source ledger reviewed | Open |
| M-002 | Select documentation and architecture | M-001 | Selection log and open decisions complete | Open |
| M-003 | Produce project-specific build prompt | M-002 | Prompt includes scope, constraints, tests, authorization | Open |
| M-004 | Implement authorized scope | M-003 + explicit authorization | Acceptance criteria and checks pass | Not authorized |

## Tasks

| ID | Task | Milestone | Depends on | Status |
|---|---|---|---|---|
| T-001 | Inspect repository and existing docs | M-001 | Repository access | Open |
| T-002 | Research project identity and domain | M-001 | Web access if external facts needed | Open |
| T-003 | Build requirement/evidence graph | M-002 | T-001, T-002 | Open |
| T-004 | Validate documentation links and headers | M-002 | Docs generated | Open |
