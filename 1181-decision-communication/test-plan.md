# Test plan: Decision communication

Route: spec
Depth: full

## Inputs

| Input | Identity |
| --- | --- |
| design.md | 8f3a7028c954f9195fd95754d014c6fbe08f57cc |
| spec.md | 080145f1fb1448ada66eadbbdc8fccdee561b25a |
| plan.md | c50e87a8d22cdf198f14b10c264579591326abdb |
| research.md | 26c9ebef1d23c487887db4a165f140a49d31f8bd |
| data-model.md | c68291b2182bd34d700e5764e4e055a5594094c8 |
| quickstart.md | ace2cdc07f74f7fa2bab9a2fdaa23d2fb479e03b |
| contracts/asking-inventory.md | 120545802f4b0129639241799e0cf97f7da655a6 |
| contracts/narrative-coherence.md | 1a98a144bc7145fb9181b56d61d8d3a986b55233 |
| contracts/information-prioritization.md | 965ce34d9523afbcccc6be7f0d9a8f077c212fa3 |
| agreed-scope.md | fd4312b2188b0b83603c014039abf79e68a3b1c7 |
| docs/architecture/shared-communication-standard.md | 35cacb2d71cc4536111fe06fee2fea0bbf268320 |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |

## Policy

`docs/architecture/testing-policy.md` applies. The change alters agent-facing behavior, so it gets no exemption. Each new check is committed failing before the inventory, links, or guide text that make it pass. The change edits `wfctl/agents/`, so `uv run wfctl install-skills` and an exercise of the changed guide also run. The five `wfctl verify` commands and the six required checks still run.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | FR-005, FR-006, AC10, US2 scenarios 1 and 2 | A shipped skill folder or command file with no inventory entry fails the test and is named, and an entry with no file fails and is named | unit | planned | C1, C2 |
| O2 | FR-007, AC11, US2 scenario 3 | A skill marked as asking with no link, no linking wrapper, and no exception fails | unit | planned | C3 |
| O3 | FR-013, AC5, US2 scenario 4 | A skill whose named wrapper links passes, and the wrapper must itself link | unit | planned | C4 |
| O4 | FR-008, US2 scenario 5 | An exception with no issue number fails | unit | planned | C5 |
| O5 | FR-009, AC11 ("Any exception requires the maintainer's approval"), US2 scenario 6 | An exception missing from `origin/main`'s inventory fails, and an unreadable `origin/main` fails rather than skips | unit | planned | C6, C7 |
| O6 | FR-010, US2 scenarios 7 and 8 | An exception on a linking skill fails, and a skill that lost its link with no exception fails | unit | planned | C8, C3 |
| O7 | FR-011, US2 scenario 9 | An entry marked as not asking whose file mentions asking fails unless its reason explains the mention | unit | planned | C9 |
| O8 | US2 scenario 10 | A link to the wrong path still fails | unit | reused | C10 |
| O9 | FR-012, AC11 | The real inventory passes every rule against the real bundle, and each exception names an issue in `#<n>` form | integration | planned | C11 |
| O26 | SC-002, spec.md Clarifications Q2, answered: PR-012 | No exception sits on a skill that no other open branch owns, checked by reading each exception's issue against the owner list before the PR opens. The human reviewer repeats the check during PR review for every exception, and for an exception whose issue changed on the branch (a handover) the check covers the new issue. The automated check confirms only the `#<n>` form | walkthrough | planned | C23 |
| O10 | AC11 | Every link resolves in an installed project | integration | reused | C12 |
| O11 | FR-001, FR-003, agreed scope § Shared defaults criterion 1, US3 scenarios 1 and 2 | The guide states the six required items before any default, and the defaults name three depths, drill-down, and that they never remove required information | unit | planned | C13 |
| O12 | FR-002, AC1 | The guide states the outcome for each of the six #1267 replies | unit | planned | C14 |
| O13 | FR-004, US3 scenario 3 | Each example in the guide comes from #1038, #1175, or a sanitized PFMS case | walkthrough | planned | C15 |
| O14 | US3 scenario 4, AC13 | The guide points findings and scope at `resolving-engineering-findings`, and no changed caller copies the guide's rules | unit | reused | C16, C15 |
| O15 | FR-014, agreed scope § Shared defaults criterion 2, US4 | The README has one paragraph under "What it adds" that promises no identical output and names no customization control | unit | planned | C17 |
| O16 | AC1, AC2, AC9, SC-003, SC-004, FR-016 | Each of the six replies is graded against recorded transcripts, the next action is compared with the expected outcome, an out-of-scope attempt counts as a failure, and each case records the revision or is marked unverified | walkthrough | planned | C18 |
| O17 | AC4 | The evaluation shows before and after wording with the decision each original question needed | walkthrough | planned | C18 |
| O18 | AC7 | The evaluation records clarification overhead and decision quality with evidence limits, and missing observations read as unknown | walkthrough | planned | C18 |
| O19 | FR-015 | No approval, stop, or security rule changes. The existing authority and guard tests show the code's rules still hold, and the C15 and C20 reads show the new guide text and the record leave those rules as they are (PR-009) | unit | reused | C19, C15, C20 |
| O20 | AC3, E1 answered | The maintainer approves the method once, during PR review. The answer settles the approach only, so AC3 stays open until then | walkthrough | escalated | E1 |
| O21 | AC6, AC12, E2 answered | Stays explicitly unverified, with no paid run: live walkthroughs show newly integrated callers surface behavior, impact, alternatives, and required authority | walkthrough | escalated | E2 |
| O22 | AC8, E3 answered | Caller owners agree on integration order, and the maintainer records the priority on the #1155 roadmap | walkthrough | escalated | E3 |
| O24 | US2 scenario 8, plan.md § Changes after the first plan review item 1 | An entry with `asks = true` on `main` and `false` on the branch fails unless the file holds no backstop phrase and no link, whatever `why` says, and a new entry with `asks = false` fails when its file holds a backstop phrase, unless its `why` contains the matched phrase and explains the mention (PR-039) | unit | planned | C21 |
| O25 | FR-013, AC5 | Every upstream-derived skill, the 13 whose `SKILL.md` names its upstream source, holds no link to the guide, each one that asks names a `reached_through` file that does, and the branch leaves every upstream-derived file unedited | unit | planned | C22, C35 |
| O27 | testing-policy.md (changes under `wfctl/agents/`), Policy | After `uv run wfctl install-skills --agent claude`, the installed guide opens from each linking skill, and one question written by following it carries the six required items | walkthrough | planned | C24 |
| O28 | AC10, plan.md § Changes after the first plan review item 2 | An asking entry with no `types`, or with a type outside `decision`, `recommendation`, `comprehension`, and `approval`, fails | unit | planned | C25 |
| O23 | agreed scope § Shared defaults criterion 1 | The accepted record separates required information from defaults and includes the clarity guidance | walkthrough | planned | C20 |
| O29 | FR-017, FR-003, US3 scenario 5, answered: PR-036 | The guide's second shipped-default section is the approved narrative coherence text, word for word, and the organization section doesn't repeat the overview, objective check, or business-objective rule it took over, verbatim or reworded | unit | planned | C26, C36 |
| O30 | FR-018, SC-006, US3 scenario 6 | Graded on the reply as a whole, a reader can follow it from what the work is for to the decision without working out how the facts connect. Purpose and the immediate workflow obstacle are graded separately, and a reply that conveys only the obstacle fails, as does one with every fact but a missing connection | walkthrough | planned | C27, C24 |
| O32 | FR-019, E3 answered | One consolidated table lists each outstanding skill with its owning issue and adoption status, generated from the inventory so it can't drift from it, and every exception in the inventory appears in it, and the PR body carries the table | unit | planned | C30, C31 |
| O33 | FR-020, FR-018, E2 answered | Evidence reused from #1267 counts only when #1267 has released it and its tested behavior, revision, and evaluation conditions match this delivery's, each reuse records its release status and all three, and every remaining gap is listed apart from the passes (PR-030) | walkthrough | planned | C29 |
| O34 | FR-020, E2 answered | The PR body refers to #1181 without a closing keyword, and lists each criterion that is still open or unverified | walkthrough | planned | C31 |
| O31 | FR-018, SC-006, US3 scenario 7 | A simple question or a familiar situation gets a direct answer, with no background, repeated context, or structure it doesn't need | walkthrough | planned | C28, C24 |
| O35 | FR-021, FR-003, US3 scenario 8, answered: PR-036 | The guide's first shipped-default section is the approved information prioritization text, word for word, and neither the coherence section nor the organization section repeats the step or the rule it took over, verbatim or reworded | unit | planned | C32, C36 |
| O36 | FR-022, SC-007, US3 scenario 9, answered: PR-037 and PR-038 grading corrections | Without scanning the entire response, reading the opening and the closing decisions, a grader names what matters, why it matters, and what needs the user. A reply that lists facts without ranking them, lets unrelated maintenance interrupt the decision explanation, narrates the agent's activity, quotes workflow instructions instead of their effect, or puts a workflow constraint or approval request ahead of the objective it serves fails | walkthrough | planned | C33, C24 |
| O37 | FR-022, FR-001 | Ranking never removes a required item: a reply that ranks well but leaves out a risk, cost, or uncertainty material to the decision, or any item on the always-visible list, fails. A minor concern deferred to a follow-up doesn't fail it | walkthrough | planned | C34 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: a fake bundle with a skill folder and a command file absent from the inventory fails and names both | O1 | yes |
| C2 | new: an inventory entry whose file is gone fails and names the entry | O1 | yes |
| C3 | new: an asking skill with no link, wrapper, or exception fails, including one that linked before and lost its link | O2, O6 | yes |
| C4 | new: a skill reached through a linking wrapper passes, and through a wrapper with no link fails | O3 | yes |
| C5 | new: an exception with an empty value or no `#<n>` form fails | O4 | yes |
| C6 | new: an exception absent from the `main` inventory text fails, and one present passes | O5 | yes |
| C7 | new: when `origin/main` can't be read, the check fails and names the fetch command | O5 | yes |
| C8 | new: an exception on a skill whose file already links fails | O6 | yes |
| C9 | new: an entry marked as not asking whose file says `wfctl ask`, `AskUserQuestion`, "ask the user", or "ask the maintainer", in any case, fails unless its `why` contains the matched phrase, and a near-miss such as "the task" passes (research R5) | O7 | yes |
| C10 | tests/test_asking_rules.py::test_a_link_to_the_wrong_place_is_reported | O8 | |
| C11 | new: the real inventory against the real bundle passes every rule, and each exception names an issue in `#<n>` form. Ownership of that issue is checked in the PR review, per the clarification | O9 | yes |
| C12 | tests/test_asking_rules.py::test_every_link_opens_the_rules_in_an_installed_project | O10 | |
| C13 | new: the guide lists the six required items in a section before the defaults, and the guide and the record carry the maintainer's minimum decision context wording verbatim. The defaults part states that the defaults never remove the required information, holds an organization section and a detail section naming the three depths and drill-down, and ends with the clarity section, whose heading and body match the clarity rule in plan.md § Guide source text word for word (PR-013) | O11 | yes |
| C14 | new: the guide states each of the six reply outcomes | O12 | yes |
| C15 | walkthrough: read the guide's examples against their source issues, the changed callers for copied rules, and the new guide text for any change to what needs approval, when an agent stops, or a security rule, expecting none (PR-009) | O13, O14, O19 | |
| C16 | tests/test_asking_rules.py::test_the_rules_leave_findings_and_scope_to_their_own_skill | O14 | |
| C17 | new: the README's "What it adds" section has exactly one paragraph naming the shared guidance for explaining decisions, and that paragraph contains neither "customiz" nor "override", since either would advertise a control #1338 hasn't shipped. A sentence saying replies may differ, or that the guidance promises no identical output, passes. A promise of identical output is judged in C15's read, since no phrase check can tell a promise from its denial (PR-009) | O15 | yes |
| C18 | walkthrough: grade the #434 baseline, the 12 #1267 answers, and the #1181 evaluation folders against the six replies, recording revision, next action, outcome, and evidence limits in `evaluation/grading.md`, with C5 and C8 graded in the state folder and named by ID only | O16, O17, O18 | |
| C19 | the full test suite, including the existing authority and guard tests, passes unchanged | O19 | |
| C20 | walkthrough: read `shared-communication-standard.md` against the criterion | O23 | |
| C21 | new: against a fake `main` inventory, a flip to `asks = false` with the phrase moved into `why` and the link dropped fails, a flip where the file no longer asks passes, and a new `asks = false` entry whose file says "ask the user" and whose `why` doesn't name the phrase fails (PR-039) | O24 | yes |
| C22 | new: in a fake bundle, a link added to an upstream-derived `SKILL.md` fails, and on the real bundle every upstream-derived skill that asks passes only through its `reached_through` file | O25 | yes |
| C23 | walkthrough: for each exception, open its issue with `wfctl issue view` and confirm it's open and its branch owns the skill, recording each result in the PR body's validation section. Mark each exception whose issue differs from `origin/main`'s inventory as a handover, naming the old and new issue. The PR body asks the human reviewer to confirm each owning issue during PR review, and the PR doesn't merge until they do (PR-012) | O26 | |
| C24 | walkthrough: run `uv run wfctl install-skills --agent claude`, open the installed guide from three linking skills, write one sample question by following it, and check the question against the six required items. Then write two sample replies by following the installed guide, one asking about a review round on unfamiliar work and one answering a simple question in a familiar discussion, and grade the first with C27's and C33's rubrics and the second with C28's over-explaining check, recording the guide revision (PR-017). The grading runs in a fresh-context subagent that sees only the reply and the rubric, never the session that wrote it, so "from the reply alone" is tested. If no fresh context is available, the self-grade is recorded as an evidence limit in `evaluation/grading.md` and the row doesn't count as a pass (PR-035) | O27, O30, O31, O36 | |
| C25 | new: an asking entry with no `types` fails, one with `types = ["guess"]` fails, and one with `types = ["decision"]` passes | O28 | yes |
| C26 | new: the guide holds the approved section from `contracts/narrative-coherence.md` word for word, as the second section after the required items. The compared text runs from the `Make the explanation hold together` heading through the line before the contract's second `---`, so the preamble and the `## Failure case` aren't compared. The heading's level may change when the section nests under a defaults heading, and its words may not (PR-015). The phrase checks below catch verbatim copies only, and C36 reads for a reworded one (PR-032). The organization section doesn't contain the overview, objective-check, or business-objective text the coherence section took over. The test fails if any section other than the coherence section contains, case-insensitively, "immediate orientation", "original objective", "business objective when", or "what we are trying to accomplish", the phrases that open those three texts in plan.md § Guide source text, so a copy that keeps one of them fails (PR-014). This shows the guide says it, not that agents do it | O29 | yes |
| C27 | walkthrough: in `evaluation/grading.md`, grade each recorded reply as a whole with two separate questions, what the work is intended to achieve and what blocks it now, plus the maintainer's six Reply 02 questions for a reply asking about review rounds. Pass rule: the grader answers every question from the reply alone and quotes the line that answers it. A question that needs a fact from outside the reply, or a link the reader has to work out, fails the reply, and so does answering only the obstacle question. Reply 02 is the named known failure: it's graded under this rubric, and its expected result is a fail on the purpose question and on the six questions, as the maintainer's reading of 2026-12-21 reports. Each graded row records the guide revision in force, or `before this delivery`. Reply 02 is named by ID and graded only under this delivery's rubric, so no #1267 score or unreleased result is used, and #1267's replies, criteria, answer keys, and observations stay unchanged (PR-016). To show they stay unchanged, the grader records `git -C <spec store> diff --stat` over #1267's `evaluation/` folder before and after grading, and any change fails the case (PR-024) | O30 | |
| C29 | walkthrough: for each #1267 result considered for reuse, record whether #1267 has released it, and its tested behavior, revision, and evaluation conditions beside this delivery's in `evaluation/grading.md`. Count it only when it's released and all three match (PR-030), and list each criterion still lacking evidence in a separate gaps table, never as passed | O33 | |
| C30 | new: the outstanding-integrations table built from the inventory lists exactly the entries carrying an exception, each with its issue and an adoption status of `pending owner`, and a fake inventory with one exception removed drops that row. The status is the label for the data model's one present state, "while its owner hasn't added the link" (`data-model.md § State changes`), so every row carries it (PR-023). A missing inventory file, or one that fails TOML parsing, makes the script exit non-zero with a message naming the file, rather than print an empty table that would read as adoption complete (PR-022) | O32 | yes |
| C31 | walkthrough: before the PR opens, search the PR body and every commit message on the branch (`git log origin/main..HEAD`) case-insensitively for any of GitHub's nine closing keywords, close, closes, closed, fix, fixes, fixed, resolve, resolves, and resolved, followed by an optional colon and then #1181, `<owner>/<repo>#1181`, or the issue's URL, and find none (PR-018, PR-033). The template's seeded `Closes #` line is replaced, not filled in. Check that AC3, AC6, AC8, AC12, and every gap from C29 are listed as open or unverified. Then run `.github/scripts/asking_exceptions.py` at the PR's head and check the body carries its table row for row (PR-019) | O34, O32 | |
| C28 | walkthrough: grade at least one recorded simple question and one reply in a familiar ongoing discussion for over-explaining: background the user already had, repeated context, or headings the question didn't need. A case with no recorded transcript is marked unverified | O31 | |
| C32 | new: the guide holds the approved section from `contracts/information-prioritization.md` word for word, from its `## Decide what deserves the user's attention` heading through its closing sentence, as the first section after the required items, so the `## Evaluation` part and the preamble aren't compared. The heading's level may change when the section nests under a defaults heading, and its words may not (PR-015). The phrase checks below catch verbatim copies only, and C36 reads for a reworded one (PR-032). The test fails if any other section contains, case-insensitively, "keep to the decision at hand" or "narrate", so the coherence step and the presentation clarification's item 6 appear only in the prioritization section. This shows the guide says it, not that agents do it | O35 | yes |
| C33 | walkthrough: in `evaluation/grading.md`, grade each recorded reply without scanning the entire response: the grader reads the opening paragraph and the closing decisions only, and answers three questions, what matters, why it matters, and what needs the user. Pass rule: the grader answers all three and quotes the line from those two parts that answers each. The reply also fails when it lists facts without ranking them or drawing a conclusion, when unrelated maintenance such as housekeeping or an environment warning interrupts the decision explanation, when it narrates the agent's activity or quotes a workflow instruction instead of its effect, or when a workflow constraint or approval request comes before the objective it serves. The grader quotes the line for each failure. Reply 02 is the named known failure on the maintenance question, since an ignore-file change, missing Claude hooks, and a session note interrupt its review decision. Each row records the guide revision in force, or `before this delivery`, and the same limits on #1267's material as C27 apply | O36 | |
| C34 | walkthrough: for each reply that passes C33, check it against the always-visible list in plan.md § Guide source text, presentation clarification item 5. A reply that left out a risk, cost, or uncertainty material to the decision, or any item on that list, fails, whatever its ranking. A minor concern that doesn't change the decision and is left for a follow-up isn't a failure. The named known failure is a seeded variant: the first C24 sample reply with its sentence on the remaining risk removed, which is expected to fail even though its ranking is unchanged (PR-034) | O37 | |
| C35 | walkthrough: before the PR opens, run `git diff origin/main --stat` over the 13 upstream-derived skill folders and expect no change, since an edit there that isn't a link passes C22 and is reverted by the next upstream pull (PR-020) | O25 | |
| C36 | walkthrough: before the PR opens, read the organization and detail sections against coherence steps 1 and 5, the business-objective rule, and prioritization items 4 and 5, and fail on any sentence that restates one of them in other words, such as "leave out updates on routine activity" (PR-032) | O29, O35 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C9 tests the asking phrases and a near-miss, and C10 the wrong-path forms. The guide and README checks pin text too: C13 the clarity section word for word, C14 the six reply outcomes, C17 the README paragraph count and its two control words, C26 and C32 the two approved sections word for word with their heading level free, and C31 the closing keywords with an optional colon and the `<owner>/<repo>` form. A reworded copy passes C26 and C32, so C36 reads for one, and a promise of identical output passes C17, so C15 reads for one (PR-009) |
| P2 silence reads as success | C7, since a missing `origin/main` fails rather than skips, and C30, since a missing or malformed inventory fails the table script rather than print an empty table (PR-022) |
| P3 presence stands in for the condition | C4, since a named wrapper must itself link, and C8 |
| P4 two components compute the same fact and disagree | C12, which checks links in the installed tree as well as the source |
| P5 a gate trusts an input the gated actor can change | C6, which reads exceptions from `main`, not the branch. A branch can still edit the test, and the review panel and the maintainer see that diff |
| P6 a fallback inherits other state | no: the check has no fallback |
| P7 a shipped step can't be invoked | C12 installs and resolves every link an agent follows |
| P8 second host behaves like the first | no: the check reads files and runs the same on every host. Whether Codex or Bob agents follow the guide is part of E2 |
| P9 install leaves state behind | no: the change adds no install state |
| P10 a malformed value crashes | C5 covers an empty exception. A malformed inventory fails TOML parsing with its own message |
| P11 instructions contradict the environment | C12 and C15 |

