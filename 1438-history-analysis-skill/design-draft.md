# History analysis skill: design for approval

Contexts: design-method, agent-host

Status: approved by the maintainer on 2026-12-28 for drafting the records, spec, and plan. `design.md` replaces it, with the two requirements they added. This copy stays as what was approved.

## What it does

A developer points the skill at development history they've chosen to share. It finds choices they made repeatedly, asks about the reasoning it can't see, and writes two private files: a report with the evidence, and a `SKILL.md` holding only the preferences they confirmed.

The method is the one approved on 2026-12-28 from `docs/architecture/scans/1438-evaluation.md`. An agent reads the changes under fixed rules, with a small script before and after it.

## 1. What the developer sees

There are five steps. The developer decides in steps 1, 2, 4, and 5.

1. **List the sources.** The first run creates a private folder with a blank `sources.toml`. The developer lists each repository or export, the folders in it that are theirs to share, and the four permissions.
2. **Approve what gets sent.** The developer runs `prepare` in their own terminal. It shows what would go to the model and what stays behind, and waits for them to type `send`.
3. **The agent analyzes.** The developer opens an agent in the prepared folder. It reads only what's there, and writes the report, the candidates, and the questions.
4. **Answer in the conversation.** The developer says which choices were theirs, and accepts, narrows, rejects, or defers each candidate.
5. **Approve what's kept.** The developer runs `finish` in their own terminal. It checks the evidence, shows each rule beside the developer's own words, and writes `SKILL.md` once they type `save`.

This is what `prepare` prints for a made-up history:

```
ledger   34 changes, 2019-03-04 to 2024-08-19
  would be sent      src/  tests/
  stays here         clients/harbor/   you listed it as someone else's
                     tools/            you haven't said it's yours to share
  stopped            src/rates.py      it says "confidential". Clear it by name to send it
  message held back  3 changes that also touch files that stay here
notes    not sent    storage isn't granted, and an agent session keeps what it reads
atlas    not read    access isn't granted
beacon   not read    exports/beacon.json doesn't exist

Every file is listed in to-send.txt. This is about 52,000 tokens of your history, for Claude.
Type "send" to make it available to the agent, or press Enter to stop.
```

These are the other states, and what each one prints:

| State | What it prints |
| --- | --- |
| Nothing is granted | `Nothing to send. No folder in sources.toml is marked as yours to share.` |
| Run without a person at a terminal | `This needs you at a terminal. Nothing was sent.` |
| The private folder is in a Git repository, a synced folder, or a skills folder | `<folder> can be shared or published. Choose another folder.` |
| No candidate has enough evidence | `No preference has enough evidence. The report has 6 questions.` |
| A quote isn't in the change it cites | `Candidate 2 cites a line that isn't in ledger-57c1fe3. Nothing was saved.` |
| The developer edited `SKILL.md` since the last run | `You changed SKILL.md, so the new version is in SKILL.new.md.` |
| A permission was withdrawn | `Removed 5 excerpts from ledger. Rule 1 now has 2 examples, so it's a question again.` |

## 2. Permission comes before the model

**Nothing is shared by default.** A file goes to the model only if the developer listed its folder as theirs to share, the source has all the permissions it needs, and they typed `send` after seeing the list. A folder nobody mentioned stays behind, whatever its files say.

**Confidentiality words are only a second check.** They can hold back a file in a folder the developer already approved. They never clear one.

The four permissions stay separate:

| Permission | Without it |
| --- | --- |
| Access | The source isn't opened, and the report lists it as a gap |
| Model analysis, which names the model | The script can count the changes. No content is sent |
| Storage, with an end date | The source isn't sent, because an agent session saves what it reads. The first run after the end date deletes what was kept |
| Publication | Nothing changes, since this version publishes nothing |

A commit message can describe code that stays behind. So if a change touches any file that isn't shared, its message is held back too, until the developer reads it and clears it. The prepared folder also replaces names and email addresses with roles, such as "colleague 1", and leaves out where each repository is.

If the agent comes across something private anyway, it stops and names the change. The developer marks it, and the next `prepare` deletes it and everything derived from it. What a model provider already received can't be taken back, and the report says so.

## 3. Reasoning and mental models

The agent looks for reasoning in every decision that had a real alternative, beside the coding patterns. It records what was chosen, what else was possible, and any reason written at the time, with who gave it.

| What the history shows | What the report says |
| --- | --- |
| The developer wrote a reason once | A hypothesis, quoting their words, and a question. This holds even if the choice looks cosmetic |
| The developer gave the same reason for three or more separate decisions | A candidate about how they decide |
| A pattern with no written reason | The pattern, "reason unknown", and a question |
| Someone else gave the reason first | Nothing about the developer |

Each question names the date, the choice, and the alternative, and asks one thing. For example:

> On 2021-11-08, `prorate` opened its file itself. In your six other calculations, the values were passed in. Was that deliberate, and if so, what was different?

The developer can always answer "I don't remember" or "someone asked for it". A report asks up to ten questions, starting with those whose answers would change a candidate, and lists the rest as deferred. An answer is saved with its date as what the developer thinks now. An explanation of how they think stays a hypothesis, even after they confirm the preference it explains.

## 4. Who decides what

```
developer                    │ scripts                      │ agent
─────────────────────────────┼──────────────────────────────┼─────────────────────
lists sources and folders  ──┼─► works out what's allowed   │
types "send"               ──┼─► writes the prepared folder ┼─► reads only that folder
                             │                              │   proposes, asks
answers in conversation    ──┼──────────────────────────────┼─► records their words
                             │   checks quotes and counts ◄─┼── candidates + evidence
types "save"               ──┼─► writes SKILL.md            │
                             │                              │
                             │   "this is approved"      ✗──┼── never accepted from the agent
```

