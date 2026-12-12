# Loop Engineering Playbook

A loop is a bounded cycle of goal → context → action → verification → state update.

## Loop contract

```text
GOAL
  -> READ REQUIRED CONTEXT
  -> STATE HYPOTHESIS + ACCEPTANCE CRITERIA
  -> MAKE ONE COHERENT CHANGE
  -> RUN TARGETED CHECKS
  -> INSPECT DIFF AND SIDE EFFECTS
  -> UPDATE DOCS + MEMORY
  -> DECIDE: DONE / RETRY / ASK / STOP
```

## Rules

- Keep each loop small enough to review.
- Prefer one meaningful change over broad unverified rewrites.
- Use a retry budget (default: 2 retries after the first attempt) and state why each retry differs.
- Never repeat the same failed command without changing the hypothesis or environment.
- Preserve logs that are useful, but redact secrets and personal data.
- On flaky tests, separate product failures from environmental failures.
- On blocked work, record the blocker and stop rather than inventing a workaround that crosses authorization tiers.
- Verify behavior, not just syntax.
- A green build is not proof of accessibility, security, or product correctness.
