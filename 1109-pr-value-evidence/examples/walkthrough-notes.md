# Walkthrough notes

Bodies: A = one-line-fix.md (repo template), B = one-line-fix-0.31.0.md, C = pr-1085.md, D = pr-1101.md.

## Checklist

(a) Every unmet success criterion is named in Summary.
- A: n/a, none unmet. Yes.
- B: n/a, none unmet. Yes.
- C: Yes. SC-001 (8 of 15 vs 13 of 15) is in Summary. I also listed acceptance criteria 5 and 8, which the PR left deferred, though the skill only says "success criterion".
- D: Yes, with a caveat. The source set no numeric criterion. Summary says that and names what is not done (#1088 stays open, F23 unresolved, agreement 9 of 17).

(b) No file inventory, no task IDs or branch history.
- A: Yes. Only `_sections.py` appears nowhere; the fix is described by behavior. Test path named under Validation, which the template wants.
- B: No, partly. The 0.31.0 "Changes Made" section asks for a list, and I named `wfctl/_sections.py` there. The old template's own Summary comment bans paths, so the template contradicts itself.
- C: Yes. I dropped the whole `Changes Made` path list. Test file paths remain under Validation. Finding IDs E1-E3, SC-001, "acceptance criterion 5/8" are criterion names from the issue, not task IDs.
- D: Yes. Script and checkpoint filenames appear in the Before/After drawing and `1088-...` names are kept as content. Borderline: they are the deliverable, not a file inventory.

(c) Nothing from a review panel.
- A: Yes. B: Yes.
- C: Yes. I dropped the CodeRabbit comment and wrote nothing about reviewers.
- D: Yes, with judgment calls. I removed "the review panel's 24 reviewers used 344,433 output tokens", the Codex/Copilot stand-in trade-off, and the "Codex out of credits" found-in-passing. The PR's subject matter is past panels' reports, and I kept that (the rubric, the 17 sampled findings), since it is the thing evaluated and not this branch's panel.

(d) No metric, benchmark, mutation, or formal-verification claim the source PR didn't produce.
- A, B: Yes, but the test name, the revert check and the before/after table rows are invented for a hypothetical. I wrote them as if done. A real run would need them to be true.
- C: Yes. The "about 2% duplicates" and 8/15, 13/15 figures come from the PR text.
- D: Yes. Token figures, agreement 9 of 17, digest, four check outputs all from the PR. One inference: "2 of 4 findings the heuristic would call from a fix" rephrases "2 of 4 sampled 'from a fix' were introduced by the fix".

(e) Sections left out, and whether each omit condition held.
- A: Left out Capabilities delivered (Summary names the one fix: held) and Limitations and decisions (nothing unmet, no risk, no decision waiting: held). Kept Before / After, because the skill says a one-line code change that flips a branch earns a drawing, though the template's own omit line ("no structure to draw, such as an edit that only rewords") arguably doesn't fire either way. Engineering details, Validation, Related work kept (no omit line).
- B: None left out; the 0.31.0 template has no omit lines. Four sections have empty answers (Trade-offs, Related, Deployment, Additional Context).
- C: Nothing left out. Capabilities: Summary names several things, so condition did not hold. Limitations: conditions did not hold.
- D: Left out Capabilities delivered (Summary names the one thing it delivers: held). Kept Before / After (counts positioned to compare). Deployment actions: none, omitted from Related work.

(f) Needs a spec? and Moves a boundary? answered with a reason, outside details/comments (repo template only).
- A: Yes, both, under Engineering details as headings, outside `<details>`.
- C: Yes, both, with the record names, Contexts line and step-none reason copied verbatim.
- D: Yes, both; the `<details>` block holds only method notes and the check table, placed before the two answers and closed.

(g) For 1101, effort reported and tables collapsed.
- D: Yes. Effort is a visible line under Validation. The four-row check table and method notes are in a `<details>` block; limitations stay in the visible Limitations section, with a line in the block pointing back to them.

## Where the skill was unclear, contradictory, or missing

1. Before / After for a one-line fix. Skill: "a one-line code change that flips a branch still earns a drawing." Template: "Omit this section when the change has no structure to draw, such as an edit that only rewords or reorders text." The two don't point to the same test. I followed the skill. A reader of only the template would omit it for the fence bug.

2. Old template vs the no-file-inventory rule. Skill Step 4 says nothing on an old template's "Changes Made" heading, which asks for a list, while the same template's Summary comment bans paths. The "no file inventory" rule exists only in the new template's comments, so the skill gives no answer for 0.31.0. The skill line "A template with no such line, such as one seeded by an older wfctl, has every section answered" covers only omission.

3. One closing issue. Template: "One PR closes exactly one issue." PR #1085 closed #1057, #1082 and #1083. The skill's "Name the issue in the form the tracker parses" bullet doesn't cover several. I kept one `Closes` and listed the other two without a keyword, which changes what the PR does in the tracker.

4. Unmet criteria that are not success criteria. Skill: "name each unmet success criterion in one line there". #1085 left two acceptance criteria deferred (Jira, new SVG attachment) beside one missed success criterion. The skill is silent on whether a deferred acceptance criterion belongs in Summary. I included them, which lengthens Summary.

5. No target, no number. For #1101 there was no success criterion with a target. The skill has no line for "the work answers a question and sets no target"; I wrote that explicitly.

6. Same fact in two places. An unmet criterion goes in Summary and in Limitations ("The section for limitations and decisions gives the detail"), and the plan's escalation answers go under Validation ("Put them under the template's section for validation"). SC-001 is both (E3). The skill doesn't say which wins, so I wrote it three times (Summary, Limitations, Validation as a pointer).

7. Where effort goes. The table says when to include research effort, time, or token cost, but not where. I put it in Validation. Also "an existing obligation requires it" is the only hook for #1101 (it compares against #1062's pilot budget); whether that counts is a judgment.

8. Panel facts as subject matter. Skill Step 1: "None of the panel's output goes in the description" and Red flags: "any mention of the review panel". #1101 evaluates past panels and also records that Codex and Copilot were unavailable for its own panel. The skill doesn't say whether evaluating panel reports is allowed, or whether reviewer availability counts as panel output. I dropped the stand-in facts and kept the evaluated findings. The stand-in line was also the only place the PR said which calls "no person approved", so dropping it loses a disclosure the template asks for ("name each call you made on your own"). The skill gives no way to resolve that.

9. `Contexts:` line. The repo template leaves a bare `Contexts:` line after the comment. Skill: "Placeholders in brackets are replaced, not left" does not cover a bare label. Unclear whether a hypothetical change with no domain page should keep it. I kept it with "none" and a reason.

10. Hypothetical evidence. Skill: "Evidence comes from the branch, not from your session." For the one-line fix there is no branch, so test names, the hand revert check and the table rows are made up. The skill has no rule for a body with no evidence yet; a real run must not write them unless done.

11. Drawing form. Skill says a branching flow should be mermaid with "no `subgraph`" (for chains), and the source #1085 used subgraphs. The skill's rule is written for chains; a before/after flow with branches falls between that and the "set split in two" table row. I drew only the After flow as mermaid with no subgraph and the Before as one line.

12. `check-body` was not run, since the task forbids running more than writing text. None of these bodies is validated against it. In particular whether `Needs a spec?` under `## Engineering details` as `###` headings satisfies it is untested here.
