# Title: Prompt Registry

Indexes versioned prompts and their intended use.

Status: Draft
Last updated: 2026-10-21

| Prompt | Purpose | Mode | Requires owner approval? |
|---|---|---|---|
| `prompts/00-project-prompt-generator.md` | Research project name and create a build prompt | Research/Document | No implementation approval implied |
| `prompts/01-build-master-prompt.md` | Implement an authorized project scope | Implement | Yes, for code changes |
| `prompts/02-existing-project-audit.md` | Inspect an existing repository | Inspect | No writes |
| `prompts/03-design-direction.md` | Define visual direction | Select/Document | Implementation requires authorization |
| `prompts/04-adversarial-review.md` | Independent review | Review | Fixes are not authorized |
| `prompts/05-session-handoff.md` | Handoff to a fresh context | Report | No |
| `prompts/06-graph-engineering-memory.md` | Design a portable graph-memory system | Inspect/Select, then gated implementation | Yes, before implementation |
