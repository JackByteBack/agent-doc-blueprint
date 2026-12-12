# Title: Loop Contract

Defines bounded agent execution cycles.

Status: Proposed
Last updated: 2026-10-21

Every loop records goal, context, hypothesis, authorized action, acceptance criteria, verification, diff review, state update, and outcome. Default retry budget is two retries after the initial attempt. Stop on authorization ambiguity, material contradiction, security concern, repeated failure without a changed hypothesis, or missing evidence that blocks correctness.
