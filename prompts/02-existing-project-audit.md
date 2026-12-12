# Prompt: Existing Project Audit

Inspect the repository in read-only mode first. Do not edit files or install dependencies.

Map entry points, manifests, runtime versions, routes, components, data stores, APIs, auth, external services, tests, CI/CD, deployment, design conventions, security boundaries, and documentation. Identify what is implemented versus merely described.

Produce:
1. Repository map.
2. Evidence ledger with file paths and line references where available.
3. Architecture and data-flow diagrams grounded in source.
4. Documentation selection log.
5. Security/privacy and performance concerns with evidence and severity.
6. Test inventory and gaps.
7. Open questions and proposed decisions.
8. Prioritized task plan.
9. Recommended docs to create/update.

Never read or print secret values. Do not claim tests ran unless they did. Stop before implementation and ask for authorization.
