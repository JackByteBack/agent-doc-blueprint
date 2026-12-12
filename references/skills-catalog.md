# External Agent Skills Catalog

Tracks the five repositories requested by the project owner. This is an integration register, not an installation instruction.

## Adoption policy

1. Inspect the exact repository and its current default branch.
2. Read the skill instructions, license, install scripts, hooks, dependencies, network access, shell commands, file writes, and permission needs.
3. Run a source/security review and determine whether the skill is relevant.
4. Pin an immutable commit or release when adopting it.
5. Record owner approval in `docs/core/decisions.md`.
6. Install into an isolated project-local location first where practical.
7. Test with a harmless task and inspect all resulting file changes.
8. Do not bulk-install or stack overlapping skills/plugins without understanding duplication and permission conflicts.
9. Recheck license and upstream state at adoption time; repository summaries can change.

## Requested repositories

| Repository | Intended use to evaluate | Compatibility / caution | URL |
|---|---|---|---|
| juliobsz/skills | High-quality website generation and creative direction | README describes a skill distributed for several coding agents; inspect current skill instructions, telemetry and commands before use | https://github.com/juliobsz/skills |
| Jakeschincariol/arena-skill | Competing strategies and rubric-based evaluation | README says it uses Claude Code's Agent tool and writes under `.arena/`; do not assume it works unchanged in OpenCode/Hermes | https://github.com/Jakeschincariol/arena-skill |
| addyosmani/agent-skills | Portable Markdown skill workflows | README says Markdown instructions can be used by agents that accept them; install only selected skills and avoid copying repository-maintainer root instructions | https://github.com/addyosmani/agent-skills |
| affaan-m/ECC | Engineering harness with skills, memory, security and adapters | Large ecosystem with scripts, hooks and adapters; inspect official upstream, support matrix, version, install method, and avoid stacking multiple installation flows | https://github.com/affaan-m/ECC |
| Jakeschincariol/replica-skill | Multi-stage site reconnaissance, design, implementation, testing and launch | Review the full workflow, scripts, external service assumptions, and license before adopting; avoid copying protected designs/assets | https://github.com/Jakeschincariol/replica-skill |

## Research snapshot (2026-10-21)

Initial web lookup found repository documentation indicating:
- `juliobsz/skills` describes an award-caliber website skill and lists broad agent support.
- `arena-skill` describes a tournament workflow and notes Claude Code Agent-tool requirements.
- `agent-skills` describes Markdown-based workflows with triggers, verification, anti-patterns, and exit criteria.
- `ECC` describes a broad engineering system with skills, memory, hooks, rules, and security scanning.
- `replica-skill` lists distinct reconnaissance, architecture, design, build, backend, test, diff, brand, and launch stages.

This summary is not a full security audit. Verify current source and license at adoption time. Do not vendor or copy code from these repositories into this starter kit without separately reviewing license terms and preserving required notices.
