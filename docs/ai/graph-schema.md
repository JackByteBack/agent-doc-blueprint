# Title: Graph Schema and Validation

Defines the file-based knowledge graph used by Agent Doc Blueprint.

Status: Draft
Last updated: 2026-10-21

## Storage

- File: `memory/graph.json`
- Format: JSON, schema version `1.0`
- Human view: `docs/core/knowledge-graph.md` (generated)

## Node types

project, requirement, evidence, decision, task, component, file, test, risk, question, memory, release.

## Edge types

depends_on, supports, contradicts, implements, verifies, mitigates, blocks, supersedes, informs, derived_from, flows_to, owns.

## Validation

Run `python scaffold.py validate --root .` or `python scaffold.py graph validate --root .`.
EOF
# noop