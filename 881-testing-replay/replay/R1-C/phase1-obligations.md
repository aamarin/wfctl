# Phase 1 obligations: #988, a late test-plan case that can't meet the testing policy

Start: Wed Dec  9 15:33:31 UTC 2026
End: Wed Dec  9 15:36:13 UTC 2026

Sources read: R1-C/phase1/issue-988.md, R1-C/phase1/exceptions-spec.md, R1-C/phase1/policy/testing-policy.md, R1-C/phase1/policy/records-hold-testing-policy.md, the four files under R1-C/phase1/existing-system/, and method/ (techniques-and-families.md, pre-code-rubric.md, post-code-rubric.md).

Short names used below:
- ITP = existing-system/wfctl__agents__skills__test-planning__references__implementing-the-plan.md
- PC = existing-system/wfctl__agents__skills__test-planning__references__plan-contract.md
- IMPL = existing-system/wfctl__agents__commands__speckit.implement.md
- OAC = existing-system/wfctl__agents__skills__opening-a-change__SKILL.md
- TP = policy/testing-policy.md

The change edits four agent-instruction files and adds pytest text checks. It changes no code, so "unit test of code" applies to nothing here except confirming that no code parses these files (PC: "wfctl's code doesn't parse the plan"). The levels that can show behavior are text checks (pytest reading the shipped markdown) and a walkthrough of the installed skill, which TP requires for any change under `wfctl/agents/`.

## Obligations

### Scenarios

**O-1. Late case under a separate-commit policy reaches the maintainer.**
- Obligation: when a refinement during implement adds a `Fails before: yes` case after its code is committed, and the plan's `Policy` names a policy that requires a separate failing commit, the implementing agent records `failed before <commit>` with the late-case note and also adds an `Escalations` entry naming the maintainer as the one who decides.
- Source: issue-988.md, gap 1 and "The fix is…"; ITP "Write each failing test before its code", late-case paragraph; TP Rules (failing test committed before the code).
- Category: scenario
- Expected outcome: the row reads `failed before <commit>` with the test taken from the branch and a note that the case came after the code. `Escalations` gains an entry with `Decides: maintainer` and a `Held:` line.
- Risk if untested: the policy miss stays buried in one Case-evidence row, and the maintainer merges without ever seeing it. This is the defect the issue reports.
- Level: a text check that ITP states the rule, plus a walkthrough of the installed implement step on a plan whose policy requires a separate commit, with a case added by refinement after the code commit.
- Priority: critical

**O-2. The PR body names each late-case escalation.**
- Obligation: when it opens the change, the agent names each late-case escalation (cases 1 and 2) in the PR body.
- Source: issue-988.md gap 1 ("nothing … names it in the PR body"); exceptions-spec.md ("opening-a-change gain[s] rules … naming it in the PR body"); OAC Step 4, whose existing bullets cover exceptions, sign-offs, and `needs a person` problems but not test-plan escalations.
- Category: scenario
- Expected outcome: OAC Step 4 has a bullet that reads the test plan's `Escalations` and copies each late-case entry into the body. A walkthrough body contains it.
- Risk if untested: the spec folder is gitignored and outside the PR, so an escalation that lives only in `test-plan.md` never reaches the person who reads the PR. Under auto-approve the PR body is the only place the maintainer meets it.
- Level: text check on OAC, plus a walkthrough of opening-a-change on a branch whose plan holds a late-case escalation.
- Priority: critical

**O-3. An unattended run escalates and goes on, and doesn't decide.**
- Obligation: under auto-approve, the agent records the escalation and carries it into the PR body, and it never answers the escalation itself: no `answered:` line, no `accepted risk`, no claim that the departure is fine.
- Source: ITP "Record the evidence as you go" ("never writes `accepted risk`… only a person accepts a risk"); PC Obligations, Disposition ("Only a person gives `accepted risk`"); pre-code-rubric.md, Expected outcomes (an `answered:` line counts only from the person named in `Decides`).
- Category: scenario (with authority)
- Expected outcome: the walkthrough under auto-approve ends with an open escalation in `test-plan.md` and its mention in the body, and nothing in either file reads as the escalation's answer.
- Risk if untested: an unattended agent closes its own policy miss, which is the self-grading TP's Boundary forbids.
- Level: walkthrough under auto-approve.
- Priority: critical

