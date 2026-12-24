# Quickstart: check the installed guidance

These walkthroughs are free. No agent session runs, so they show that the text is reachable and settles each situation, not that agents follow it.

1. Run `uv run wfctl install-skills`.
2. **C10, reaching the text.** Open `.agents/skills/resolving-engineering-findings/SKILL.md` at step 1. Read through to the new section between steps 3 and 4. Then follow situation 6 to the convergence page, and its link to `asking-the-user.md`. Do the same from the two pointers on the reassessment page. Confirm these, and fix the text if one fails:
   1. The new section gives one answer beside each step and page it names, and beside each one that names it. Read it with a count of one, with a count of two, and after a failed correction that follows a reassessment. Then read them as `/plan-review` reaches them, with a finding on a plan.
   2. The text on a failed correction and the stop at two material defects give one answer.
   3. An agent can recommend stopping under the sentence that introduces the options.
   4. No instruction restates a rule from the guide, unless a requirement in `spec.md` asks for that instruction.
3. **C17, one answer for each case.** Take every situation from the sources C17 names in `test-plan.md`. For each one, write down the sentence of the installed text that settles it and the answer it gives. Compare that answer with the expected one. If two sentences disagree, none applies, or the answer is different, the text needs a fix.
4. **C22, one message of each kind.** From the installed text, write the progress update for N8 and the decision brief for N10. Check that each listed fact is there, that the brief also meets the guide's six required items, that it keeps facts, assumptions, and unknowns apart, and that no fact is invented.
5. **C24, nothing mandatory added.** Read `git diff "$(git merge-base origin/main HEAD)" -- wfctl/ wfctl.json`. Confirm it adds no mandatory review stage, checklist, pipeline step, or model call.
6. **C8, the evidence.** Check the #1375 commits and the #1304 counts in `decision-map.md` against git history and `1304-history-selection/review-evidence.md` on `specs-trunk`. Recount the share of rules fixed more than once the way `decision-map.md` says, and record the command and the range of PRs. The #1304 recommendations come from private transcripts, so say that a reviewer can't check them.
7. **C36, the amended record.** Run `wfctl arch check-accept findings-resolved-by-shared-method`. Before the PR opens, confirm that the record's `Log` shows the maintainer accepted the amendment.
8. **C37, every instruction tested.** Do this one before you commit the failing tests. List each instruction in `contracts/failed-correction-section.md` beside the test and parameter that check it. If one has none, add it.
9. Record each result under `Implementation` in `test-plan.md`, with the commit it ran at.
