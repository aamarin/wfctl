# Candidate improvement: run a plan's test cases against the base code before the plan review

This is a candidate change to the planning and review method, written from #1298's plan review. It isn't part of #1298's scope, and nothing in #1298 implements it.

## What went wrong

#1298's plan went through four review rounds, and rounds 003 and 004 each stopped on the same kind of gap. Two kinds of fact in the plan were never checked by running code:

1. **Which findings are security findings.** The plan adds fields that a security finding must not store. Whether a row is a security finding isn't a field on the row. Each write path computes it from several sources: the row's own mark, its `vulnerability`, the review group, a `wfctl.json` that can't be read, `same_as` links in either direction, an ID an earlier round already has, and the marks of a run or round recorded again. The plan's field table followed the new fields, so it listed the places that store or strip them and missed most of the places that decide whether they're withheld.
2. **Whether each test case's rows pass the rules they already have to pass.** The cases were written from the contract and the data model. Several rows broke an existing rule that neither document mentioned: a security finding can't be `deferred`, `escalated` is only for a testing finding, and evidence kind `none` is only for `unverified`. A test written from those rows would either fail for a reason unrelated to the change or pass only once an existing safeguard was weakened. The contract's own example row had the same problem.

When every unit case was finally run against today's code, the run took about seven seconds and found four more gaps of the same kind that no review round had reported.

## Does the current process require running anything before the code?

No. Running code is required only after the plan is approved:

1. `test-planning/references/plan-contract.md` defines `Fails before` as the case being "expected to fail on the code before the change". It's a claim the planner writes, and nothing checks it before implementation.
2. `test-planning/references/implementing-the-plan.md` checks the claim during implementation. Each failing test must fail on an assertion, not on a missing import or fixture. By then the plan has passed its reviews, and a case that can't pass costs a plan revision and another round.
3. The pre-code testing review reads `test-plan.md` and its sources, and its rubric doesn't ask the reviewer to run anything. The plan review reads the plan against its inputs. In #1298's round 004 the reviewer read the code because the caller asked it to, and reading found TR-018 and TR-019. Running the cases would have found those two and the four after them in one pass.

As a result, a planning assumption about existing behavior is verified the same way as a statement about intent: by a reader comparing documents, or comparing a document with code they read.

## Why the omissions survived several rounds

1. **Each fix answered the finding, not the class.** A reviewer named one place, and the fix covered that place and the documents that mention it. The next reviewer, reading from a different angle, found the next place. Round 003's reassessment saw this and added a list of places to check, but the list was built by reading too, so it had the same blind spot.
2. **Reading can't compose rules.** A reviewer can confirm that a function exists and what it checks. It's much harder to see by reading that a row satisfies five rules spread across three functions at once, and running the row settles it immediately.
3. **Derived facts have no single owner.** The security set is computed separately on each write path. A plan that follows the fields it adds doesn't reach a fact computed from other fields.
4. **The cost points the wrong way.** A review round costs a panel of agents and a round of the cap. A probe costs seconds. The method asks for the expensive check and never the cheap one.

## Candidate change

For a change that adds checks to an existing code path, add a probe step between `/test-planning` and `/plan-review`:

1. Run each unit case's rows against the base code in temporary repositories, with the new fields or options left out. Each row that the case expects accepted must be accepted, and each expected refusal must not already come from an existing rule.
2. Run each row with the new fields or options in, and confirm it fails today for the reason the case names, such as an unknown field. A case whose failure today comes from a different refusal has to assert its own message.
3. For each fact the change depends on but doesn't own, such as "is this a security finding", list every place the code computes it from its callers, and give each source a case.
4. Save the probes in the spec folder with the plan, and have the pre-code testing review check that every case marked `Fails before` has a probe result.

The probes are throwaway code, so they need no review and don't ship.

#1298's round 005 showed a limit of this step. The probes ran the rows their author wrote, not the rows the case text states. Where a case said "the same row" under another setting, the probe used a different row that passed, and the testing reviewer found that the literal row is refused (TR-020). The contract's list of existing rules had the same weakness, since it was built from the refusals the probes happened to hit rather than from reading the rule function end to end. A probe only checks the case text when the text and the probe share one copy of the row. For that reason, the case should give each row as data, such as a JSON fixture in the spec folder, and both the probe and the later test should load it. What they replace is the review round that would otherwise find the same gap by reading.

## Open questions

1. Whether the probe step is required for every change that touches existing checks or only on the spec route. The no-spec route has the same gap, but its plans are smaller.
2. Whether the probe result belongs in the test plan's `Implementation` section or in its own file. `Implementation` is written after the code today, and a pre-code result there would change what that section means.
3. Which skill owns the step. `test-planning` writes the cases, so the step fits there, but `testing-review`'s pre-code rubric is what would check it.

These need a decision before the change is designed, and they're the maintainer's to make.
