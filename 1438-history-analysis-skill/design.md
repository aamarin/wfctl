# History analysis skill

Contexts: design-method, agent-host

## Problem Statement

A developer can point an agent at development history they're allowed to share, see which engineering choices they made repeatedly, and keep only the preferences they confirm in a private, editable `SKILL.md`.

## Three separate things

| | What it is | Who owns it |
| --- | --- | --- |
| The analysis skill | Reusable instructions and commands that any developer can run on history they're allowed to share. It holds nobody's preferences | #1438 |
| The personalized skill | The private `SKILL.md` that one run produces for one developer. It holds only what they confirmed | The developer. #1305 produces the first real one |
| Activation | Deciding which skills an agent loads, and when | wfctl, in its own issue |

#1438 builds only the first. Every personalized skill made here comes from made-up history, and exists to test the analysis skill.

## Recommended Direction

An agent reads the changes under fixed rules, with a small script before and after it. The research in `docs/architecture/scans/1438-evaluation.md` found no proven method to adopt. An agent with plain instructions already found every planted pattern, but it also read a confidential file and saved preferences nobody had confirmed. The scripts close those two gaps.

The developer goes through five steps:

1. **List the sources.** They name each repository or export, the folders in it that are theirs to share, and the four permissions.
2. **Approve what gets sent.** `prepare` lists what would go to the model and what stays behind, and waits for them to type `send`. It then starts the agent, and stays open until the agent ends.
3. **Let the agent analyze.** The agent reads only the prepared folder, and writes a report, candidates, and questions.
4. **Answer in the conversation.** They say which choices were theirs, and accept, narrow, reject, or defer each candidate.
5. **Approve what's kept.** `finish` checks the evidence, shows each rule beside their own words, and writes `SKILL.md` once they type `save`.

A third command, `remove`, handles a permission that ends. If the agent finds private content that nobody permitted, `prepare` ends the agent and deletes it, with nothing for the developer to run.

The maintainer approved this design on 2026-12-28, with its three limits, and added two requirements. They're covered under "When a permission ends" and "How we'll know it works". `design-draft.md` is the text they approved.

## What changed since the approved draft

1. **`remove` is a new command.** The draft applied a withdrawal the next time `prepare` ran. That left quotes, rules, and sessions in place until then.
2. **More is held back.** The draft held back the message of a change that touches a file that isn't shared. #1371's independent check found that code and code comments can describe a private file too, so the whole change is held back until the developer clears it.
3. **The agent's sessions are saved in the private folder.** Otherwise the scripts can't remove them.
4. **A question no longer counts as a success in validation.** The draft passed a run if each planted preference appeared "as a candidate or a question".
5. **Validation takes ten agent runs instead of nine.** The extra one is a developer with too little history, where the right answer is no rules.
6. **The timing is stated.** The maintainer asked on 2026-12-28 for the difference between a storage date passing, a withdrawal, and private content nobody permitted. See "When a permission ends".
7. **Private content is deleted automatically.** The maintainer decided on 2026-12-28 that this deletion can't depend on the developer running a command. That's why `prepare` now starts the agent and stays open beside it.

## Boundaries and Ownership

1. **The developer** decides what may be shared, whether it may still be kept, and what's a preference. A file doesn't show who owns it, and history doesn't show whether they'd choose the same thing again.
2. **#1371's procedure** decides what counts as evidence, and what a lost permission does to it. The analysis skill uses those rules and doesn't write its own.
3. **The scripts** decide whether a quote is real, whether a choice is allowed to count, and whether everything made from a withdrawn part is gone from the private folder. The agent would be checking its own work.
4. **The agent** proposes patterns, hypotheses, and questions, and records the developer's words. It can't approve anything.

The two records below hold these decisions with their threat models. Both are proposed, and the maintainer accepts them:

- `docs/architecture/history-use-follows-permission.md`
- `docs/architecture/developer-confirms-history-preferences.md`

## When a permission ends

Content nobody permitted is deleted at once. A permission that was granted and ended later takes effect at the next command, since nothing runs in the background. Until then, that material stays, and an agent can still read it. `history-use-follows-permission.md` has what's guaranteed in each case, and the alternatives, including a scheduled job. In short:

