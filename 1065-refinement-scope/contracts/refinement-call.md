# Contract: a step runs `/test-planning` to fix findings

The caller's side:

1. The caller names the findings to fix by ID, `PR-nnn` or `TR-nnn`.
2. The caller names only open BLOCKERs. Each caller's text says which report they come from.

`/test-planning`'s side:

1. It changes the plan so each named finding's evidence no longer holds.
2. It reads the rest of the report for context only, and makes no change aimed at a finding it wasn't given.
3. A fix may change text that an unnamed finding also cites, as far as the named finding needs.
4. With no finding named, it fixes none, and still refines the plan for any changed input.
5. With a named ID that isn't open in the report, it says so and fixes nothing in its place.
6. It never edits `plan-review.md` or `testing-review.md`.

Out of this contract: the run for an escalated post-code finding, which already changes one obligation and nothing else, and every run that sends no findings.
