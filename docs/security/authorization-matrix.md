# Title: Authorization Matrix

Defines proposed autonomy boundaries for the agent workflow.

Status: Proposed
Last updated: 2026-10-21

| Tier | Scope | Default | Examples |
|---|---|---|---|
| T0 — Read | Read-only inspection | Allow safe read-only actions | Read source, docs, manifests; list files; inspect tests |
| T1 — Docs | Documentation-only writes | Allow in documentation scope | Edit `docs/`, prompts, project README |
| T2 — Code | Scoped implementation | Requires explicit task authorization | Edit source, add tests, run project checks |
| T3 — Ask first | Material architectural/product/security change | Pause for owner approval | New dependency/service, migration, data-flow, CI/CD, deletion, privacy change |
| T4 — Restricted | High-impact/destructive/production action | Deny by default; written, action-specific approval | Deploy production, change production data/permissions, handle secret values, destructive operation, weaken security |

## Enforcement warning

This document is a policy specification, not a permission boundary by itself. Validate the host's actual permission mechanism and precedence:
- Claude Code: inspect `.claude/settings.json`, hooks, MCP servers, and active plugins.
- OpenCode: inspect the installed version's configuration and permission semantics.
- Hermes: inspect the installed version's instruction discovery and permission semantics.

Do not copy permission rules between hosts. Their precedence and capabilities can differ.

## Approval record

An approval must identify the exact action, scope, environment, data affected, rollback/recovery plan, and expiration or one-time nature. Approval to document a change is not approval to implement it.
