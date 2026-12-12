# Title: Security Checklist

A checklist for evidence-backed security verification, not a guarantee of security.

Status: Proposed
Last updated: 2026-10-21

## Per change
- [ ] Input validation and output encoding reviewed.
- [ ] Authorization checked at the data/object boundary.
- [ ] Secrets and sensitive data excluded from diffs, logs, and docs.
- [ ] Dependency and plugin changes reviewed.
- [ ] Relevant tests added or updated.
- [ ] Error handling avoids leaking sensitive internals.

## Before preview
- [ ] Environment configuration reviewed without exposing values.
- [ ] Authentication/authorization behavior tested where applicable.
- [ ] Data flows and third-party recipients documented.
- [ ] Basic security headers and transport configuration reviewed where relevant.

## Before production release
- [ ] Owner approval for release is recorded.
- [ ] Security review completed for relevant threats.
- [ ] Backup, rollback, monitoring, and incident response are ready where applicable.
- [ ] Privacy and retention behavior reviewed.
- [ ] Release checks actually executed and evidence recorded.

## After security-sensitive changes
- [ ] Regression tests run.
- [ ] Documentation and incident notes updated.
- [ ] Access and logs reviewed as authorized.

Only check items after verification.
