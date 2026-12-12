# Prompt Engineering Playbook

## Prompt contract

Every substantial prompt should define:

1. **Role and outcome:** the useful expertise and measurable result—not role-play alone.
2. **Mode:** Inspect, Select, Document, Implement, Review, or Report.
3. **Context:** authoritative files, source links, versions, and current state.
4. **Goal:** one primary outcome and explicit acceptance criteria.
5. **Scope:** in-scope files/systems and explicit exclusions.
6. **Constraints:** security, privacy, design, compatibility, cost, and performance.
7. **Authority:** allowed actions and approval gates.
8. **Method:** ordered steps, tool-use expectations, and stop conditions.
9. **Evidence:** how claims, sources, tests, and decisions must be recorded.
10. **Deliverables:** exact files, format, and handover report.
11. **Verification:** commands, expected behavior, manual checks, and limitations.
12. **Uncertainty:** how to mark unknowns and when to ask the owner.

## Rules

- Front-load task-critical constraints; keep long reference material in files and link it.
- Use examples and schemas only when they clarify output.
- Never instruct the agent to conceal uncertainty or fabricate confidence.
- Do not ask for hidden chain-of-thought. Request concise rationale, evidence, decisions, and verification summaries.
- Separate research from implementation when fresh context reduces bias.
- Make the prompt resilient to partial tool availability.
- Avoid vague quality words unless translated into observable criteria.
- Define a stop condition and a retry budget.

## Quality rubric

Score 0–2 each: goal clarity, evidence quality, scope, safety, acceptance criteria, output contract, verification, uncertainty handling. Revise prompts scoring below 13/16.
