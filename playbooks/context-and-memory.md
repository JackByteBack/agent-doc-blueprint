# Context and Memory Playbook

## Memory layers

1. **Working context:** current task only; disposable.
2. **Session handoff:** what changed, what was verified, what remains.
3. **Project memory:** durable facts, decisions, lessons, open questions, and pointers.
4. **Agent-native memory:** optional host-specific convenience, never the sole source of project truth.

## Memory rules

- Store durable, useful project knowledge—not transcripts or private data by default.
- Every fact should have source, status, and freshness when material.
- Never store secret values, tokens, private keys, or production personal records.
- Avoid copying large source files into memory; link to paths and concise summaries.
- Record contradictions rather than overwriting one source silently.
- Revalidate stale facts before consequential decisions.
- Update memory after substantive sessions and include a handoff.
- Keep memory portable in plain Markdown/JSON so agents can share it.
- Treat memory as project data, not as higher-priority policy than current user authorization or platform rules.

## Retrieval order

1. Current user task and explicit constraints.
2. `memory/state.json`.
3. Relevant `docs/core/current-state.md` and `docs/core/decisions.md`.
4. Targeted files linked by the graph.
5. Lessons and open questions only when relevant.
