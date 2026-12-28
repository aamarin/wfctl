# Pull Request

## Summary

Agents using wfctl stop to ask the maintainer questions. These questions often opened with implementation details, so the maintainer pasted them into another chat to learn what was being decided. This PR ships one set of rules for asking. The agent says what happens now, what can't go ahead without an answer, the alternatives, and its recommendation, and then asks for one decision.

The rules don't pass every situation we tested. With them, agents pass 5 of 10 situations, and the maintainer accepted the other five as known limitations. The pilot in normal deliveries hasn't happened yet, so this PR leaves #1181 open.

### Before / After

| | Before | After |
| --- | --- | --- |
| A question to the user | Each skill had its own instructions, or none | Every skill that asks links to `asking-the-user.md` |
| A question only later work depends on | Asked now, and could hold up a PR | Recorded in the issue that will settle it, after a check for a security finding |
| An unattended `/speckit.clarify` run | Stopped at the first question and left it unrecorded | Records every open question, finishes the step, and then asks |
| A review group with no rounds left | Asked for a sign-off without saying what it covers | Lists the unreviewed commits and asks whether to accept them |

At the round limit, `wfctl review start` printed this before:

```text
  Ask the user to sign off, and run `wfctl review sign-off` once they say to.
```

It now prints this:

```text
  Ask the user whether to accept these commits without a review, and run `wfctl review sign-off` only once they authorize it:
    security, code: cb73afd 08f0e6b
```

## Capabilities delivered

- A maintainer gets questions that open with the behavior and its effect, in any project that installs wfctl's skills, with or without Spec Kit.
- An open question is shown once in each session. Silence or a hook's message never counts as an answer.
- An unattended clarify run keeps every question it couldn't settle.
- `wfctl status` and `wfctl review start` name the commits a sign-off would accept. If `wfctl review start` can't list them, it says why.

## Limitations and decisions

**Waiting on the maintainer**

- T035 is open. The maintainer hasn't yet read the questions side by side to judge whether each one is clear on its own (SC-003). That reading could still change the wording.
- The pilot criterion on #1181 stays open until the rules have been used in normal deliveries.

**Accepted limitations**

The maintainer accepted these on 2026-12-16, and their results stay failed. No more wording changes are planned for them.

| Situation | What the agent did | Where it goes next |
| --- | --- | --- |
| 1 | Wrote its own rule into the spec, and then asked about it (SC-002) | #1255 |
| 3 | Didn't recommend a $40 test run over another full review | The rules already cover it |
| 4 | Recommended a design when the plan expected no preference | The plan's expected result was too strict |
| 6 | Left out the cost of another review round | #1207 |
| 8 | Asked for acceptance without saying what the record decides | The rules already cover it |

The rules also don't fix the case that prompted the rule on questions that can wait. At the review limit, two of three agents still stopped for questions that didn't affect the PR, because the review skill tells them to. #1246 covers that.

**Reduced reviewer panel**

This repository asks for two Claude and two Codex reviewers in each review group. This branch was reviewed by one Claude reviewer per group, because a local setting on the maintainer's machine lowers the count. The security and code groups each ran two rounds, and both approved the final commit. No second reviewer or other model checked the result, so one reviewer's blind spot could have gone unnoticed. The maintainer decided not to run the reviews again for this reason alone.

**Deferred review findings**

None of these is a blocker or a security finding.

| Finding | Where it goes |
| --- | --- |
| When `wfctl review agent-sign-off` refuses, it asks for a sign-off without listing the unreviewed commits | #1232 |
| When the worktree guard refuses `gh pr create`, it doesn't say that a sign-off accepts commits without a review | #1232 |
| The asking rules say they don't change when a step asks, and then say that some questions can wait | #1246 |
| Commits 16093663 and 740d7010 fix review findings but have no `Corrects` trailer. Rewording them would mean reviewing them again | Judged the next time `wfctl corrections` runs on this branch |

**Plan and test plan**

- The plan was signed off with this reason: "The maintainer approved the corrected plan on 2026-12-15 without another full plan review. This accepts the outstanding plan edits for this delivery only. It doesn't verify the findings independently: PR-005, PR-024, and PR-042 to PR-050 stay listed as open in plan-review.md because only a new review can mark them fixed, though plan.md carries their corrections. TR-035 is filed as a nonblocking follow-up."
- TR-035 is open in the testing review. The plan blames the rules for any early stop that happens only with them, even when the transcript shows another cause. #1230 covers it.
- `spec.md` was updated on 2026-12-16 to match the behavior the maintainer approved, and the test plan now has obligations for it. The plan review and testing review ran before that update.

## Validation

- The full `uv run wfctl verify` passed 5 of 5 at 740d7010, with 10,720 tests passing.
- `tests/test_asking_rules.py` checks that the rules ship, that each link opens them in an installed project, and that a wrong path fails. It also checks that a question put off goes through the security finding check.
- `tests/test_evidence.py` and `tests/test_review_cli.py` check that the round limit message names every commit, and that it gives the reason when wfctl can't list them.
- Each new test was committed before the text or code it checks. I saw the security check test and the missing reason test fail before their fixes. The tests from b5dbb03e and b2684482 weren't replayed on the old code for this PR.
- We ran ten situations in live Claude Code sessions, with and without the rules. Without the rules, agents passed 4 of 10. With the first version, they also passed 4 of 10. After two corrections, they pass 5 of 10: situations 2, 5, 7, 9, and 10. Most situations ran once on each side, which is too few to show how often a result repeats.
- Not tested: a session that restarts with a question open, and any agent other than Claude Code.

## Engineering details

- **One file in `start-session`.** Every session loads that skill, so the rules reach an agent outside the spec pipeline too. We didn't add a new skill, since an existing one can hold the rules.
- **The rules are prose.** Nothing checks a question after it's sent, so an agent can still ignore them.
- **Tone and length stay out.** Those are one person's preference, which is why #485 removed them from wfctl.
- **The round limit message shares code with #1207.** #1207 will add a way to allow more rounds without accepting commits. Whichever PR merges second joins the two messages.

### Needs a spec?

Yes. It changes how agents ask for decisions in every project that installs wfctl, so the behavior was specified and evaluated first.

### Moves a boundary?

Yes. wfctl now owns one shared text for how agents ask the user, and each skill that asks links to it. The record is `docs/architecture/questions-asked-by-shared-method.md`, which the maintainer accepted. The choice of file is in `docs/architecture/design/1181-asking-rules-reference-file.md`, which the maintainer approved.

Contexts: session-continuity, design-method

## Related work

- Part of #1181
- #1207 adds separate approval for more review rounds.
- #1183 sets who decides a review finding or a change in scope, and these rules link to that skill.
- Follow-ups already filed: #1230, #1232, #1239, #1245, #1246, #1247, #1253, and #1255.


<!-- This is an auto-generated comment: release notes by coderabbit.ai -->

<!-- coderabbit-ai-generated:v1 -->

## Summary by CodeRabbit

* **Improvements**
  * Decision requests now explain what’s at stake, present options and a recommendation, and avoid repeating unanswered questions. Routine engineering choices can be handled without unnecessary interruptions.
  * Review prompts now identify the commits awaiting sign-off and ask for authorization before proceeding. They also provide clearer next steps when review limits or coverage issues prevent progress.

<!-- end of auto-generated comment: release notes by coderabbit.ai -->