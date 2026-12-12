# Graph Engineering Playbook

Model project knowledge as a traceable directed graph, not a flat collection of prompts.

## Node types

`Project`, `Requirement`, `Claim`, `Source`, `Decision`, `Component`, `DataAsset`, `Risk`, `Task`, `File`, `Test`, `Release`, `OpenQuestion`.

## Edge types

`supports`, `contradicts`, `depends_on`, `implements`, `verified_by`, `mitigates`, `blocks`, `supersedes`, `owned_by`, `derived_from`, `flows_to`.

## Minimum node fields

- Stable ID
- Type
- Title
- Status (`Confirmed`, `Proposed`, `Accepted`, `Open`, `Rejected`)
- Source/evidence reference
- Owner (if known)
- Created/updated dates
- Confidence/risk where useful
- Related file or anchor

## Graph invariants

1. Every confirmed external claim links to evidence.
2. Every accepted decision records the owner approval and date.
3. Every critical requirement maps to a task or explicit deferment and a verification method.
4. Every high-severity risk maps to a mitigation or an accepted residual-risk decision.
5. Every implementation task identifies dependencies and acceptance criteria.
6. Superseded decisions remain traceable.
7. Cycles in dependency edges, orphaned critical nodes, contradictory claims, and blocked nodes are reported.
8. The graph must reflect reality; it must not become a ceremonial diagram disconnected from files and tests.

## Recommended representations

Start with Markdown tables and Mermaid. Add JSON/YAML graph files only when tooling benefits justify the maintenance cost. Do not introduce a graph database just because the project uses the term “graph engineering.”

## Mermaid example

```mermaid
flowchart TD
  R[Requirement R-001] -->|implemented by| T[Task T-001]
  S[Source S-001] -->|supports| C[Claim C-001]
  C -->|informs| D[Decision D-001]
  T -->|verified by| V[Test V-001]
  K[Risk K-001] -->|mitigated by| M[Control M-001]
```
