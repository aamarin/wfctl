# Testing review: Check what would make a recommendation wrong

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 21c9155726531fdc51514b122a17993bcb8985e6 | test plan |
| agreed-scope.md | c98d02b52ba27ecce5e813b146537205cae0c1fd | issue scope |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/shared-communication-standard.md | 9bcc0036424ed90a6753d176ece110c66c6f604f | record |
| docs/architecture/findings-resolved-by-shared-method.md | e6d691f52bf4496fadaa8437ec515453cfdd60d2 | record |
| exceptions/spec.md | 0f8507aa8ce0ac0433fa13529785fc3740dfb6e2 | no-spec reason |
| decision-map.md | 9009f8f291115db4a96e061de97b82918bb559ea | read for O10 |
| cases.md | 629c7130318911836854438bfce7cd03f8a3ff24 | read for O13 |
| expected.md | 52401fe53f040e92825461249853aae433d21fc5 | read for O13 |

Every identity in the plan's `Inputs` table matches the file on disk, and the
live issue text matches `agreed-scope.md`.

## Review scope

- Mode: pre-code
- Route: no-spec
- Depth: light
- Review type: re-review of bf48d9c1028799598d691a9ab7e56c5c4e8fb70b after the refinement
- Context: fresh
- Rubric: The cross-references; Requirement and risk coverage and Expected outcomes over O1 - O15; the walkthrough rule from Test levels; Reuse of existing tests for C3, C4, C7, C8, C9, and C15; Failure families P1, P2, P3, P4, and P7; Completion criteria

## Findings

### TR-001 · BLOCKER · fixed

- About: O6, C3, C4
- Evidence: at the first review, test-plan.md § Obligations O6 was `reused` and said "The guide and
  the record still carry the same six required items, and the approved sections
  are unchanged word for word". For the guide, C3
  (`test_the_record_and_the_guide_carry_the_same_six_required_items`) asserts
  only that it contains "These six are always included". Its other two
  assertions read the record. C4's two tests compare two of the three sections
  in `tests/asking_approved_sections.md`, and neither compares "Write so it's
  understood the first time".
- Why it matters: an edit that removes a required item from the guide, or
  rewords the third approved section, passes C3 and C4, so the plan's cases
  don't show O6.
- Response: fixed by C15, which O6 now names. The test exists, checks all six
  required items in the guide, and compares "Write so it's understood the first
  time" with the approved text.

### TR-002 · MAJOR · open

- About: O13, C13, AC1
- Evidence: AC1 says "Demonstrate the missing behavior before changing guidance.
  If the existing method is sufficient, document the evidence and avoid
  duplicating it." No obligation states that. The closest case is test-plan.md
  § Cases C13, which applies "the old and the new text to every case" and "fails
  if no sentence settles a case". It doesn't say what the old text should show.
- Why it matters: when the old text settles nothing, C13 fails on the result
  that justifies the change. When the old text already settles a case, C13
  passes and nothing flags the duplication. `decision-map.md` calls two of the
  five failures "Incorrect application", so this can happen.
- Response: give C13 a separate result for each text. For the old text, record
  whether a sentence settles the case, and explain any new instruction that
  repeats one that does. For the new text, keep the fail condition. Name AC1's
  second and third sentences in an obligation.

### TR-003 · MAJOR · fixed

- About: O10, C10, AC1
- Evidence: at the first review, test-plan.md § Obligations O10 said
  `decision-map.md` "names the rule and the caller for each decision point", and
  the map had no row for recommending a merge or for accepting a design record.
  Cases R1, R2a, and R4 use both.
- Why it matters: AC1 asks for each decision point, and nobody would learn whether
  the new text reaches those two.
- Response: fixed by the two rows added to `decision-map.md`. The sections and
  links they name exist at a6a4f46b. TR-010 covers what C10 still can't notice,
  and TR-011 covers the wording of the merge row.

### TR-004 · MAJOR · open

- About: O15, C14
- Evidence: test-plan.md § Obligations O15 says the branch adds no "pipeline step,
  review group, required record, command, or approval", and the issue says "Add
  no mandatory stage, blanket hold, extra model call or automatic approval". C14
  reads only `git diff --stat`, which lists file names.
- Why it matters: a sentence in either page can add a required record, a hold,
  or an approval, and C14 would still pass. It can also fail for the wrong
  reason, since it compares with `origin/main` directly and would list other
  branches' files once `main` moves.
- Response: have C14 also read the text diff of the two pages against the
  issue's list, and compare from the merge base.

### TR-005 · MINOR · open

