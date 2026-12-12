# Agent Doc Blueprint — Universal Agent Engineering Kit

A reusable, evidence-first starter kit for turning a project name into researched project context, a tailored documentation system, and a reviewable build prompt for coding agents.

**Revision:** 3.2  
**Status:** Draft starter kit  
**Design principle:** Analyze first. Decide second. Document third. Implement only when authorized.

![Agent Doc Blueprint CLI — scaffold, validate, graph, readme](assets/screenshot.png)

## What's inside

- **`docs/`** — 40+ project documentation templates across core, architecture, design, engineering, security, operations, product, web, and AI.
- **`playbooks/`** — prompt, loop, graph, memory, research, and eval engineering practices.
- **`prompts/`** — ready-to-attach prompts, including the build master prompt and project prompt generator.
- **`memory/`** — portable cross-agent state: `state.json`, `graph.json`, lessons, open questions, progress log.
- **`adapters/`** — thin entry points for Claude Code, OpenCode, and Hermes.
- **`scaffold.py`** — standard-library CLI: `new`, `init`, `validate`, `graph`, `readme`.

## What this kit does

1. Starts from a project name and optional one-line description.
2. Researches the name and domain when web access is available.
3. Separates external facts, repository evidence, owner decisions, hypotheses, and proposals.
4. Selects documentation based on project triggers instead of generating every possible file.
5. Creates an attachable `BUILD-PROMPT.md` for a fresh agent session.
6. Gives agents a shared, portable memory model based on files and explicit state transitions.
7. Defines prompt engineering, loop engineering, and graph engineering playbooks.
8. Adapts instructions for Claude Code, OpenCode, and Hermes without pretending their permission systems are interchangeable.
9. Validates document headers, internal links, index coverage, obvious secret patterns, and scaffold integrity.
10. Separates read-only inspection, documentation, implementation, and high-risk actions.

## Quick start

Requires Python 3.10+; the scaffold uses only the Python standard library.

```bash
python scaffold.py new "My Project"
cd "my-project"
```

For a new project, provide the name and any known description. Run the research prompt in an agent with web search, then use the generated `BUILD-PROMPT.md` in a fresh build session.

```bash
python scaffold.py init --name "My Project" --preset site --out ../my-project
python scaffold.py validate --root ../my-project
python scaffold.py graph --root ../my-project
python scaffold.py readme --root ../my-project
```

`new` creates a workspace with an intake form and prompts. `init` scaffolds the project documentation set. The default mode does not install dependencies, deploy, change production systems, or implement application code.

## The three-session workflow

```mermaid
flowchart TD
    A[Project name + known context] --> B[Session 1: Research and intake]
    B --> C[Evidence ledger + open questions]
    C --> D[Session 2: Plan and build, only if authorized]
    D --> E[Tests + documentation updates]
    E --> F[Session 3: Fresh-context adversarial review]
    F --> G{Findings?}
    G -- Yes --> H[Report findings; fixes require authorization]
    G -- No --> I[Handover + current-state update]
```

## Modes

| Mode | Default authority | Output |
|---|---|---|
| Inspect | Read-only | Evidence, repository map, unknowns |
| Select | Read-only reasoning | Document selection log |
| Document | Docs-only | Project-specific Markdown |
| Implement | Requires explicit task authorization | Scoped code changes and verification |
| Review | Read-only by default | Findings, evidence, severity, reproduction |
| Report | No additional changes | Truthful handover |

## Authorization tiers

See `docs/security/authorization-matrix.md`. This kit proposes conservative defaults. The host agent's actual configuration must be inspected and validated separately; a Markdown policy alone is not enforcement.

- **T0 Read:** inspect source, docs, manifests, and safe configuration without reading secret values.
- **T1 Docs:** create/update documentation and project prompts.
- **T2 Code:** only within explicit implementation scope.
- **T3 Ask first:** new dependencies/services, material data-flow changes, migrations, CI/CD changes, deletion, privacy changes.
- **T4 Forbidden by default:** production deploys, secret handling, production data/permissions, destructive operations, weakening security.

## Folder map

- `docs/`: selected project documentation and security controls.
- `playbooks/`: prompt, loop, graph, memory, research, eval, design, and agent-compatibility practices.
- `prompts/`: ready-to-attach agent prompts.
- `memory/`: portable project state shared across agents.
- `adapters/`: thin agent-specific entry points.
- `references/skills-catalog.md`: safe integration plan for external skills.
- `scaffold.py`: standard-library scaffold and validation CLI.

## External skill references

This kit records the five requested repositories in `references/skills-catalog.md`. It does **not** vendor their code or auto-install them. Review the repository, license, current instructions, dependencies, scripts, permissions, and supported agents before adoption. Never merge external instructions blindly into the trusted root agent instructions.

- `juliobsz/skills` — award-caliber website workflow.
- `Jakeschincariol/arena-skill` — competing solution strategies and rubric-based selection; Claude Code Agent tool dependency.
- `addyosmani/agent-skills` — portable Markdown skill workflows.
- `affaan-m/ECC` — engineering harness, skills, memory, security, and adapter ecosystem.
- `Jakeschincariol/replica-skill` — multi-stage reference-site analysis and implementation workflows.

## Important limits

- No system can guarantee “100% understanding.” This kit aims for traceable evidence, explicit unknowns, bounded authority, and repeatable verification.
- Search is not proof. Store source URLs, access dates, claims supported, and confidence.
- Research output must not be treated as owner approval.
- Mermaid diagrams are explanatory artifacts; validate them against actual source and runtime behavior.
- Agent memory formats and permission precedence differ. Use the shared files as portable truth and keep native adapters thin.
- Generated UI quality requires browser verification, responsive checks, accessibility checks, and performance budgets—not adjectives alone.

## Recommended reading order

1. `docs/core/instructions.md`
2. `docs/core/project-intake.md`
3. `docs/core/current-state.md`
4. `docs/core/decisions.md`
5. `docs/core/selection-log.md`
6. `playbooks/00-index.md`
7. `prompts/00-project-prompt-generator.md`
8. `prompts/01-build-master-prompt.md`
9. `docs/security/authorization-matrix.md`
10. `references/skills-catalog.md`

See `docs/core/selection-log.md` for what is required, recommended, optional, or not needed in each generated project. This root README describes the kit itself; project-specific README files are generated last by the scaffold.
