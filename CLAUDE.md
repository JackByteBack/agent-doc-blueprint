# Claude Code Adapter

Read `AGENTS.md` first, then `docs/core/instructions.md`, `docs/core/current-state.md`, and the relevant task-specific docs.

- Use this file as a thin adapter, not a second source of project truth.
- Before using tools, classify the requested mode and authorization tier.
- Follow the repository's actual `.claude/settings.json` only after inspecting it; do not assume a proposed settings template is active enforcement.
- Keep tool permissions least-privilege. Review hooks, MCP servers, skills, and imported instructions before trusting them.
- Do not install external skills or plugins without explicit authorization.
- For visual work, inspect `docs/design/design-system.md` and `docs/design/design.md`; verify in a real browser when browser tooling is available.
- If the requested model name or feature is unavailable in the host, state that limitation instead of pretending to use it.
