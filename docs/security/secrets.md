# Title: Secrets Management

Documents secret names and controls without exposing secret values.

Status: Open
Last updated: 2026-10-21

## Inventory
Open — inspect environment variable names and secret-management configuration without printing values.

| Name | Purpose | Storage mechanism | Access policy | Rotation | Status |
|---|---|---|---|---|---|
| — | No project secrets inventoried | — | — | — | Open |

## Rules
- Never commit secret values or copy them into prompts, docs, logs, or memory.
- Use obvious placeholders in examples.
- Rotate exposed credentials through the authorized owner workflow.
- Do not test production credentials or alter production access without explicit approval.