1. When a storage date passes, whichever command runs next deletes the material first. After a withdrawal, `prepare` and `finish` refuse to run until the developer runs `remove`.
2. Content nobody permitted, or whose storage ended, is deleted with everything made from it. That covers quotes, notes, the developer's own words about it, rules, their edits to those rules, and agent sessions.
3. Content whose access was withdrawn is set aside instead. It isn't used, and the first command after its storage date deletes it.
4. If only model analysis was withdrawn, the content leaves the agent's folder, and each rule that used it moves from `SKILL.md` to the report.
5. Yes or no answers, commit IDs, counts, and limits stay, because they hold no content. That's how a rejected rule stays rejected.
6. The report lists what the scripts can't remove, such as what the model provider received, copies made elsewhere, and backups.

## What a rule says about where it applies

Each rule in `SKILL.md` has a fixed ID, the kinds of engineering decision it applies to, when it applies, when it doesn't, and whether it came from personal or professional work. The kinds come from one short list: naming, domain modeling, decomposition, responsibility, state, error handling, and tests.

The maintainer wants wfctl to load the right personalized skill at each workflow step later. That needs a rule to say what it's about, and nothing more. The file names no wfctl step, because the steps can change and other tools may read the file. Deciding what loads, and when, belongs to wfctl and is outside this issue.

## Reasoning and mental models

| What the history shows | What the report says |
| --- | --- |
| The developer wrote a reason once | A hypothesis, quoting their words, and a question |
| The developer gave the same reason for three or more separate decisions | A candidate about how they decide |
| A pattern with no written reason | The pattern, "reason unknown", and a question |
| Someone else gave the reason first | Nothing about the developer |

A report asks up to ten questions, starting with those whose answers would change a candidate, and lists the rest as deferred. An explanation stays a hypothesis, even after the developer confirms the preference beside it.

## How we'll know it works

**Tests in code** cover the permissions, #1371's examples, removal, and every form the two threat models list. They're free to run.

**An independent case checks the method.** A separate agent writes a new history in TypeScript and its answer key, and never sees the method. The report gives four results separately:

1. Correct candidates.
2. Questions that need the developer.
3. Missed preferences.
4. Wrong interpretations.

A question about a preference the method should have found counts as a question, never as a discovery. The spec has the definitions and the bar.

## Key Assumptions to Validate

- [ ] The agent stays in the prepared folder when told to. Check its session in every validation run.
- [ ] The new reasoning step doesn't make the pattern results worse. Run it on the two earlier histories.
- [ ] Ten questions is a reasonable limit. #1305 finds out with a real developer.
- [ ] Holding back whole changes doesn't leave too little to analyze. The report counts them, and #1305 reads the count.
- [ ] `prepare` can end a real agent and delete its sessions before anything is saved again. The tests use a stand-in, and the first approved run checks it.
- [ ] An agent can save its sessions in the private folder. Claude Code documents a setting that moves its settings and session history. Check the files after one approved run.

## MVP Scope

**In:** local Git history, GitHub pull requests and Gerrit reviews from exports the developer makes, the three commands, the agent's instructions, a made-up example, a usage guide, and tests.

**Out:** everything under "Not Doing".

## Not Doing (and Why)

- **Tools that mine patterns or refactorings.** The agent found every planted pattern without one. We'd add one only if a real run shows the agent can't read everything.
- **Analyzing real history.** #1305 owns the first run on the maintainer's own history, with its own approval.
- **Collecting history from GitHub or Gerrit.** Their own tools export it, and the guide gives the commands.
- **Sources without storage permission.** An agent session saves what it reads.
- **Publishing, syncing, or installing the results.** They're private. #1302 has a later issue for sharing the method.
- **Finding copies outside the private folder.** The scripts would have to read files the developer never listed.
- **Activation.** wfctl would own that, in its own issue. Here, the developer turns the personalized skill on by giving an agent the file's path.
- **Any claim that the personalized skill makes code better or work faster.** Nobody has measured it.

## Software design decisions

- docs/architecture/design/1438-history-analysis-own-folder.md — the analysis lives in its own top-level folder, outside the installed package

## Open Questions

- #1371's procedure isn't approved. Its second correction is being checked independently. The analysis skill keeps those rules in one module, and isn't released until the two agree.
- #1371 has to confirm that content past its storage date can wait for the next command, and that a rule's wording needs model analysis permission each time an agent loads it.