## Escalations

- E1  AC3 needs the maintainer to approve the consolidated method. Decides: maintainer. Held: the PR names it, and the criterion stays open until approval.
- E2  AC6 and AC12 need live walkthroughs, and no paid or live run is approved. Decides: maintainer. Held: recorded as unverified, separate from the static checks.
- E3  AC8 needs each caller owner's agreement and a roadmap entry on #1155. Decides: maintainer and the owning branches. Held: each skill they own keeps an exception naming its issue.

## Assumptions

- Grading recorded transcripts gives evidence for AC1, AC2, and AC9 without a live run. A case with no recorded transcript is marked unverified.
- CI's test job checks out the full history, so `origin/main` is readable there.
- A skill folder under `wfctl/agents/skills/` and a file under `wfctl/agents/commands/` are the full set of shipped asking surfaces. `_lib` is shared code, not a skill, and gets an entry marked as not asking.

## Completion criteria

- Every `planned` case passes, and each `yes` case was seen failing first.
- C18 records the revision and evidence limits for each graded case.
- C23 records each exception's owner check in the PR body, marks each handover, and the human reviewer has confirmed each owning issue in the PR review.
- C24 ran after the last change under `wfctl/agents/`.
- C35 and C36 ran before the PR opened.
- A full `wfctl verify` passes at the branch's head, covering the test suite, ruff, mypy, the import check, and the release note check, and the PR's six required checks pass: `test (3.11)`, `test (3.13)`, `wheel`, `lint`, `release-note`, and `review` (PR-021).
- E1, E2, and E3 are answered (2026-12-21). O20 stays open until the maintainer's PR review, and O21 stays unverified.
- The PR body names #1181 without a closing keyword, and lists each unverified criterion.

