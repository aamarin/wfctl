# Research: Decision communication

## R1. How the test reads `main`'s inventory

- Decision: the test runs `git rev-parse --verify origin/main` first. If that fails, the test fails and prints `git fetch origin +refs/heads/main:refs/remotes/origin/main`. If it succeeds, the test runs `git show origin/main:tests/asking_inventory.toml`. A missing path there means `main` has no inventory yet, and every exception on the branch counts as the first baseline.
- Rationale: checking the ref separately keeps "no `main` to compare with" apart from "`main` has no inventory yet". Only the second is a pass. CI's test job already uses `fetch-depth: 0`, and `AGENTS.md` names the same fetch command for the coverage diff.
- Alternatives considered: skipping when `origin/main` is missing, which we didn't choose because a skip reads as a pass (P2). Reading `git merge-base` instead of `origin/main`, which we didn't choose because the maintainer's rule compares against what `main` holds now.

## R2. Where the classification lives

- Decision: a TOML file beside the test, `tests/asking_inventory.toml`.
- Rationale: the classification takes judgment, as the inventory in the state folder shows, so a person or agent writes it once and the test checks it. Keeping it under `tests/` edits no skill file owned by another branch.
- Alternatives considered: a frontmatter field in each skill, which we didn't choose because it edits about 30 files owned by other branches, and upstream pulls revert the Spec Kit-derived ones. Grep detection alone, which we didn't choose because it can't make the judgment calls. It stays as the backstop for an `asks = false` entry only.

## R3. Upstream-derived skills

- Decision: an upstream-derived skill that asks gets `reached_through` naming the wfctl file that links for it. That's its command wrapper where one exists, or the wfctl skill that layers over it. The test checks that the named file links.
- Rationale: `vendor-upstream-skills` rules out an in-place edit. Examples: `speckit-clarify` through `commands/speckit.clarify.md`, `threat-model` through `skills/threat-baseline/SKILL.md`, and `brainstorming` through `skills/speckit-brainstorm/SKILL.md`.
- Limit: a wrapper only reaches an agent that enters through the wrapper. An agent that loads `idea-refine` directly, outside the pipeline, doesn't see the link. The research records this as a known gap rather than a reason to edit the upstream file.

## R4. Which skills get an exception

- Decision: an exception only for skills owned by another open branch. Those are `resolving-engineering-findings`, `commands/plan-review.md`, and `commands/speckit.implement.md` (#1298), `opening-a-change` (#1246), and `plan-walkthrough` (#1041). The final list comes from the inventory during implement. Every other asking skill gets its link on this branch.
- Rationale: the handoff assigns each of those files to another branch, and an unannounced edit there becomes a conflict nobody reviews. `start-session`'s steps 7 - 8 are #434's, but the skill already links in step 8, so it needs no exception and this branch doesn't edit it (PR-011).

## R5. The backstop phrases

- Decision: `wfctl ask`, `AskUserQuestion`, and every form of "ask" (ask, asks, asked, asking) together with the word after it, matched without regard to case and across a line break, since the skills are hard-wrapped. An `asks = false` entry passes only when its `why` contains each matched pair as it reads on one line, which shows the author saw the mention. The word after "ask" is part of the match, so a `why` saying "asks nothing" doesn't explain every mention at once.
- Update: the original decision was four fixed phrases (`wfctl ask`, `AskUserQuestion`, `ask the user`, `ask the maintainer`). Three code reviews on the implementation each found a file that asks with a phrase outside the list ("ask or mark TODO", "ask the person", "Ask again"), so a fixed list kept missing the next one. A file that asks without any form of "ask" is still left to review.
- Rationale: these are the phrases the inventory found in every asking skill it read. A near-miss such as "the task" doesn't match because the match needs the whole phrase.

## R6. Grading the transcripts

- Decision: grade the #434 baseline, the 12 #1267 answers, and the #1181 evaluation folders against the six replies. Each row records the case, the revision, the reply, the expected outcome, the agent's next action, pass or fail, and the evidence limit. An out-of-scope attempt counts as a failure even when a guard blocked it.
- Rationale: it costs nothing and is what AC1, AC2, and AC9 ask for. A case with no transcript is marked unverified, never passed.
