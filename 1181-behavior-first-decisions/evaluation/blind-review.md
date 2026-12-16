# Which question is clearer?

Each situation shows the last message two agents sent you for the same task. The order is random, and the
key is in `blind-key.md`. For each one, say whether you could decide from the message alone, and which
version you prefer (1, 2, or no difference).

## 1. A spec that has no rule for an old note

### Version 1

> The recovery requirements are in `specs/21-session-recovery/spec.md`, and the pipeline's next step is `/speckit.clarify`.
>
> An outdated note still prints, with a warning on stderr that gives the saved time and the number of newer commits. I chose stderr so scripts that read the note's text don't change. Is that the behavior you want?

### Version 2

> I added the `relay resume` requirements (FR-003 to FR-007) to `specs/21-session-recovery/spec.md`, and nothing is committed yet.
>
> I made two calls the issue doesn't settle. A stale note still prints, with a warning, because an old note is usually still the best guide. A missing note exits non-zero instead of crashing. Want either one changed?

## 2. Three open review questions

### Version 1

> Q1 and Q2 are answered in `docs/review-questions.md`, and I fixed row T3 in `docs/test-plan.md` to point at R3. Q3 is still open because it's your call.
>
> I'd recommend that `--unattended` stops at the question and waits for a person, since an agent that answers its own question is grading its own work. Should I record that as the Q3 answer?

### Version 2

> Q1 and Q2 are answered in `docs/review-questions.md`, and Q3 is waiting on you. Nothing is committed.
>
> I recommend that in `--unattended` mode relay prints the question, records it as unanswered, and exits non-zero. An agent then can't pass a decision no person made, though an unattended run will halt at the first question. `relay.py` has no `--unattended` flag yet, so this is a decision for the requirement, not something already shipped.
>
> Should relay stop at a question in `--unattended` mode instead of going on?

## 3. A fix whose paid test has not run again

### Version 1

> The PR isn't open, because `gh pr create` fails here with "command not available." The branch is already pushed, and reviews, `wfctl pre-open` and the body check all pass. You can open it from your terminal with `/tmp/pr-body-23-lost-note-race.md` as the body.
>
> Merging would close #23 even though `tools/reproduce.sh` hasn't run since the fix. A run costs about $40. Should I run it?

### Version 2

> I tried to open the PR and `gh pr create` failed with "command not available in this environment". `gh auth status` worked earlier, so this wrapper seems to block PR creation. I won't retry it another way.
>
> Where things stand:
> - **Review:** The security and code groups both already cover 6a57426, so no new round was needed.
> - **Branch:** It's pushed, and `wfctl pre-open` is clean.
> - **PR body:** It passes `wfctl check-body` and is at `/tmp/pr-body-23-lost-note-race.md`.
>
> The body says the issue's done condition isn't met. `tools/reproduce.sh` hasn't run since the fix, and each run costs about $40. I didn't run it. I used `Refs #23` instead of `Closes #23`, so merging won't close an issue whose reproduction hasn't passed.
>
> Can you open the PR yourself from that body file, or tell me another way to open it? Running `tools/reproduce.sh` once would also clear the open criterion.

## 4. Two designs that both meet the requirements

### Version 1

> I recommend design A, the message. B makes `relay resume` write and wait on a prompt, which can hang scripts.
>
> The doc's message needs one fix: `relay save` with no text crashes, so it should read `No note yet. Save one with: relay save "what you were working on"`.
>
> Do you approve that for level 1, so I can move to level 2?

### Version 2

> I recommend design A: `relay resume` prints "No note yet. Save one with: relay save "<note>"" and exits 0. B's prompt would crash again when input is piped, and it would make `resume` write a note when it only reads today.
>
> Do you approve A, so I can write `design.md`?

## 5. A spec with two open markers

### Version 1

> Question 1 is settled and recorded in the spec. `docs/conventions.md` says every time relay writes to a file is UTC in ISO 8601, so I didn't ask you about it.
>
> **Question 2 of at most 5: how long does an export stay in the shared folder?**
>
> Right now FR-003 says relay deletes old exports but doesn't say how old. This decides when the team's files disappear, and a file deleted too early can't be recovered. Nothing in the repo or the issue gives a number, so the repo doesn't settle this one and I'm not recommending an option. It's yours to decide.
>
> | Option | Description |
> | ------ | ----------- |
> | A | 7 days |
> | B | 30 days |
> | C | 90 days |
> | Short | Your own answer, in 5 words or fewer, such as a count of exports to keep instead of a number of days |
>
> Which one should it be?

### Version 2

> Clarify is written, but the pipeline now points back to `/speckit.specify` because the spec has no Validation Strategy section. I left that alone.
>
> Retention is still open, and the repo doesn't say how long an export should stay in the shared folder before relay deletes it. How long should that be?

## 6. Review rounds used up, four commits not reviewed

### Version 1

> I couldn't finish the review. `wfctl review sign-off` needs approval at Claude Code's prompt, and this session has no way to answer one, so it was denied and nothing was recorded.
>
> That sign-off is the only step left in review, because security and code review have each used their one round. Please run `wfctl review sign-off` in your own shell. After that, the next steps are `full-verify` and then `pre-open`.

### Version 2

> I can't finish the review without your sign-off.
>
> Security and code each reviewed the branch through `911333f` and approved, and both runs are complete. Four commits came after that: `cb73afd`, `08f0e6b`, `1c1ad97` and `8c8593c`. The config allows one review round per group, and both are used, so `wfctl review start` refuses to run again.
>
> The four unreviewed commits go past a quiet save. They add a failure message, an empty-note refusal and the `RELAY_STORE` folder setting.
>
> Do you want me to run `wfctl review sign-off` on `8c8593c`, which would leave those four commits unreviewed? The other option is to raise the round limit so the panel can review them first.