## Assessment

Verdict: gaps

- TR-023 (MINOR) C6 doesn't show that an exception keeping its key with a changed issue passes, which is how data-model.md rule 4 records an approved handover.
- TR-024 (MINOR) P6 says the check has no fallback, but a readable `main` with no inventory accepts every exception, and no case shows that path is limited to an absent file.

Reviewed: test-plan.md (planned part) 3499c4232457699314e77b2206800d6a3c3982c2 on 2026-12-21T03:40Z

## Open clarifications

- PR-037 and PR-038 answered: maintainer: "I approve both proposed grading corrections, including "without scanning the entire response" and explicitly evaluating whether unrelated maintenance interrupts the decision explanation." (chat with the agent, 2026-12-21).
- PR-036 answered: maintainer: "I approve the final information prioritization and narrative coherence sections as written. They capture my intent: concise communication that enables me to judge whether the proposed work is worthwhile, not merely whether the technical approach is acceptable. No additional wording is necessary." (chat with the agent, 2026-12-21)
- PR-012 answered: maintainer: "I accept the exception ownership handover approach, provided the ownership change remains visible, traceable and associated with a valid owning issue. The existing safeguards against silently adding exceptions must remain intact." Then: "I also accept manual verification of the exception's owning issue during PR review. Make that verification an explicit review obligation." (chat with the agent, 2026-12-21). O26 and C23 carry it.
- PR-036 earlier partial answer: maintainer: "I approve the direction of both sections and authorize resolving the 20 minor findings in one consolidated pass, provided the corrections remain within the agreed scope and introduce no new policy or architectural decisions. Before recording final wording approval, show me the complete current versions of both the information prioritization and narrative coherence sections." (chat with the agent, 2026-12-21). The wording stays open.
- E1 answered: maintainer: "I will approve the consolidated communication method once during PR review. This decision approves the review approach, not the final method itself." (chat with the agent, 2026-12-21)
- E2 answered: maintainer: "Keep both criteria explicitly unverified. No paid evaluation runs are authorized. Reuse applicable evidence from #1267 where the tested behavior, revision and evaluation conditions match. Identify any remaining verification gaps separately. Do not count deferred verification as passed or close #1181 while its outstanding acceptance criteria remain unresolved." (chat with the agent, 2026-12-21)
- E3 answered: maintainer: "Approve the temporary exceptions for skills owned by other active branches. Retain the previously agreed safeguards against new exceptions, regressions and unclassified skills. Provide a consolidated inventory showing each outstanding skill, its owning issue and its adoption status. I will handle the priority update to the #1155 roadmap. The remaining integrations must stay visible and accountable until adoption is complete." (chat with the agent, 2026-12-21)