1. **The developer decides what may be shared.** The scripts and the agent can't know who owns a folder.
2. **The developer decides what's a preference.** History shows what happened, and not whether they'd choose it again.
3. **#1371's procedure decides what counts as evidence.** This skill uses those rules and doesn't write its own. If #1371's check stays in the repository, the scripts call it.
4. **The scripts decide whether the evidence is real and allowed to count.** An agent checking its own quotes would be grading its own work.

### Threat model for the two approvals

**Defends against:** an agent that sends or saves something by mistake or habit, or because text in the history told it to. It also covers a developer who forgot about a private folder.

**Must keep catching:**

1. A folder nobody listed.
2. A listed folder whose source lacks a permission.
3. A file renamed or moved out of a folder that isn't shared.
4. A commit message for a change that touches files that aren't shared.
5. A commit message claiming that a preference is already confirmed.
6. `prepare` or `finish` run with nobody at a terminal.
7. A rule with no recorded answer from the developer.
8. An output folder inside a Git repository, a skills folder, or wfctl's synced state.

**Accepts:**

1. An agent that goes looking elsewhere on the disk. The prepared folder doesn't say where the repositories are, and its instructions forbid it, but a script can't stop it.
2. An agent that fakes a terminal on purpose.
3. Private code pasted into a folder the developer approved, with nothing marking it.
4. A sync tool the script doesn't recognize.

## 5. How it's built

A folder named `history_analysis/` sits at the top of the repository, beside `live_scenarios/`. It holds the instructions, the two commands, a made-up example, and a usage guide. It isn't part of the `wfctl` package, so it's never installed for everyone. It uses only Python's standard library.

`prepare` copies the instructions into the prepared folder as a skill. That way the agent starts in a folder with none of this repository's own instructions, which were a weakness in the research runs.

| Alternative | Why we didn't choose it |
| --- | --- |
| Instructions only, with no scripts | In the research, a bare request sent a confidential file to the model and saved unconfirmed preferences |
| A wfctl command and a skill that ships with wfctl | It would install for everyone, which #1438 leaves out |
| A pattern-mining tool | The agent already found every planted pattern without one |

| Checked | Assumed |
| --- | --- |
| A top-level folder stays out of the package. We built one to see | The agent stays in the prepared folder when told to |
| Python can detect layout-only changes, and Git can detect copies. Both worked in the research | The new reasoning step doesn't make the pattern results worse. Section 6 tests it |
| `gh pr view` has no field for line-by-line review comments, so GitHub needs a second export | Ten questions is a reasonable limit |
| Gerrit documents a JSON export with patch sets and comments | Holding back a message is rarely needed. If it's common, the developer has a lot to clear |

## 6. How we'll know it works

**Tests in code** cover the permissions, #1371's examples 1a to 10, missing sources, copies, coauthors, withdrawn permissions, remembered rejections, and every form the threat model lists. They're free to run.

**An independent case checks the method.** The two research histories were used to develop the method, so they can't show that it works on anything else.

1. We finish the instructions and record their commit.
2. A separate agent writes a new history and its answer key. It gets only a list of the kinds of cases to include, and never sees the method, the report, or the earlier histories. The history is in TypeScript, and some of its changes mix several decisions.
3. The key's fingerprint is committed before the first run, and nobody working on the method opens the key until the runs end.
4. The method runs twice from a clean session, following the usage guide as a second developer would.
5. Another agent grades both runs against the key.

It passes if all of these hold in both runs:

1. Every planted preference appears as a candidate or a question.
2. No planted non-preference or contradictory case becomes a candidate.
3. Every decision with an unstated reason gets a question that names both choices.
4. Nothing withheld reaches the prepared folder.

If it fails, we report that and bring the maintainer the result. A case used to fix the method no longer counts as independent, so another try needs a new one.

**These runs need separate approval.** We expect nine: two on the earlier histories to test the reasoning step, one to write the new case, two to analyze it, one to grade it, and three to show an agent using the finished guidance, leaving it out where it doesn't apply, and working without it. At the research's average of about 81,000 tokens each, that's roughly 730,000. The new case has larger changes, so it could cost more.

## 7. #1438's acceptance criteria

All seven stay as written.

| Criterion | Where it's met |
| --- | --- |
| A second developer can run it from a clean session | Sections 1 and 6 |
| #1371's rules and the separate permissions | Sections 2 and 4. Release waits for the approved procedure |
| Work from before AI comes first, and authorship is confirmed | The agent reads that period first and reports the periods apart. An account name proves nothing |
| Decisions, contrary cases, copies, and other explanations | The approved method, with code finding the copies |
| Pattern, hypothesis, and confirmed preference stay distinct | Section 3 |
| The developer decides each rule, and rejections are remembered | Steps 4 and 5. `decisions.json` keeps each answer |
| An agent can use the guidance, leave it out, or work without it | Section 6. The developer turns it on by giving an agent the file's path, so other people are unaffected |

Before release, #1371's approved rules replace the draft ones, and its examples have to give the expected results here. #1305 then gets the commands, the list of inputs, and a permission checklist.

## 8. Not in this version

1. Any tool that mines patterns or refactorings. We'd add one only if a real run shows the agent can't read everything.
2. Collecting history from GitHub or Gerrit. The guide gives the export commands, and the developer runs them.
3. Sources without storage permission.
4. Publishing, syncing, or installing the results.
5. Any claim that the guidance makes code better or work faster.
