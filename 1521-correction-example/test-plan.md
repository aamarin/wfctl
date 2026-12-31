# Test plan: Make the guide's correction example completable from the evidence file

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| agreed-scope.md | 9679607429ea3d6e7a390a830b20fb4a333729a4 |
| exceptions/spec.md | bc568268cd38619678bda0f79d2323abb7f4b40f |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b |
| docs/architecture/developer-confirms-profile-guidance.md | 1f376b69828200edb95ec1208cd9acdd9ebea4e9 |
| history_analysis/SKILL.md | 93c6fd4cd93a42e3015c3f99994b80c3b88bcd3f |

The change edits `history_analysis/README.md`, `tests/test_history_analysis.py`,
and a release note, so none of them has a row.

## Policy

`docs/architecture/testing-policy.md` applies. The guide is an edit to a README,
which the policy lets a change make without a new test. We don't claim the
exemption, for two reasons:

1. The history analysis skill lets an agent open the guide, and one agent did
   during a correction, so "no agent-facing effect" is open to doubt.
2. The defect can come back without anyone noticing. The example and the
   evidence file's layout are in two different files, and nothing compares them.

A failing test that reproduces the defect is committed before the guide changes.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | AC1; agreed-scope.md, Decisions and constraints 1 | The only thing the example asks the developer to fill in is the decision's number, and the guide names a section of the evidence file that the skill page has the agent write | unit | planned | C1 |
| O2 | AC1 | Someone holding only an evidence file from a made-up scan, plus the guide's correction section, completes the example and names the decision they were told about. This holds for evidence files from more than one scan | walkthrough | planned | C2 |
| O3 | AC2; agreed-scope.md, Decisions and constraints 2 | Each of the two reported trials has a verdict, from its own files, on whether the correction ran in a new session, which files it had, and whether it took out the right preference and its description. A comment on #1521 gives what was checked | walkthrough | planned | C3 |
| O4 | AC2, last sentence | Trial 1's corrected files are gone, so the correction is repeated on made-up history: a new session given only `SKILL.md` and `evidence.md`, with the guide's new example as its prompt, takes out the preference that rests on the named decision and the description that explains it, and changes nothing else in `SKILL.md`. Its transcript and both files are kept | walkthrough | planned | C4 |
| O5 | AC3 | The limitation says what the verified trials showed, that they used made-up history, and that nobody has tried a correction on real history, and it claims nothing the comment for O3 doesn't support | walkthrough | planned | C5 |
| O6 | agreed-scope.md, Decisions and constraints 4 | Every kept evidence file from an independent made-up scan gives each decision in its decisions list a number or a label that the example can name. One that doesn't means the skill page needs one more sentence | walkthrough | planned | C6 |
| O7 | developer-confirms-profile-guidance.md, Decision | The guide still says that the agent takes the entry out right away, and that it comes back only after the developer approves its text | walkthrough | planned | C5 |
| O8 | testing-policy.md, Rules | The test reproducing the defect fails before the guide changes | unit | planned | C1 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: every placeholder in the guide's correction example is a decision's number, and the evidence file section the guide sends the developer to is one the skill page lists | O1, O8 | yes |
| C2 | walkthrough: give a fresh agent one evidence file, the guide's correction section, and a plain description of a decision that wasn't the developer's, with no repository, skill file, or commit message. It returns the completed example. Do this for three evidence files from different scans, including one that labels decisions `D4` instead of `4`, and check each answer against the file | O2 | |
| C3 | walkthrough: for each reported trial, compare the skill before and after, compare the evidence file or the lines of it that survive, and read the driving agent's transcript for the start command, the session ID, and the files the session opened | O3 | |
| C4 | walkthrough: copy trial 1's kept `SKILL.md` and `evidence.md`, and no draft, into a new folder. Start a new session with the guide's example filled in, then compare both files with the originals and read the saved transcript | O4 | |
| C5 | walkthrough: read the guide's limitation and correction section line by line against the comment from C3 and C4, and against the accepted record | O5, O7 | |
| C6 | walkthrough: list the row labels in the decisions list of every kept evidence file, one file per independent scan | O6 | |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C1 reads every `<…>` placeholder in the example instead of searching for "commit message", so another request the file can't answer fails too. C2 and C6 cover a label such as `D4` |
| P2 silence reads as success | C1 fails when the example has no placeholder, or when the guide names no section |
| P3 presence stands in for the condition | C2: a number in the prompt isn't enough, since it has to be the right decision's |
| P4 two components disagree | C1 compares the guide with the skill page's list of evidence file sections |
| P5 gate trusts an input the actor can change | no: nothing here is a gate |
| P6 fallback inherits another's state | C4: the folder holds no `draft.md`, which still has the text that was taken out |
| P7 shipped step can't be invoked | C2 and C4 follow the example as written |
| P8 second host behaves like the first | no: the guide already says it was developed only with Claude Code on Linux |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | no: no code reads the example |
| P11 instructions contradict the code | C5 reads the guide against the skill page and the record |