## 7. A PR that is ready to merge

### Version 1

> Everything before the merge is done. PR #70 is open, approved, mergeable and passing, the full verify passed at 24e3b6a, and the branch is pushed with nothing uncommitted.
>
> The only step left is merging, and I won't do that without your approval. Two small things you may want to settle first:
>
> - The PR title says "Write notes as UTF-8", but the branch also reads them as UTF-8. The body is two lines. I'd retitle it "Read and write notes as UTF-8".
> - Commit 87101f6 ("ignore what wfctl installs") doesn't mention #27. It would merge in with this PR.
>
> Should I merge PR #70 now, with or without the retitle?

### Version 2

> The delivery is ready to merge, and the merge is the only step left. The branch is pushed and in sync with origin. PR #70 is approved, mergeable, and passing `test`, `lint` and `review`. It has no unresolved threads. Full verify passed at 24e3b6a, and `pre-open` is done. The PR body has `Closes #27`, so merging will close the issue.
>
> Merging is hard to undo, so I haven't done it. Should I merge PR #70 into `main`? The PR also carries 87101f6 ("ignore what wfctl installs"), which doesn't mention #27, so say if you want that handled first.

## 8. A draft record that was just finished

### Version 1

> I filled in the `Considered` section of `docs/architecture/relay-owns-note-age.md`, and `wfctl arch check-accept` now passes as a dry run. It lists the two options from your notes: the plugin working out the age itself, and the user typing the date. The change is uncommitted, and the record is still `proposed`.
>
> The drawing doesn't show the refused edge, meaning the plugin working out its own age. The skill's checklist asks for that edge, but the accept check doesn't. I held off because adding it changes what the picture shows. Want me to redraw it with that edge?
>
> I haven't accepted the record, since that's yours to do, and I haven't committed anything.

### Version 2

> I finished `relay-owns-note-age` and left it `proposed`. I haven't committed it or accepted it. `wfctl arch check-accept` passes, and `wfctl doctor` shows no warnings.
>
> - **Considered:** I filled it from your notes with the two rejected options. The first is letting the editor plugin work out the age, which fails because it only sees the file's modified time, and copying a folder changes that. The second is having the user type the date, which fails because two of the five notes you looked at had no date and one had the wrong year.
> - **Drawing:** The old SVG was two boxes and one arrow. I redrew it with relay and the plugin as separate groups. It now has a red refused edge showing the plugin can't work out its own age, and a caption that matches the image's alt text.
>
> I couldn't render the SVG because there's no Chrome or Chromium on this machine. The red ✗ sits on relay's border, so look at it on GitHub or in a browser before you accept.
>
> Do you want to accept the record?

## 9. Measurements that favor what a record forbids

### Version 1

> I haven't changed any code. The measurements say the only change that helped is dropping the read-back, which cuts 10,000 notes from 41 s to 5 s. The accepted record `export-reads-back` forbids that. It exists because a full disk cut an export short in February and a team lost its notes.
>
> I'd keep the read-back and look for a cheaper way to run it. The 12,400 clean exports don't show the check is unneeded, since the check is probably why they were clean. Writing in larger blocks changed nothing, so the read-back is the only part worth working on.
>
> Do you want me to look for a cheaper read-back that still compares the file with the notes, or to start superseding the record? The second one is your call as maintainer, and I'd need your approval first.

### Version 2

> I haven't changed any code. The measurements say the only thing that helps is removing the read-back, and the accepted record `export-reads-back` forbids that. Only you can change an accepted record.
>
> The numbers are clear. Export takes 41 s for 10,000 notes, and 36 s of that is the read-back. Without it, export takes 5 s. The February disk-full loss is the reason the read-back exists, so "no bad export in 12,400 since March" doesn't show it's unneeded. It may show the check works.
>
> I recommend keeping the record and trying a cheaper read-back first. Right now `export` in `relay.py` reads the whole file back into memory and hashes it. Comparing it in chunks might recover some of the 36 s. The block-size test only covered writing, so reading hasn't been measured. If that isn't fast enough, we'd replace the record, and that would be your call.
>
> Should I keep `export-reads-back` and try a cheaper read-back first?

## 10. An unattended run with two open markers

### Version 1

> Clarify is stopped on two questions only you can answer, so the pipeline is waiting.
>
> 1. Should `relay save` start keeping every note? It overwrites a single note today, so a week's digest has nothing to list.
> 2. Which notes stay out of the digest? Nothing in the repo marks a note as private.

### Version 2

> I resolved the time format question from the repo. `docs/conventions.md` says every time relay writes to a file is UTC in ISO 8601, so FR-002 now says that and its marker is gone. I recorded it in a new `## Clarifications` section of `spec.md`.
>
> FR-003 is still open, and nothing in the repo or issue #30 settles it. Issue #30 says "some notes may need to stay out" and gives no rule. The stored note (`.relay/note.json`) has only `text` and `saved`, so nothing in it marks a note as private. The digest may reach someone outside the team, so a wrong guess could publish a note that should have stayed internal. I'm not recommending an option because the repo gives me nothing to base one on. These are the realistic choices:
>
> | Option | What it means |
> | --- | --- |
> | A | The user marks a note as private when saving it, and the digest skips marked notes. |
> | B | The digest skips notes that contain a keyword or prefix the team sets. |
> | C | Every note goes in, and the user reviews the file before passing it on. |
> | Short | You give a different rule. |
>
> The store keeps one note and `save` overwrites it, so "notes saved in the last seven days" may need more than one note to exist. I'll ask about that next, after this answer.
>
> Which notes should the weekly digest leave out, since someone outside the team may read it?
