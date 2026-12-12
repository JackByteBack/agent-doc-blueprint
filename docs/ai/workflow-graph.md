# Title: Workflow Graph

Defines the project workflow graph and quality gates.

Status: Proposed
Last updated: 2026-10-21

```mermaid
flowchart TD
    Intake[Project intake] --> Research[Research and evidence]
    Research --> Select[Document and task selection]
    Select --> Plan[Architecture and acceptance criteria]
    Plan --> Gate{Implementation authorized?}
    Gate -- No --> Docs[Document proposal and open items]
    Gate -- Yes --> Loop[Bounded implementation loop]
    Loop --> Verify[Tests and review]
    Verify --> Memory[Update docs and shared memory]
    Memory --> Handoff[Report and handoff]
```

The graph describes the proposed workflow, not a guarantee that every agent host enforces it.
