# Round 007 probe results

These probes ran on 2026-12-22 at fce83378, before the maintainer's plan sign-off. They cover round 007's waiver findings (PR-048 - PR-050, PR-056, PR-057) in `test_probe_round007_1298.py` and the materiality-only row's boundaries (PR-052) in four new tests in `test_probe_round006_1298.py`. Run them the way `round006-results.md` says, with both files and `rows_1298.json` copied into `tests/`.

The result is 43 tests: 21 fail and 22 pass. The round 006 tests give the same 13 failures and 3 guard passes they gave before. The new tests give 8 failures, each at the planned assertion, and 19 guard passes. Nothing failed at an earlier step.

## `closes`

| Cell | Today | Planned | Kind |
| --- | --- | --- | --- |
| `accepted risk (<who>, issue #1298)` | closes | doesn't | fails as intended (PR-048) |
| `accepted risk (<name>, issue #1298)` | closes | doesn't | fails as intended (PR-048) |
| `accepted risk (maintainer, <link>)` | closes | doesn't | fails as intended (PR-048) |
| `withdrawn (<reason>)` | closes | doesn't | fails as intended, and the review missed it |
| `accepted risk (<person>, issue #1298)`, `accepted risk (maintainer, <where>)` | doesn't | doesn't | guard |
| `accepted risk (maintainer, issue #1298)`, `withdrawn (scope moved)` | closes | closes | guard |
| `withdrawn (merged into O2, which keeps a < b and c > d)` | closes | closes | guard: comparison signs aren't a placeholder |
| `accepted risk (maintainer, <https://github.com/...>)`, and the same link bare | closes | closes | guard: an autolink isn't a placeholder |
| `accepted risk (the agent, auto-approve)` | closes | closes | guard: form only (PR-056) |
| `accepted risk (pending, issue #1298)`, `accepted risk (maintainer)`, `withdrawn ()`, an empty cell | doesn't | doesn't | guard |

`withdrawn (<reason>)` is the plan contract's own template for a withdrawal. It closes today because `_WITHDRAWN` needs only a word inside the parentheses, and `_UNSETTLED` names only `<person>` and `<where>`.

## `_unrun`

| Case | Today | Kind |
| --- | --- | --- |
| every obligation closed, `Decides: maintainer` | dropped | guard: the plan keeps this order (PR-057) |
| every obligation closed, `escalated as E1` | dropped | guard (PR-057) |
| every obligation closed, `ran at abc1234` | dropped | guard (PR-050) |
| one accepted risk and one withdrawal | dropped | guard (PR-049): the reason is `checks()`'s to write |
| one closed and one `planned`, `Decides: maintainer` | listed, `person` | guard |
| one closed and one `planned`, no `Decides` | listed, `fix` | guard |
| `accepted risk (<who>, issue #1298)`, `Decides: maintainer` | dropped | fails as intended: listed once `closes` refuses it |

`tests/test_walkthrough.py::test_a_person_closing_the_obligation_closes_the_walkthrough` pins the first row, with the docstring "The way out a plan already has for a case that will never run." That is why the plan keeps `_unrun`'s order rather than letting a `Decides` line outrank the waiver.

## The materiality-only row's boundaries (C43)

| Row | Today | Planned | Kind |
| --- | --- | --- | --- |
| `{id, material, requirement}` | refused, `needs disposition as text`, nothing stored | the same | guard |
| `{id, material: "maybe"}` | refused, `needs disposition as text` | `PR-002 has an unknown material: maybe` | fails as intended |
| materiality-only row for an open BLOCKER | refused, `needs disposition as text` | the contract's BLOCKER message | fails as intended |
| materiality-only row for a `fixed` finding | refused, `needs disposition as text` | the contract's not-open message | fails as intended |

Each test gives the round's other open findings valid materiality-only rows. Without them, the planned code refuses the round for leaving those findings without materiality, and the assertion can't tell which refusal it read.

## Not probed

`checks()` doesn't exist yet, so the waived entry's reason, `basis`, and `commit` (PR-049, PR-050), and the sign-off readings (PR-051), have no code to run against. Their inputs come from readers the probes did run (`closes`, `_unrun`) or that existing tests cover (`plan_review`'s `sign_offs` check, and `unreviewed`'s `signed_off` argument). C40 and C53 test them once `checks()` is written.
