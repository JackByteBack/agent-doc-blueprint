# Title: Threat Model

Maps assets, actors, trust boundaries, attack surfaces, threats, and mitigations.

Status: Open
Last updated: 2026-10-21

## Assets
Open — identify project data, credentials, source code, build artifacts, user accounts, and operational access after inspection.

## Actors
Open — identify legitimate users, administrators, external services, automated agents, and plausible attackers based on actual product context.

## Trust boundaries
Open — derive from architecture and data flows.

## Threat categories to evaluate
- Authentication and authorization failures.
- Injection and unsafe rendering.
- Cross-site scripting and cross-site request forgery where relevant.
- Server-side request forgery where server-side fetching exists.
- File upload and parser abuse where uploads exist.
- Insecure object-level authorization.
- Dependency, plugin, skill, and supply-chain compromise.
- Secret leakage through prompts, logs, commits, or generated docs.
- Agent prompt injection through untrusted repository/web content.
- Abuse of tools, shell commands, automation, and production permissions.

## Method
Use a proportionate threat-model method such as assets → actors → entry points → threats → mitigations → residual risk. Mark applicability and evidence. Do not claim a threat is mitigated until the control is verified.
