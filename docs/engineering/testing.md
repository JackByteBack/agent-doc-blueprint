# Title: Testing Strategy

Defines how requirements and changes are verified.

Status: Open
Last updated: 2026-10-21

## Test layers
Select based on the actual stack: unit, integration, contract, end-to-end, accessibility, performance, security, migration, and smoke tests.

## Requirements traceability
Each requirement should link to one or more verification cases. Each critical test should name expected behavior and failure meaning.

## Rules
- Inspect the existing test setup before adding tools.
- Do not add test dependencies without authorization where required by T3.
- Use synthetic data.
- Record exact commands and actual outcomes.
- Distinguish existing tests, planned tests, and executed tests.
- A test passing does not prove behavior outside its coverage.
- For UI projects, include target browsers/devices and browser-based checks where available.

## Execution record
No project tests have been executed by this template.
