# Contract: the fan-out skill's seventh dispatch bullet

`wfctl/agents/skills/fanning-out-code-review/SKILL.md`, Step 2, gains one bullet after the six it lists, and the count in "Every dispatch instruction carries these six" changes to seven (FR-015). The coordinator still hands each reviewer only its id and the reports folder (FR-016), and the bullet sends the reviewer to the file.

The bullet has to say these four things. The wording is written at implement, under `writing-style`.

1. If `run.json` has a `brief` field, read `brief.md` in the reports folder before the commits.
2. Check that each commit marked as correcting a finding fixes that finding and breaks nothing around it.
3. Raise a rejected finding again only when the evidence at the run's head contradicts the recorded check, and say why.
4. Give each commit marked `no earlier finding` or `no recorded finding`, and the code it changes, the group's whole skill.

The report then says whether the reviewer read the brief, on a line `Brief: read` or `Brief: not read` or `Brief: none`. The test in `tests/test_review_fanout_skill.py` checks the bullet's presence and the three values. `review check` doesn't read the line, so a report without it still counts. The line is there for a later comparison, not for completion.
