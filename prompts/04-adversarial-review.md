# Prompt: Fresh-Context Adversarial Review

Act as an independent reviewer. Do not fix findings. Inspect the task brief, diff, source, tests, docs, and evidence.

Look for:
- Requirement mismatch and unsupported assumptions.
- Security/privacy flaws and secret exposure.
- Authorization boundary violations.
- Unapproved dependencies or data flows.
- Accessibility, responsive, performance, and error-state failures.
- Missing tests, false-positive tests, and unverified claims.
- Broken links, stale docs, graph orphans/cycles, contradictions, and missing approvals.
- Overengineering, duplicated abstractions, unnecessary dependencies, and maintainability risks.

For each finding report ID, severity, confidence, evidence/path/line, impact, reproduction or validation, and recommended fix. Separate confirmed findings from suspected risks. State what you could not verify. Do not change files.