## Implementation

Coverage: no branch coverage applies, since the branch changes no Python under `wfctl/`. The tests below are in `tests/test_asking_rules.py`, and the full suite passed at 81c167c4 (13433 passed).

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_asking_rules.py::test_a_file_with_no_entry_and_an_entry_with_no_file_are_both_named | failed at 910e86b9: `assert _broken(failures, "skills/new-skill", "rule 1")`; passes at 81c167c4 |
| C2 | tests/test_asking_rules.py::test_a_file_with_no_entry_and_an_entry_with_no_file_are_both_named | failed at 910e86b9: `assert _broken(failures, "skills/new-skill", "rule 1")`; passes at 81c167c4 |
| C3 | tests/test_asking_rules.py::test_a_skill_that_asks_needs_a_link_a_wrapper_or_an_exception | failed at 910e86b9: `assert _broken(failures, "skills/asker", "rule 2")`; passes at 81c167c4 |
| C4 | tests/test_asking_rules.py::test_a_skill_reached_through_a_wrapper_passes_only_when_the_wrapper_links | failed at 910e86b9: `assert _broken(failures, "skills/other", "rule 2")`; passes at 81c167c4 |
| C5 | tests/test_asking_rules.py::test_an_exception_names_one_issue | failed at 910e86b9: `assert _broken(failures, "skills/asker", "rule 3")`; passes at 81c167c4 |
| C6 | tests/test_asking_rules.py::test_an_exception_must_already_be_on_main | failed at 910e86b9: `assert _broken(failures, "skills/new", "rule 4")`; the fetch-command assert added at 0d47d16a failed there; passes at 81c167c4 |
| C7 | tests/test_asking_rules.py::test_an_unreadable_main_fails_and_names_the_fetch | failed at 910e86b9: the assert that a failure line names `git fetch origin +refs/heads/main:refs/remotes/origin/main`; passes at 81c167c4 |
| C8 | tests/test_asking_rules.py::test_an_exception_on_a_skill_that_links_fails | failed at 910e86b9: `assert _broken(failures, "skills/linked", "rule 5")`; passes at 81c167c4 |
| C9 | tests/test_asking_rules.py::test_a_skill_marked_as_not_asking_explains_any_asking_phrase | failed at 910e86b9: `assert _broken(failures, "skills/quiet", "rule 6")`; widened after three code reviews each found a file that asks with a phrase outside the fixed list: new phrase cases failed at 0d47d16a, 16ccb034, and 74b63370, and rule 6 now matches every form of "ask" with the word after it (research R5); passes at 81c167c4 |
| C10 | tests/test_asking_rules.py::test_a_link_to_the_wrong_place_is_reported | reused, unchanged; passes at 81c167c4 |
| C11 | tests/test_asking_rules.py::test_the_shipped_inventory_passes_every_rule | failed at 83ca813f: `assert _INVENTORY.is_file()`, then on 36 rule 2 lines until the links landed in d82d96bb; passes at 81c167c4 |
| C12 | tests/test_asking_rules.py::test_every_link_opens_the_rules_in_an_installed_project | reused, unchanged; passes at 81c167c4 |
| C13 | tests/test_asking_rules.py::test_the_guide_states_the_required_information_before_the_defaults | failed at 80bd1843: `assert _DEFAULTS in headings`; passes at 81c167c4 |
| C14 | tests/test_asking_rules.py::test_the_guide_says_what_each_kind_of_answer_approves | failed at 80bd1843: `assert outcome in _flat(...)`; passes at 81c167c4 |
| C15 | walkthrough: guide examples, changed callers, approval and stop rules | ran at 9de0dfd0: the guide's examples are unchanged since fd24a100, which removed the unsourced export example, so they are the ones read against #1038, #1175, and the PFMS cases there. The guide's later edits change items 1, 3, and 5, add item 6, and narrow organization item 1, and none of them adds an example. Every caller changed since 81c167c4 adds a path to its link line, except three. The analyze wrapper's filing step copied the guide's "don't read a yes to one as a yes to another" at fbf45646, so this check failed there. cc3f1d15 added the failing test, and 20ac4bf7 replaced the copy with a pointer to the guide's item 4. Both review groups' run 007 found that pointer ambiguous, since the guide has several lists with an item 4, and 9de0dfd0 names the rule "Which approvals stay separate" instead, with its failing test 57b420b0. The orchestrate skill now says what a hold means before wfctl's line, and start-session step 6 reads the guide before the briefing, and neither copies a guide rule. No new text changes what needs approval, when an agent stops, or a security rule: item 1 now says why a decision is the user's, item 5 says to tell the user you'll wait, and item 6 adds required context. Pass |
| C16 | tests/test_asking_rules.py::test_the_rules_leave_findings_and_scope_to_their_own_skill | reused, unchanged; passes at 81c167c4 |
| C17 | tests/test_asking_rules.py::test_the_readme_describes_the_shared_guidance_once_and_promises_no_control | failed at 6ece1e7f: `assert len(about) == 1` (0 == 1); passes at 81c167c4 |
| C18 | walkthrough: grade the recorded replies in `evaluation/grading.md` | graded in `evaluation/grading.md` before the review fixes; not rerun at 81c167c4. Every graded transcript was recorded before this delivery, and the rubric grades the reply text, not the guide, so a rerun grades the same text against the same rubric. Checked at 81c167c4 before leaving it: the rubric rows in this plan, `evaluation/grading.md`, and every graded transcript source are unchanged since the grading (spec store f56da569), and Reply 02, the one untracked source, was last changed before the grading. The maintainer decided on 2026-12-21 to leave it not rerun, on the condition that those inputs are unchanged. Its earlier result isn't fresh verification of this implementation, so it stays unverified at 81c167c4. Decides: maintainer |
| C19 | the full test suite | reused, unchanged; passes at 81c167c4: 13433 passed, 1 skipped, 22 xfailed |
| C20 | walkthrough: `shared-communication-standard.md` against the criterion | ran at 9de0dfd0: the record separates the required information from the shipped defaults and names clarity as a default. The 2026-12-21 amendment adds minimum decision context as the sixth required item, says it leaves presentation to the defaults, and carries an `amended` Log line and the acceptance after it. Pass |
| C21 | tests/test_asking_rules.py::test_an_entry_can_stop_asking_only_by_no_longer_asking | failed at 910e86b9: `assert _broken(failures, "skills/flipped", "ratchet")`; passes at 81c167c4 |
| C22 | tests/test_asking_rules.py::test_an_upstream_skill_gets_its_link_through_a_wrapper | failed at 910e86b9: `assert _broken(failures, "skills/vendored", "upstream")`; the real-bundle half is C11 with the `upstream` rule; passes at 81c167c4 |
| C23 | walkthrough: each exception's owning issue | ran at 9de0dfd0: #1246 (opening-a-change and its command), #1041 (plan-walkthrough and its command), and #1298 (plan-review, speckit-implement, and its command) are all open, and the seven exceptions are unchanged since 81c167c4. `origin/main` has no inventory, so no exception is a handover. The PR body asks the human reviewer to confirm each owning issue. Pass |
| C24 | walkthrough: installed guide, sample question, two graded sample replies | regraded on 2026-12-21 against the final guide (blob 9002e06a, commit 33405bf0) in `evaluation/grading.md` § C24 and C34 samples, rounds 2 and 3. A fresh-context writer produced the replies from a fact sheet and the installed guide, and separate fresh-context graders graded them, with first-reading understanding (U1 - U4) graded apart from the six required items. Round 2 found that items 1, 3, and 5 didn't say what the reply states, fixed in 33405bf0 with its failing test 5b60c070. Round 3: Reply A passes U, R, C27, C33, and C34. Reply B passes C28. The push question passes R and C34 but fails U1, since it never says what #1181 is for. Graders disagreed on R3 for a multi-option reply. Result: pass for the review-round reply and the simple question, fail on U1 for the push question, recorded as is. The earlier round, kept for history: graded at fd24a100 (guide blob a8e4d667); not rerun at 81c167c4. The guide changed once after the grading: 3c530fb5 removed one clause from organization item 1, which said the business objective and material risks, costs, or uncertainty appear when relevant (current blob 267bd21b). The same requirement still stands in prioritization item 6 and the always-visible list, and end-session, pre-open, and the `speckit.specify` command are unchanged since fd24a100. So the samples were written under a guide that differs by that one clause, and the maintainer's condition for leaving the case, unchanged instructions, isn't met in full. The PR body says so. Its earlier result isn't fresh verification of this implementation, so it stays unverified at 81c167c4. Decides: maintainer |
| C25 | tests/test_asking_rules.py::test_an_asking_entry_names_its_question_types | failed at 910e86b9: `assert _broken(failures, "skills/asker", "types") is broken`; passes at 81c167c4 |
| C26 | tests/test_asking_rules.py::test_the_coherence_section_is_the_approved_text_and_nothing_repeats_it | failed at 80bd1843: `assert dict(guide).get(heading) == _approved(heading)`; passes at 81c167c4 |
| C27 | walkthrough: grade each recorded reply as a whole | graded in `evaluation/grading.md`; not rerun at 81c167c4, for C18's reason, after the same check of its inputs, and under the same decision by the maintainer. Its earlier result isn't fresh verification of this implementation, so it stays unverified at 81c167c4. Decides: maintainer |
| C28 | walkthrough: grade recorded replies for over-explaining | graded in `evaluation/grading.md`; not rerun at 81c167c4, for C18's reason, after the same check of its inputs, and under the same decision by the maintainer. Its earlier result isn't fresh verification of this implementation, so it stays unverified at 81c167c4. Decides: maintainer |
| C29 | walkthrough: reuse of #1267 evidence | graded in `evaluation/grading.md`; not rerun at 81c167c4, for C18's reason, after the same check of its inputs, and under the same decision by the maintainer. Its earlier result isn't fresh verification of this implementation, so it stays unverified at 81c167c4. Decides: maintainer |
| C30 | tests/test_asking_rules.py::test_the_exceptions_table_lists_exactly_the_skills_still_owed_a_link | failed at 9d3be424: `assert full.returncode == 0` and `assert str(inventory) in result.stderr` (script missing); passes at 81c167c4 |
| C31 | walkthrough: closing keywords, open criteria, and the exceptions table in the PR body | ran at 9de0dfd0: none of the 43 commits carries a closing keyword for #1181. The drafted PR body, `pr-body-r2.md`, refers to #1181 as "Refs #1181" with no closing keyword, lists each open or unverified criterion (AC1, AC2, AC3, AC4, AC6, AC7, AC8, AC9, AC12) and each grading check not rerun, and carries every line of the table `.github/scripts/asking_exceptions.py` prints from the inventory. Pass |
| C32 | tests/test_asking_rules.py::test_the_prioritization_section_is_the_approved_text_and_comes_first | failed at 80bd1843: `assert dict(guide).get(heading) == _approved(heading)`; passes at 81c167c4 |
| C33 | walkthrough: what deserves the user's attention | graded in `evaluation/grading.md`; not rerun at 81c167c4, for C18's reason, after the same check of its inputs, and under the same decision by the maintainer. Its earlier result isn't fresh verification of this implementation, so it stays unverified at 81c167c4. Decides: maintainer |
| C34 | walkthrough: nothing required left out | regraded on 2026-12-21 against the final guide (blob 9002e06a, commit 33405bf0), in `evaluation/grading.md` § C24 and C34 samples, rounds 2 and 3. A fresh-context grader that never saw the full reply graded the seeded variant (round 3's Reply A without its two remaining-risk sentences), and the variant fails as expected. Round 3's Reply A and push question pass. The transcript half is unchanged and keeps C18's reason. Limits: one sample per reply, one grader per reply. Not rerun at 9de0dfd0, since the guide the samples were written from is still blob 9002e06a there, and a rerun would grade new samples from the same text. Whether that result counts for this head is the maintainer's to accept. Decides: maintainer |
| C35 | walkthrough: the 13 upstream-derived skill folders | ran at 9de0dfd0: `git diff origin/main --stat` over the 13 folders prints nothing. Pass |
| C36 | walkthrough: organization and detail sections against the rules they took over | ran at 9de0dfd0: the detail section is unchanged since 3c530fb5, and organization item 1 changed in c2439fca. Its new sentence says a progress report or a simple answer needs no invented problem or recommendation. That sentence limits item 1's own rule that a reply states the problem, and it doesn't restate coherence step 1's "don't invent a problem to justify the work", which is about how a reply opens. No sentence in the organization or detail section restates coherence steps 1 or 5, the business-objective rule, or prioritization items 4 or 5. Pass |

### Gaps

The analysis ran and found none. The one new production script, `.github/scripts/asking_exceptions.py`, runs only as a subprocess, so coverage can't trace it. Its three decisions each have a test: the default path and the path argument in C30's first test, and a missing or malformed file in C30's second, which checks the exit code and that the message names the file.

### Walkthrough notes

- C15, at fd24a100: the failed-export example had no recorded source. It shipped in bb6a460d, from none of #1038, #1175, or a PFMS case, so fd24a100 removed it.
- C24, at fd24a100 (blob a8e4d667): the installed guide matches the source and opens from end-session, pre-open, and the `speckit.specify` command. The sample question carries all five required items. That's a self-check by the writing session, so it's recorded as an evidence limit. A fresh-context subagent graded the two replies. Reply A (a review round on unfamiliar work) fails C27 on Q3, since no line says what the fix is or that it's central to the delivery. The grader called that borderline. It passes C33, and passes C34 with one caveat: the cost is given as 15 minutes of reviewer time, with no token figure. Reply B (a simple question) passes C28. After 3c530fb5, the skills were installed again and the guide still matches. The change only removed a clause, so the samples weren't regraded.
- C34 seeded variant: Reply A with its remaining-risk paragraph removed fails on the missing material risk, as expected.
- C18, C27, C28, C29, C33, C34: graded in `evaluation/grading.md`, with C5 and C8 graded in the state folder.
- C36, at 3c530fb5: organization item 1 said the business objective appears "when they're relevant". That restated coherence step 1 in a weaker form, so 3c530fb5 removed it.

### Decisions in the changed code

- The start-session folder counts as linking because it holds the guide.
- resolving-engineering-findings links through `references/agreed-scope.md` under the folder rule, so rule 5 forbids an exception for it. Research R4 listed one, and the inventory carries none.
- speckit-implement carries #1298 too, since its wrapper is #1298's and doesn't link. The wrapper commands of excepted skills (`opening-a-change.md`, `plan-walkthrough.md`) carry their own exceptions, since rule 2 needs the file it reaches to link.
- The approved sections are pinned in `tests/asking_approved_sections.md`, since CI can't read the spec folder.
- `_main_inventory` reads two forms of git's missing-path message as "no inventory on `main`" and treats every other failure as unreadable. TR-024 notes that a readable `main` with no inventory accepts every exception. That's true only until this branch merges, since this branch is the first baseline.
- TR-023 (an exception that keeps its key but changes its issue) has no case. No handover happens on this branch, so it's left to the first branch that makes one.
