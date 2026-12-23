# TRTT-BLUEPRINT-203-B1 — Acceptance Evidence Taxonomy

- **Node ID:** TRTT-BLUEPRINT-203-B1
- **Parent:** [TRTT-BLUEPRINT-203-B](../../siri-jaal/SIRI-203.md)
- **Series:** SIRI-203
- **Status:** Proposed in child PR; parent SIRI-203 record is present on main.
- **Scope:** Evidence classification contract only.

## Evidence classes

| Class | What it can establish | What it cannot establish alone |
|---|---|---|
| Static review | Structure, wording, declared configuration | Runtime behavior |
| Unit test | Behavior of isolated code under test inputs | Production integration |
| Integration test | Interaction across tested components | Untested external systems |
| Workflow check | Result of a named CI job at an exact commit | Deployment or live operation |
| Deployment record | A deployment event and target | Correct end-user behavior |
| Runtime observation | Behavior observed in a stated environment and time window | Universal or permanent correctness |

## Evidence record fields

Record the artifact URL or immutable identifier, commit SHA where relevant, environment, timestamp, method, result, limitations, and reviewer.

Use PASS, FAIL, NOT TESTED, NOT VERIFIED, BLOCKED, or TODO precisely. Never upgrade an evidence class by inference.

## Acceptance

A future evidence validator may require provenance and class-specific fields. This document does not run tests or verify any system.

**Next-generation expansion:** Future descendants remain PENDING; none are created in this record.
