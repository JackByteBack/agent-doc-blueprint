# Title: Documentation Selection Log

Records why each candidate document is required, recommended, optional, consolidated, or not needed.

Status: Draft
Last updated: 2026-10-21

## Classification rules

- **Required:** needed to understand, build, verify, or safely maintain the project.
- **Recommended:** materially improves engineering quality, product clarity, or operations.
- **Optional:** valuable only when a trigger appears.
- **Not needed:** no relevant trigger or adequately covered elsewhere.
- Every omitted candidate must have a reason; do not create empty files just to satisfy a catalog.

## Starter-kit baseline

| Candidate | Default | Trigger / rationale |
|---|---|---|
| README.md | Required, generated last | Index, overview, links, status |
| instructions.md | Required | Operating contract |
| project-intake.md | Required | Establish known facts and unknowns |
| current-state.md | Required | Durable project status |
| decisions.md | Required | Decision history and pending approvals |
| prd.md | Required | Requirements and acceptance criteria |
| agents.md / AGENTS.md | Required when agents collaborate | Portable coding-agent rules |
| glossary.md | Recommended | Keep when meaningful domain vocabulary exists |
| architecture.md | Conditional | Components, boundaries, data flow |
| technology.md | Conditional | Selected stack/integrations |
| design-system.md | Conditional | UI or design system |
| user-journeys.md | Conditional | User-facing flows or multiple roles |
| backend-schema.md | Conditional | Persistent structured data |
| api.md | Conditional | API/service interfaces |
| auth.md | Conditional | Login, roles, sessions, access control |
| security.md | Conditional; often required for sensitive data | Data protection and responsibilities |
| threat-model.md | Conditional; required for elevated risk | Assets, actors, attack surfaces, mitigations |
| secrets.md | Conditional | Credential names and management policy only |
| testing.md | Recommended/conditional | Test strategy and verification |
| development.md | Conditional | Local setup |
| deployment.md | Conditional | Hosting, environments, releases |
| monitoring.md | Conditional | Operational monitoring needs |
| task-breakdown.md | Recommended | Multi-stage implementation |
| research.md | Conditional | External research informs product or brand |
| accessibility.md | Conditional for UI | Accessibility requirements and verification |
| performance.md | Conditional for user-facing/large workloads | Budgets, measurement, device constraints |
| analytics-privacy.md | Conditional | Telemetry, analytics, consent, retention |
| incident-response.md | Conditional for meaningful operational risk | Incident process |
| known-issues.md | Conditional | Significant ongoing defects |
| rejected-options.md | Optional | Use decisions.md unless alternatives need independent detail |

## Project-specific decisions
Open until repository inspection and intake are complete.
