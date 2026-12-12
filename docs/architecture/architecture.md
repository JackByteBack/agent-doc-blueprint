# Title: System Architecture

Describes actual components, boundaries, integrations, and data flows.

Status: Open
Last updated: 2026-10-21

## Current architecture
Open — inspect source, manifests, entry points, infrastructure, and runtime behavior before describing.

## Proposed architecture diagram template

```mermaid
flowchart LR
    User[User / Client] --> UI[Presentation layer]
    UI --> App[Application logic]
    App --> Data[(Data store)]
    App --> Ext[External service]
```

**Important:** This is illustrative only, not a claim about the project's implementation. Replace it with an evidence-backed diagram or remove it.

## Document
- Components and responsibilities.
- Trust boundaries and data flows.
- Failure modes and fallback behavior.
- External integrations and approval status.
- Scaling and reliability constraints.
- Security and privacy implications.
- Which claims were verified from source versus proposed.