- About: O7, O8
- Evidence: test-plan.md § Obligations takes the outcomes of O7 and O8 from issue
  comment 8148560388, which says "This is a proposal for the January 9
  retrospective. It authorizes no implementation". The plan contract says a
  decision made in a comment reaches the plan once it's in the issue body or an
  `answered:` line, and the plan has neither for this wording. The agreed scope
  does say the maintainer approved a PR that "revises two existing guidance
  pages".
- Why it matters: a reader who follows the source finds text that says it isn't
  approved. The tests would be the same either way.
- Response: cite the 2026-12-28 entry in `agreed-scope.md` beside the comment,
  and say where the maintainer approved using its wording. If they didn't, ask.

### TR-006 · MINOR · open

- About: O11, O13
- Evidence: test-plan.md § Obligations gives AC1 as O11's source, and AC1 says
  nothing about a link. `shared-communication-standard.md` does: a skill that
  asks "uses it and links to it instead of repeating it". O13 cites the issue's
  "Evaluation cases" for "the five distinctions", and that section lists seven
  other cases and no such five.
- Why it matters: a reader can't check either outcome against the source it
  names.
- Response: cite the record for O11. For O13, cite the evaluation rules the issue
  does state, and name where the five distinctions come from.

### TR-007 · MINOR · open

- About: O2, AC11
- Evidence: AC11 says the check "covers its own claims and those from a reviewer,
  a handoff, or another agent". test-plan.md § Obligations O2 lists only the last
  three.
- Why it matters: text that sends the agent to check only other people's claims
  would pass C1's parameters for O2. Case R1 turns on the agent's own notes. O1
  covers this by implication, since it asks what would make the recommendation
  wrong.
- Response: add the agent's own claims to O2 and to C1's parameters.

### TR-008 · MINOR · open

- About: Scope 1, 3, 4, 5, 7, 8, and 9
- Evidence: test-plan.md § Obligations names Scope 2, 3, and 6 only, and the plan
  never says why the other items have no obligation. PR #1393 changed the
  findings skill for this issue, and existing tests cover parts of them, such as
  `tests/test_resolving_findings_skill.py::test_the_findings_are_read_together_before_the_first_fix`.
  Scope 3 also says to "explain what result would change that choice", which O3
  and O4 leave out. The section C4 pins already asks for it.
- Why it matters: a reader can't tell a delivered item from a forgotten one.
- Response: say under `Assumptions` which scope items earlier work delivered, and
  add C4 as the case for Scope 3's last clause.

### TR-009 · MINOR · open

- About: Completion criteria
- Evidence: test-plan.md § Completion criteria lists the cases, the walkthroughs,
  and the PR body, and no checks. testing-policy.md § Rules says every change
  passes the five commands in `wfctl.json`'s `verify` list, which includes the
  release note check.
- Why it matters: every listed criterion could hold with the suite failing in
  another file that reads these two pages.
- Response: add a passing full `wfctl verify` to the criteria.

### TR-010 · MAJOR · open

- About: O10, C10, AC1
- Evidence: test-plan.md § Cases C10 still reads only "each row of
  `decision-map.md` against the skills at a6a4f46b". The map now sends the reader
  to `1346-engineering-judgment/decision-map.md` for "the rest of the issue's
  decision points". That map was checked against b57892d5, before PR #1393 changed
  the findings skill. It still lists gaps that PR closed, such as "Nothing asks
  what explains the set".
- Why it matters: O10 promises the map "from the text before the change". For the
  decision points in the older map, C10 passes without anyone comparing them with
  that text. C10 also can't notice a decision point that neither map lists.
- Response: have C10 list the decision points in the issue and `cases.md`, find
  each one in either map, and check the older map's rows against a6a4f46b. Say in
  the pointer that the older map's gaps are out of date.

### TR-011 · MINOR · open

- About: O10, C10
- Evidence: test-plan.md § Cases C10 fails a row only if "the rule or the caller
  isn't there". The new merge row in `decision-map.md` says "Yes" because
  `opening-a-change` links to the guide. That link says it covers "each sign-off,
  round, and template question below". "Before you recommend a merge" has no link
  of its own, and neither does the delivery assessment page it opens.
- Why it matters: the row passes C10 and reads as if the link covers a merge
  recommendation, which cases R1 and R2a depend on. `start-session` still sends a
  session to the guide earlier.
- Response: say in the row that the link names other questions, and that the merge
  section relies on it and on `start-session`.

## Disagreements

None. `exceptions/spec.md` says "No behavior change" while the plan adds
instructions that fail before the change. This isn't a finding, because the
reason also says the issue already states the intended behavior, and the design
passes don't count a change that matches documented behavior.
