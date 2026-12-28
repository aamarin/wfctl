# Implementation Plan: CSV export

## Design

### 1. Rows

The header is `date,payee,amount_cents` (FR-001).

## Open for the maintainer

- **The file's encoding.** Decide whether the export starts with a byte order mark. The question is `E1` in `test-plan.md`.
  - Answered by the maintainer: "start the file with a byte order mark" (the `/speckit.tasks` session of 2026-12-24 07:10Z).
