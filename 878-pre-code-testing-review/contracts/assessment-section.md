# Contract: the test plan's `Assessment`

Written only by the testing reviewer, on both routes. The planning agent, the
plan review reviewer, and the implementing agent never write it.

```markdown
## Assessment

Verdict: gaps

- TR-001 (BLOCKER) O3 states an outcome no source gives. Decides: maintainer.
- TR-002 (MAJOR) P2 is marked `no` with no reason.

Reviewed: test-plan.md (planned part) 21b3195db965b79829e12ee26c95a78cda215843 on 2026-12-06T14:02Z
```

1. `Verdict` is `adequate` with no open `TR` finding and `gaps` otherwise.
2. One bullet per open `TR` finding. A plan review finding that cites
   `test-plan.md` stays in `plan-review.md`.
3. The `Reviewed` line is the section's last line. It names the planned part's
   identity and the UTC time from `date -u +%Y-%m-%dT%H:%MZ`. The report is
   always `testing-review.md` beside the plan, so the section doesn't name it.
4. A plan written before this feature can carry `Reviewed: plan.md <id> on
   <timestamp>`. It names no planned part, so a reader treats it as not yet
   assessed by a testing review rather than as stale.
5. A reader recomputes the planned part. A mismatch means the plan changed
   after its assessment; the text stays until the next review replaces it.
6. Pending lines: spec route "Pending: plan review hasn't assessed this plan
   yet."; no-spec route "Pending: the testing review hasn't assessed this plan
   yet."
