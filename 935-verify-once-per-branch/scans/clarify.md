# Clarify scan: 935-verify-once-per-branch

## Session 2026-12-02

- Verdict: satisfied
- Scanned: spec.md, design.md, and the four #935 records (`light-verify-between-review-rounds`, `open-pr-ends-local-full-verify`, `design/935-verify-kinds-in-separate-records`, `design/935-light-list-matches-test-names`)
- Asked: 3 · Answered: 3 · Outstanding: 0 · Deferred: 1
- Detail: /workspaces/wfctl-specs/935-verify-once-per-branch/spec.md § Clarifications

### Coverage

| Category | Status |
| --- | --- |
| Functional Scope & Behavior | Resolved |
| Domain & Data Model | Clear |
| Interaction & UX Flow | Resolved |
| Non-Functional Quality Attributes | Resolved |
| Integration & External Dependencies | Clear |
| Edge Cases & Failure Handling | Resolved |
| Constraints & Tradeoffs | Clear |
| Terminology & Consistency | Clear |
| Completion Signals | Clear |
| Misc / Placeholders | Deferred |

### Findings

- **Functional Scope & Behavior** — the spec said status asks for a full run "before pre-open" but didn't say which pipeline step waits for it. Today only `implement` sends the agent to `wfctl verify`, and the spec counts a light pass as enough to finish `implement`.
  Q: Once review is done, which step does `wfctl status` show as waiting for the full run? → A: A new `full-verify` substep under `review`.
  Basis: the user chose it in conversation. A substep comes up only after its parent step is done, so under `review` it comes up as soon as every review group has reviewed HEAD, which is the point the spec names. The substep ordering rule comes from `an-absent-artifact-is-claimed-not-inferred` and still has to be confirmed in the code at plan time.
  Decided against **A** (`pre-open` stays current until a full pass is at HEAD): the user first agreed to it, then chose the substep under `review` once it came out that a substep under `pre-open` would come up only after `/pre-open` had run, not before it.
  Decided against **B** (`implement` needs a full pass once review is done): status would show `review` done with `implement` unfinished above it, which reads backwards.
  Decided against **C** (`wfctl pre-open` reports "no full pass" as a problem): the agent would find out only after running `/pre-open`, while a substep makes status name `wfctl verify` up front.
- **Edge Cases & Failure Handling** — the spec covered `--light` with an empty `verify_light` list but not with no `verify_light` key at all, which is the case an agent following the skills will hit.
  Q: What does `wfctl verify --light` do when the repository hasn't declared `verify_light`? → A: It refuses, records nothing, and prints the notice. With `verify_light` set to an empty list, `--light` runs the full list and records a full pass.
  Basis: the user answered "A with a default option of B, explicitly chosen by the user". I read the empty list as that explicit choice, since it already means "this repository runs full only", and the user turned on auto-approve and said to carry on without objecting. This changed FR-015, which previously had the empty list refuse as well.
  Decided against **C** (run nothing and pass): a branch would look checked when no tests ran.
  Decided against a separate `wfctl.json` key for the fallback: it would say the same thing as the empty list, and it would allow combinations that make no sense, such as a real light list plus a full-run fallback that never runs.
- **Non-Functional Quality Attributes** — the spec didn't say when `wfctl status` calls the tracker for the open-PR lookup, and that call can take seconds or time out.
  Q: When does `wfctl status` ask the tracker whether the branch has an open PR? → A: Only once every required review group has reviewed HEAD and the latest pass at HEAD is light. Added as FR-010a.
  Basis: the user accepted the recommendation, which comes from the Consequences section of `open-pr-ends-local-full-verify`.
  Decided against **B** (on every status run): it slows every status call for an answer that matters at one point in the branch.
  Decided against **C** (once per session, cached in the state dir): the cached answer goes stale when someone opens or closes the PR.

### Outstanding

None.

### Deferred

- **Misc / Placeholders** — `full-verify` is a working name for the new substep, taken from the answer above. The plan settles the final name with the rest of the step table, since it also appears in `wfctl status --json`.
