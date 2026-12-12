# Evals and Verification Playbook

## Verification pyramid

- Static: format, lint, type checks, schema/header/link validation.
- Unit: isolated logic.
- Integration: boundaries and external interfaces.
- End-to-end: user-critical journeys.
- Visual/accessibility: responsive layouts, keyboard, focus, contrast, reduced motion, screen-reader semantics.
- Performance: bundle, loading, layout shift, interaction responsiveness, device-specific checks.
- Security: threat-driven review, dependency/supply-chain checks, secret scanning, authorization tests.
- Adversarial review: fresh context, evidence citations, failure paths, prompt injection, unsupported claims.

## Report format

For each check: command/tool, environment, result, evidence path, failure details, and limitations. Mark `Not run` when not executed.

## Acceptance

A task is not complete merely because code exists or a model says it is complete. Map each acceptance criterion to an observed result or an explicit remaining gap.
