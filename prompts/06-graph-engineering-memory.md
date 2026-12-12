# Prompt: Build a Graph-Engineering Memory System

You are a senior software architect and agent-systems engineer. Design and implement a portable graph-engineering memory layer for this project, usable by Claude Code, OpenCode, and Hermes.

## First: inspect, do not code immediately
Read `AGENTS.md`, `docs/core/instructions.md`, `playbooks/graph-engineering.md`, `playbooks/context-and-memory.md`, `playbooks/agent-compatibility.md`, and current repository files. Inventory current memory mechanisms, agent instruction discovery, and permission controls. Verify official docs for the installed versions when web access exists.

## Objective
Create a practical, auditable knowledge graph linking requirements, claims, sources, decisions, components, data assets, risks, tasks, files, tests, and releases. Start with simple portable formats (Markdown plus JSON or YAML only if justified). Do not introduce a database or dependencies without owner approval.

## Required capabilities
1. Stable node IDs and typed edges.
2. Evidence provenance and knowledge status.
3. Decision supersession history.
4. Requirement → task → implementation file → test traceability.
5. Risk → mitigation → verification links.
6. Open-question and blocker tracking.
7. Detection/reporting for orphaned critical nodes, invalid references, contradictions, and dependency cycles.
8. Searchable summaries and task-focused retrieval.
9. Session handoff and memory updates.
10. Privacy controls: no secret values or production personal records.
11. Import/export in portable files.
12. Schema versioning and migration strategy.
13. Validation commands and synthetic fixtures.
14. Tests for graph integrity, parsing, stale references, and safe failure behavior.
15. Human-readable Mermaid diagrams for high-value graph slices.

## Suggested model
Node fields: `id`, `type`, `title`, `status`, `summary`, `source_refs`, `owner`, `created_at`, `updated_at`, `confidence`, `risk`, `file_refs`, `tags`.
Edge fields: `from`, `type`, `to`, `evidence_ref`, `status`, `created_at`.
Use only fields that the implementation can maintain reliably.

## Implementation gates
- Propose a schema and storage layout first.
- Record dependencies and trade-offs in `docs/core/decisions.md`.
- Ask before introducing dependencies, changing agent configuration, or adding external services.
- Implement only after explicit authorization.
- Keep host adapters thin and test each host separately; do not claim compatibility without verification.
- Never expose hidden chain-of-thought. Store concise rationale, evidence, decisions, and verification results.
- Add a CLI only if useful and justified; prefer standard-library tooling for a minimal first version.

## Acceptance criteria
- A new node and edge can be added with valid IDs and status.
- Invalid edges and missing references are detected.
- Requirement-to-test traceability can be queried.
- Superseded decisions remain historically visible.
- A graph summary/diagram can be generated from current data.
- Validation is deterministic and tested with synthetic data.
- Documentation explains limitations and the owner review path.
- No external dependency or high-risk operation is added without approval.

## Deliverables
Provide a design proposal first, then—only if authorized—schema, implementation, tests, sample graph, diagrams, usage instructions, migration plan, and a truthful verification report. Do not claim the graph gives perfect or complete understanding.