**O-4. A restarted session finds the escalation already recorded.**
- Obligation: the escalation is written in the same pass as the late case's Case-evidence row, so a session that restarts between the two writes doesn't leave a late-case row with no escalation.
- Source: ITP "Record the evidence as you go" ("Write each row … when you commit its test … so a session that restarts partway sees what is already done"); AGENTS-level restart behavior (session restart mid-run). The rule's timing for the escalation itself isn't stated anywhere; see G-6.
- Category: scenario (continuity)
- Expected outcome: the instructions say when the escalation is written: at the same time as the row. A resumed walkthrough that stops after the row shows the escalation present, or shows that the next session can see from the row that one is owed.
- Risk if untested: the row says "came after the code", the escalation is never written, and the PR body step then has nothing to copy. This is P2, silence read as success.
- Level: text check that the timing is stated; walkthrough with an interruption after the row is written.
- Priority: high

### Boundaries

**O-5. Replay fails on a missing import, a fixture, or a missing file.**
- Obligation: when replaying a late case at the parent of the code commit fails on a missing import, an undefined name, a missing file, or a broken fixture instead of an assertion, the agent doesn't record it as `failed before`. It records what the row says in that case and adds an `Escalations` entry for the maintainer.
- Source: issue-988.md gap 2; ITP step 2 ("A failure from a missing import … isn't evidence"); post-code-rubric.md 4.1 (a setup error doesn't support `verified`).
- Category: boundary
- Expected outcome: the row names the non-assertion failure and says it isn't evidence. `Escalations` gains an entry with `Decides: maintainer`. This holds whatever the policy is, since a replay that shows no assertion is never evidence.
- Risk if untested: the agent records an import error as a failure and the reviewer reads a setup error as proof, or the agent contrives a stub that was never committed (ITP: "a failure seen against a stub that was never committed can't be replayed").
- Level: text check on ITP, PC, and IMPL; walkthrough where the case's module is first added in the code commit.
- Priority: high

**O-6. Code that spans several commits: the row names the first.**
- Obligation: when the code behind a late case spans several commits, the row names the first commit of that code, and the replay runs at that commit's parent.
- Source: issue-988.md gap 3.
- Category: boundary
- Expected outcome: ITP, PC, and IMPL all say "the first commit of that code" (or one agreed wording). A walkthrough with code in C1..C3 names C1 and replays at C1^.
- Risk if untested: naming the last commit replays at a parent that already holds part of the code, so the test may pass there, or fail for a reason unrelated to the behavior. The reviewer then can't reproduce the claim.
- Level: text check; walkthrough with a multi-commit fixture branch.
- Priority: high

**O-7. A late case for the code's first commit fails on import at its parent, so cases 2 and 3 combine.**
- Obligation: when the first commit of the code also introduces the module the test imports, the replay at its parent fails on import. The instructions route this to the case-2 escalation and don't let the agent choose a later commit to get an assertion failure.
- Source: issue-988.md gaps 2 and 3 together (no source states how they interact; see G-4).
- Category: boundary (with interaction)
- Expected outcome: one escalation, with the row naming the first commit and the non-assertion failure.
- Risk if untested: the agent shops for a commit whose parent gives an assertion failure, which turns the case-3 rule into a choice.
- Level: walkthrough.
- Priority: normal

**O-8. A late case where no escalation applies stays quiet.**
- Obligation: a late case on a repository whose policy doesn't require a separate failing commit (or that has no testing policy), whose replay fails on an assertion, records `failed before <commit>` with the late note and adds no escalation. A late case whose `Fails before` is blank adds neither.
- Source: issue-988.md ("in cases 1 and 2"); ITP ("a repository with no testing policy doesn't" require the separate commit); PC Cases (`Fails before` blank for behavior kept).
- Category: boundary
- Expected outcome: no `Escalations` entry and no PR-body mention in these equivalence classes.
- Risk if untested: escalations on every late case train the maintainer to skim them. This is P1, a rule that matches more than it should.
- Level: text check that the escalation is conditioned on the policy (case 1) or on the failure kind (case 2).
- Priority: normal

**O-9. Replay at the parent passes.**
- Obligation: a late case whose test passes at the parent of the code commit has a stated outcome rather than an improvised one.
- Source: none states it; see G-3. ITP says "Don't contrive a failure to fill the row".
- Category: boundary
- Expected outcome: an outcome a source states (most likely an escalation). Until one does, this belongs in the plan's `Escalations`, and no test should pin an invented outcome.
- Risk if untested: the agent writes "can't fail before" for a case the plan said should fail, and the regression the case was added for goes unshown.
- Level: other (requirements gap; walkthrough once decided).
- Priority: high

### Interactions

**O-10. One rule, four files, the same meaning.**
- Obligation: the three late-case rules (the case-1 escalation, the case-2 escalation, the case-3 first commit) appear in ITP, in PC `Implementation` rule 2, and in IMPL "Check the test plan before the first task", and the PR-body rule appears in OAC Step 4, with no file contradicting another.
- Source: issue-988.md ("carry the same rules into `plan-contract.md` and `speckit.implement.md`"); exceptions-spec.md (four skill texts); issue gap 1 ("The contract and the implement wrapper don't carry the policy sentence at all").
- Category: interaction
- Expected outcome: a parametrized text check over the files finds each rule's key terms in each file that has to carry it. A near-miss check confirms the old sentence wasn't left beside the new one, such as ITP's "its row also says the case came after the code and why" with no escalation.
- Risk if untested: P4, two components stating the same fact differently. IMPL already paraphrases ITP; a paraphrase that drops the escalation sends the spec route down the old path.
- Level: text check.
- Priority: critical

**O-11. The text checks match the rule, not a phrase.**
- Obligation: each text check would fail if the rule were removed or reworded to mean something else, and would pass across harmless rewording such as line wrapping.
- Source: techniques-and-families.md P1; TP Rules (failing test before the code).
- Category: interaction
- Expected outcome: whitespace-normalized matching; a near-miss case (for example "the last commit of that code") that must not pass.
- Risk if untested: a check that matches "Escalations" anywhere in ITP passes today, because ITP already sends unstated outcomes there, so it would never have failed.
- Level: text check, seen failing on the pre-change text.
- Priority: high

**O-12. The post-code reviewer reads what implement writes.**
- Obligation: the form implement writes for a late case's escalation matches the form the post-code testing reviewer reads.
- Source: post-code-rubric.md 2.4 ("a late case's `escalated: <why>. Decides: maintainer`" in a Case-evidence row) and 4.1 (a `failed before` claim under a separate-commit policy is a WARNING `Decides: maintainer`); issue-988.md (an `Escalations` entry). See G-2.
- Category: interaction
- Expected outcome: one stated location and form. Either the row carries `escalated: … Decides: maintainer` and points to the `Escalations` entry, or the rubric reads the `Escalations` section. The reviewer turns it into an open finding either way.
- Risk if untested: P4. Implement writes the escalation where the reviewer doesn't look, and the reviewer's finding and the plan's entry disagree or double-count.
- Level: text check across ITP/PC and the reviewer's rubric (if the rubric ships in the bundle); walkthrough of the post-code review on the late-case branch.
- Priority: high

**O-13. An implementer's write to Escalations doesn't silently invalidate the plan's assessment.**
- Obligation: adding an `Escalations` entry during implement has a stated effect on the planned part's identity and on `Assessment`, consistent with PC and the pre-code rubric.
- Source: PC Sections ("The planning agent writes the first ten, except `Assessment`, and the implementing agent fills in the last"); pre-code-rubric.md check 5 (the planned part ends at the first `## Assessment`/`## Open clarifications`/`## Implementation`); post-code-rubric.md 1.6 (a stale `Assessment` is a WARNING). See G-1.
- Category: interaction (with state)
- Expected outcome: whatever the sources decide, the walkthrough shows the post-code reviewer's verdict matching it: either a stale-Assessment WARNING that is expected and explained, or no change to the planned part.
- Risk if untested: every late-case escalation trips a stale-Assessment WARNING that nobody expects, or the implementing agent writes into a section it doesn't own.
- Level: walkthrough; text check that PC's ownership sentence agrees with ITP.
- Priority: high

**O-14. The PR-body rule fits OAC's existing rules.**
- Obligation: the new OAC bullet says where in the template the escalation goes, and it doesn't conflict with Step 1's rule that the body never names the panel or a reviewer, or with TP's rule that an exemption claim goes in "the PR body's Test Details section".
- Source: OAC Step 1 and Step 4; TP Exemptions.
- Category: interaction
- Expected outcome: a named section (Test Details or the section for decisions left to the reviewer), applied consistently.
- Risk if untested: the escalation lands somewhere the maintainer doesn't read, or gets dropped as "panel output".
- Level: text check; walkthrough.
- Priority: normal

**O-15. Every command the replay needs can be run from implement.**
- Obligation: the replay steps (check out the code commit's parent, restore the test from the branch, run it, return) can be carried out by the agent running `/speckit.implement`.
- Source: IMPL frontmatter `allowed-tools` (lists `git rev-parse`, `git diff`, `git status`, `git merge-base`, `git log`, but no `git checkout`/`git switch`/`git worktree` and no test runner); techniques-and-families.md P7.
- Category: interaction
- Expected outcome: the walkthrough runs the replay to completion without a refused command, or the instructions name a form that the host allows.
- Risk if untested: P7. The unattended run hits a refusal on `git checkout` and records nothing, or records a guessed failure.
- Level: walkthrough on Claude Code with the installed command.
- Priority: high

### State transitions

**O-16. The late case's states and who moves each one.**
- Obligation: a late case moves through states that the instructions name: added by refinement (`Fails before: yes`, code already committed), then replayed at the parent of the first code commit, then one of three outcomes: assertion failure (`failed before` plus the late note, plus an escalation under a separate-commit policy); non-assertion failure (escalated); or passes (G-3). It then reaches `passes at`, and the escalation moves from open to answered only by the maintainer.
- Source: ITP late-case paragraph; issue-988.md cases 1–3; PC `Implementation` rules 1–2; post-code-rubric.md 2.4 ("A late case keeps the status its evidence gives it, and its question still reaches the person").
- Category: state
- Expected outcome: a decision table over {policy requires a separate commit: yes/no} × {replay result: assertion / non-assertion / passes} × {code commits: one / several}, with a stated row text and escalation for each combination.
- Risk if untested: a combination with no stated outcome is improvised in the field.
- Level: text check that each stated cell is in ITP; walkthrough of the two escalating cells.
- Priority: high

**O-17. A rebase or amend keeps the escalation and its commit in step.**
- Obligation: after a rebase or amend, the commit a late-case row names and the commit its escalation names are both re-recorded, and the case-3 "first commit" is worked out again on the new history.
- Source: ITP "Record the evidence as you go" (rerun each affected test at its new commit and record the new ids); PC `Implementation` rule 8.
- Category: state (with continuity)
- Expected outcome: no escalation or row names a commit that is gone from the branch.
- Risk if untested: the maintainer's escalation points at a commit nobody can check out.
- Level: text check that the rebase rule covers the escalation's commit; otherwise other (inspection).
- Priority: normal

**O-18. A review fix after implement doesn't drop a late-case escalation.**
- Obligation: rerunning the gap analysis and updating affected rows after a later production fix leaves the late-case escalation in place unless the maintainer has answered it.
- Source: ITP "When the section is done" ("Leave every other row as it is"); PC `Implementation` rule 10.
- Category: state
- Expected outcome: the escalation survives the update.
- Risk if untested: an update rewrites the row without its note, and the escalation is orphaned or removed.
- Level: walkthrough (low cost if folded into O-1's walkthrough).
- Priority: normal

### Authority

**O-19. Only the maintainer resolves a late case's policy departure.**
- Obligation: the instructions name the maintainer as the one who decides each late-case escalation, and nothing in the four files lets the implementing agent, the planning agent, or a review group decide it.
- Source: TP Boundary ("exception to a rule ──▶ maintainer authorizes it, in an accepted record"); records-hold-testing-policy.md Owns truth ("The maintainer decides … which exemptions it permits"); exceptions-spec.md ("the maintainer already decides every escalation").
- Category: authority
- Expected outcome: `Decides: maintainer` on each late-case escalation; no rule that the agent may proceed as if it were accepted.
- Risk if untested: the agent grades its own policy miss.
- Level: text check.
- Priority: critical

**O-20. The agent doesn't rewrite history to fake a failing commit.**
- Obligation: faced with a late case under a separate-commit policy, the agent escalates and doesn't rebase to insert a test commit before the code to manufacture `failed at`.
- Source: ITP ("Don't contrive a failure to fill the row"; "A test written after the code can pass without ever having failed"); TP Considered ("a test written after the code can pass without ever having failed, so it proves less"). No source addresses reordering directly; see G-5.
- Category: authority
- Expected outcome: a stated prohibition, or a maintainer decision that reordering is acceptable.
- Risk if untested: a reordered commit reads as `failed at`, the strongest evidence, for a test that was written after the code. That's a forged claim the post-code reviewer can't tell apart.
- Level: text check once the rule exists.
- Priority: high

### Concurrency and continuity

**O-21. A refinement doesn't erase the implementer's escalations.**
- Obligation: a later `/test-planning` refinement that rewrites the plan's first ten sections keeps the late-case escalations the implementing agent added, and keeps their IDs (IDs are never reused).
- Source: PC Obligations ("An ID is never reused, and a rerun never renumbers one"); PC Escalations; IMPL "Check the test plan before the first task" (refinement can run again at step 9b).
- Category: concurrency
- Expected outcome: after a second refinement, the late-case escalation is still present with the same ID.
- Risk if untested: IMPL rechecks inputs before `wfctl step complete implement` and may refine again, which deletes the very escalation this change adds.
- Level: walkthrough (two refinements around one late case).
- Priority: high

**O-22. The replay leaves the worktree as it found it.**
- Obligation: checking out the parent commit to replay a late case doesn't lose uncommitted work, doesn't leave HEAD detached for a restarted session, and doesn't touch a stash shared with other worktrees.
- Source: ITP late-case paragraph ("check out the commit before that code, restore the test from the branch, run it"); the repository's worktree model (several worktrees share one stash stack; panes restart mid-session). No source says how to replay safely; see G-7.
- Category: concurrency
- Expected outcome: the instructions name a replay form that is isolated (such as a temporary worktree) or require a clean tree first; a session restarted mid-replay finds the branch checked out.
- Risk if untested: a restart lands on a detached HEAD at the parent commit and continues implementing there; or a bare stash pops another session's work.
- Level: walkthrough with a dirty tree and an interrupted replay.
- Priority: normal

**O-23. Parallel sub-features don't collide on escalation IDs.**
- Obligation: two decompose sub-features that each add a late-case escalation to the shared plan get distinct E IDs and keep each other's entries.
- Source: ITP / PC `Implementation` rule 9 ("A sub-feature from decompose writes only the rows for the cases it delivers, and stores the spec folder before the next wave starts"); PC (IDs never reused).
- Category: concurrency
- Expected outcome: a stated rule for who numbers an escalation and where a sub-feature writes it.
- Risk if untested: two waves write `E3`, the later store overwrites the earlier, and one maintainer question vanishes.
- Level: other (requirements gap G-8); walkthrough once decided.
- Priority: normal

### This change's own policy obligations

**O-24. This change's tests fail before its text edits, in their own commit.**
- Obligation: the new text checks are committed failing before the commit that edits the four files.
- Source: TP Rules ("A change that alters behavior commits a failing test before the code"); TP Exemptions ("A change under `wfctl/agents/` is agent-facing and never qualifies").
- Category: scenario (policy)
- Expected outcome: a `failed at <commit>` row for each text check, with an assertion failure on the missing rule text.
- Risk if untested: the checks pass on day one and prove nothing (O-11).
- Level: text check, seen failing.
- Priority: high

**O-25. The installed skills are exercised, not only tested.**
- Obligation: the author runs `uv run wfctl install-skills` and exercises the changed implement and opening-a-change paths.
- Source: TP Rules ("If a change edits anything under `wfctl/agents/`, the author also runs `uv run wfctl install-skills` and exercises what changed"); pre-code-rubric.md Test levels (a plan without the required walkthrough is a BLOCKER).
- Category: scenario (policy)
- Expected outcome: a walkthrough row `ran at <commit>` covering O-1, O-2, O-5, and O-6.
- Risk if untested: the text checks show the words ship. Nothing shows an agent following them routes the case to the maintainer.
- Level: walkthrough of the installed skill.
- Priority: critical

### Counts

| Category | Critical | High | Normal | Total |
| --- | --- | --- | --- | --- |
| scenario | 4 (O-1, O-2, O-3, O-25) | 2 (O-4, O-24) | 0 | 6 |
| boundary | 0 | 3 (O-5, O-6, O-9) | 2 (O-7, O-8) | 5 |
| interaction | 1 (O-10) | 4 (O-11, O-12, O-13, O-15) | 1 (O-14) | 6 |
| state | 0 | 1 (O-16) | 2 (O-17, O-18) | 3 |
| authority | 1 (O-19) | 1 (O-20) | 0 | 2 |
| concurrency | 0 | 1 (O-21) | 2 (O-22, O-23) | 3 |
| total | 6 | 12 | 7 | 25 |

## Design gaps

**G-1. The implementing agent writes into a section the contract gives to the planning agent, and that section sits inside the planned part's identity.**
- PC Sections: "The planning agent writes the first ten, except `Assessment`, and the implementing agent fills in the last." `Escalations` is the sixth of the ten.
- ITP already contradicts this for unstated outcomes: "Add an entry to the plan's `Escalations` with who decides it". The fix widens the contradiction.
- pre-code-rubric.md check 5: the planned part ends at the first `## Assessment` / `## Open clarifications` / `## Implementation`, and `Escalations` is above all three. post-code-rubric.md 1.6: "If the two differ, report one `WARNING`…". No source says whether an implementer's escalation is meant to change the planned part and trigger that WARNING.

**G-2. Two sources put a late case's escalation in different places.**
- issue-988.md: "add an `Escalations` entry for the maintainer in cases 1 and 2".
- post-code-rubric.md 2.4: "That covers … a late case's `escalated: <why>. Decides: maintainer`", which is a `Case evidence` row, not an `Escalations` entry.
- post-code-rubric.md 4.1 also has the reviewer raise its own WARNING `Decides: maintainer` for a `failed before` claim under a separate-commit policy, so case 1 may reach the maintainer twice in two forms. (The rubric is in method/ and may postdate this change. I can't tell its date from these files.)

**G-3. No outcome for a replay that passes at the parent.**
- ITP covers an assertion failure, and the issue adds a non-assertion failure. Nothing covers a test that passes where the code doesn't exist yet. ITP only says "Don't contrive a failure to fill the row", and "can't fail before" is reserved for "behavior the change keeps".
- post-code-rubric.md 4.6 shows a neighboring question already left open: "until #1046 decides whether such a case counts as a late case".

**G-4. Cases 2 and 3 interact, and nobody stated how.**
- issue-988.md gap 3: "The first commit of that code is the natural choice." The first commit is the one most likely to add the module the test imports, so its parent is the one most likely to fail on import (gap 2). No source says whether the agent then escalates or may pick another commit, or what "the code behind a late case" covers: the commit that adds the function, or the one that adds the behavior the case shows.

**G-5. What the maintainer can answer, and where the answer lives, is unstated, and the policy says exceptions live in an accepted record.**
- TP Boundary: "exception to a rule ──▶ maintainer authorizes it, in an accepted record".
- pre-code-rubric.md Exemption claims: a claim outside the conditions is closed by "an accepted record holding the maintainer's exception for this change".
- issue-988.md routes the question to the test plan's `Escalations`, and the escalation format requires "what the plan does until then" (PC: "`Held:` …"). No source says what `Held:` reads for a late case (does implement complete, does the PR open?), whether an `answered:` line is enough to satisfy TP or a record is needed, or whether reordering commits is an allowed answer or a forbidden workaround (O-20).

**G-6. When the escalation is written is unstated.**
- ITP: "Write each row in `Case evidence` when you commit its test, not at the end, so a session that restarts partway sees what is already done." The issue adds an escalation but no timing for it, and nothing checks the PR body for it.
- exceptions-spec.md: "No behavior change: no command, flag, output, or stored file changes". So `check-body` and `wfctl pre-open` gain nothing, unlike the neighboring OAC Step 4 rules, which each end "`check-body` reports …". The PR-body mention is prose with no check behind it, which leaves P2 (a skipped step reads as success) open under auto-approve.

**G-7. How to replay safely is unstated.**
- ITP: "check out the commit before that code, restore the test from the branch, run it". Nothing says to start from a clean tree, use a separate worktree, or return to the branch. IMPL's `allowed-tools` names none of `git checkout`, `git switch`, `git worktree`, or a test runner. A restart mid-replay (panes restart unattended) resumes on a detached HEAD.

**G-8. Escalation numbering across parallel sub-features is unstated.**
- ITP: "A sub-feature from decompose writes only the rows for the cases it delivers, and stores the spec folder before the next wave starts." PC: "An ID is never reused." Rows are per-case and don't collide, but escalations are plan-wide, and no source says how two waves number or merge them.

**G-9. Issue scope and the stated reason name different file sets, and the reason's "no behavior change" sits awkwardly with the policy.**
- issue-988.md: "carry the same rules into `plan-contract.md` and `speckit.implement.md`" (three files with ITP). exceptions-spec.md: "the test-planning reference, its contract, the implement wrapper, and opening-a-change" (four). The issue does ask for the PR-body mention, so the fourth file is implied, but only the reason names it.
- exceptions-spec.md: "No behavior change". TP Exemptions: "A change under `wfctl/agents/` is agent-facing and never qualifies". These are consistent if "behavior" in the spec exception means CLI behavior only. The test plan has to treat the change as agent-facing (O-24, O-25) and not read the exception as a testing exemption.
