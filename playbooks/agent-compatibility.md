# Agent Compatibility Playbook

## Shared truth
Use `AGENTS.md`, `docs/`, `memory/`, and the selection/evidence logs as the portable source of project context. Agent-native files should be thin adapters.

## Claude Code
Use `CLAUDE.md` as an adapter and inspect actual settings, hooks, plugins, MCP servers, and permission behavior. Do not assume the adapter enforces permissions by itself.

## OpenCode
Use `AGENTS.md` plus supported configuration for the installed version. Inspect permission precedence and schema before relying on config. Do not assume Claude Code rule ordering applies.

## Hermes
Use `.hermes.md` only after verifying the installed version's discovery behavior. Keep shared memory in files and do not assume native memory is automatically synchronized.

## Portability test
For each adapter, verify:
- The agent discovers the expected file.
- It can read the relevant project docs.
- It understands mode and authorization boundaries.
- It does not duplicate full instructions across files.
- Its permission controls behave as intended.
- It can update shared memory and current state.

If a behavior has not been verified for the installed version, label it Open.