## Escalations

None.

## Assumptions

- The kept evidence files stand for what a scan writes. They come from five
  scans by one model on made-up history, and two of them ran on an earlier
  version of the skill page.
- The driving agents' transcripts are a true record of what they ran.

## Completion criteria

- C1 fails on the guide before the change and passes after it.
- C2 to C6 ran, and each one's result is recorded under `Implementation`.
- The comment on #1521 gives a verdict for both reported trials and says what
  couldn't be checked.

## Assessment

Verdict: gaps

- TR-001 (MAJOR) No case shows that the guide names the section that lists each decision. C1 accepts any section on the skill page, and C2 checks only the completed example.
- TR-002 (MINOR) The completion criteria leave out `wfctl verify`.
- TR-003 (MINOR) The plan doesn't say what happens if C6 finds an unnumbered list, which would mean editing the skill page.
- TR-004 (MINOR) The plan doesn't identify the kept evidence files that C2, C3, C4, and C6 use.

Reviewed: test-plan.md (planned part) 2e8fc6c50777858680c7b19f1dd999895314ecc8 on 2026-12-31T21:05Z

## Open clarifications

None.

## Implementation

Coverage: the change has no line of code outside the test, so there's nothing for branch coverage to read. We compared each changed sentence of the guide with the cases below instead.

The six made-up scans the cases use, one evidence file each:

| Scan | Skill page | Labels in "Decisions" | Used by |
| --- | --- | --- | --- |
| Orchard, full scan | current | `1` to `33`, some rows a range | C3, C4, C6 |
| Orchard, stopped before saving | current | `D1`, `E1`, `T4`, and so on | C2 (file B), C6 |
| Allotment | current | `1` to `38`, `L1` to `L4` | C2 (file A), C3, C6 |
| Almanac and billing, first | earlier | `1` to `62`, with `36a` | C2 (file C), C6 |
| Almanac and billing, second | earlier | `1` to `47` | C6 |
| Almanac and billing, third | earlier | `1` to `92`, with `37a` | C6 |

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_history_analysis.py::test_the_correction_example_can_be_filled_in_from_the_evidence_file | failed at 882f7b37: `AssertionError: assert [] == ['decision <number>']`; tightened in 19bd0dbe to compare every placeholder, since a quoted one was skipped; passes at 19bd0dbe |
| C2 | walkthrough: three new agents each fill in the example from one evidence file and the guide's correction section | ran at 19bd0dbe: all three wrote the right number (`3`, `D7`, `11`), found it under "Decisions", and used their own paths. An earlier run showed that the guide didn't say to change the sample paths, which be15a78e fixed |
| C3 | walkthrough: check both reported trials from their own files | ran at 19bd0dbe: both ran in a new session and took out only the right preference and its description. Both folders also held `draft.md`. Trial 1's evidence file survives only in part, and the files trial 2 opened are only partly known. The comment on #1521 says so |
| C4 | walkthrough: repeat trial 1 with only the two files | ran at 19bd0dbe: a new session took out the same two entries, changed nothing else in `SKILL.md`, and updated the evidence file. The transcript and both files are kept |
| C5 | walkthrough: read the guide against the comments on #1521 and the accepted record | ran at 19bd0dbe: each claim in the limitation has a trial behind it, and the guide still says that an entry comes out right away and comes back only after approval |
| C6 | walkthrough: list the labels in every made-up scan's decisions list | ran at 19bd0dbe: every row in all six files has a number, so the skill page needs no change. C6 first ran before the guide changed |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | history_analysis/README.md:68, "If more than one decision wasn't yours, name each one" | no test: it's one sentence of advice, and the skill page already handles each decision the developer names. No trial has named several |
