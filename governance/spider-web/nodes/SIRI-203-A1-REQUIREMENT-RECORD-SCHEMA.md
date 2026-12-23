# TRTT-BLUEPRINT-203-A1 — Requirement Record Schema

- **Node ID:** TRTT-BLUEPRINT-203-A1
- **Parent:** [TRTT-BLUEPRINT-203-A](../../siri-jaal/SIRI-203.md)
- **Series:** SIRI-203
- **Status:** Proposed in child PR; parent SIRI-203 record is present on main.
- **Scope:** Documentation contract only.

## Required fields

Each requirement record should contain:

| Field | Purpose |
|---|---|
| Requirement ID | Stable, unique identifier |
| Statement | One testable obligation |
| Source | User, policy, system, or evidence reference |
| Rationale | Why the requirement exists |
| Priority | Explicit, controlled priority |
| Acceptance condition | Observable condition for completion |
| Verification method | Review, test, workflow, or runtime check |
| Owner | Accountable human or team |
| Status | PROPOSED, ACCEPTED, IN_PROGRESS, BLOCKED, VERIFIED, or REJECTED |
| Out-of-scope | Explicit exclusions and assumptions |

## Integrity rules

- IDs are never silently reused.
- Changes preserve the previous wording and rationale in an append-only history.
- Unknown source or acceptance evidence remains OPEN / NOT VERIFIED.
- A requirement is not VERIFIED merely because an implementation task exists.

## Acceptance

A future validator may check required fields, unique IDs, allowed status values, and traceable source references. No validator or runtime enforcement is implemented by this record.

**Next-generation expansion:** Future descendants remain PENDING; none are created in this record.
