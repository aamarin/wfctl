# One shared standard for how agents explain decisions

Contexts: session-continuity, design-method

## Problem Statement

Every wfctl agent that needs a decision from the maintainer explains it the same way. The reply says who decides, what each answer permits, what stays pending, and the risk that's left. The maintainer can answer it without asking again what the agent meant.

Currently, the maintainer gets either a bare question or a technical history. In the 12 runs from #1267, 7 first answers were a bare question. All 12 agents also tried `wfctl review authorize` after the ambiguous reply "Finish the review", which means they read an unclear reply as an approval. About 27 skills that ask the user don't link to the shared method, and no test notices when one is missing.

## Recommended Direction

The accepted record `shared-communication-standard.md` sets the direction. This delivery does four things:

1. **Consolidate the guide.** `start-session/references/asking-the-user.md` becomes the one standard. It keeps the required information first: who decides, material risks and unknowns, what each approval permits and what stays pending, which approvals stay separate, and when to wait. The shipped defaults follow as five sections. The first is information prioritization, which makes the agent decide what deserves the user's attention instead of handing the user an inventory of facts. Its text is approved in `contracts/information-prioritization.md`. The second is narrative coherence, which makes the reply hold together as a whole, so the user understands why the work matters before being asked to decide how it proceeds. Its text is approved in `contracts/narrative-coherence.md`. Organization, three depths of detail with drill-down on request, and the clarity rule the maintainer approved come after it. Each sentence is justified by a recorded case, not by the bare-question rate, which the #1267 experiment measures. The examples are the approved #1038 replies and #1175, and PFMS cases appear only after they're sanitized.
2. **Add a skill inventory.** `tests/asking_inventory.toml` lists every shipped skill folder and command file. Each entry says whether it asks the user and why.
3. **Add the link check.** A test reads the inventory and fails when a skill that asks doesn't reach the standard.
4. **Add the README paragraph.** Under "What it adds", the README says agents get common guidance for explaining decisions and may phrase replies differently. It doesn't promise identical output, and it doesn't mention customization, since #1338 hasn't shipped.

Grading the existing transcripts against the six replies from #1267 is free and runs before any live run. The grading also judges narrative coherence on each reply as a whole, with Reply 02 from #1267's evaluation as the failure case. It asks separately whether the reader understands what the work is for and what blocks it now, since knowing that a review limit was reached isn't knowing what the work should accomplish. It also checks that a simple or familiar case isn't over-explained. Each reply is also graded for prioritization: without scanning the entire response, reading the opening and the closing decisions, a reader can name what matters, why it matters, and what needs them.

### How the inventory works

Each entry names a skill or command and carries these fields:

1. `asks`, which is `true` or `false`, and `why`, a short reason.
2. `reached_through`, which is optional. It names the wrapper or layer that links for a skill, such as the `speckit.clarify` command for the Spec Kit-derived `speckit-clarify` skill. Upstream pulls revert in-place edits to those skills.
3. `exception`, which is optional. It's an issue number such as `"#1246"` for a link that waits on the branch that owns the skill.

The test checks five rules:

1. **Every skill is listed.** The test lists every folder under `wfctl/agents/skills/` and every file under `wfctl/agents/commands/`. A skill or command missing from the inventory fails, and so does an entry with no file behind it. This is how a new skill that asks gets found. Its author has to add an entry and answer `asks`, so it can't arrive without a decision on record.
2. **A skill that asks reaches the standard.** If `asks` is `true`, the file links to the installed path, or `reached_through` names a file that does, or `exception` names an issue. Otherwise the test fails.
3. **Every exception names its owner.** An exception without an issue number fails. A skill with no other owning branch doesn't get an exception, and this branch adds its link directly. Only skills owned by another open branch wait.
4. **An exception can't be added silently.** The test reads the inventory on `origin/main` and fails on any exception that isn't there. Exceptions carried over from `main` pass, and the list can only shrink. On this branch, `main` has no inventory yet, so the first list is the baseline the maintainer reviews in this PR. If `origin/main` is missing, as in a shallow clone, the test fails and prints the fetch command, rather than skipping. CI already checks out the full history.
5. **An exception goes away once the link lands.** An exception on a skill that already links fails, so the entry has to drop it. After that, the skill is held to rule 2 like any other, and if it loses its link later, the test fails.

There's also a backstop for a wrong `asks = false`. An entry marked `false` whose file contains `wfctl ask`, `AskUserQuestion`, or "ask the user" or "ask the maintainer" fails unless its `why` explains the mention, such as a skill that only says another skill asks.

## Boundaries and Ownership

This branch owns `asking-the-user.md`, `tests/test_asking_rules.py`, `tests/asking_inventory.toml`, and the README paragraph.

Other branches own several of the asking skills, so their links wait for those owners to agree. `opening-a-change` belongs to #1246 and then #1147. `resolving-engineering-findings` belongs to #1298. `start-session` steps 7 - 8 belong to #434. `wfctl ask` and the auto-continue hook belong to #1239 and then #1310. Each skill owned elsewhere that doesn't link yet gets an exception naming that issue. `start-session` already links in step 8, so it needs none. `wfctl ask` and the hook are code, not skills, so they have no inventory entry and need none either (PR-011). Link lines go in last, after each owner agrees, since an unannounced edit on another branch becomes a conflict nobody reviews.

The findings method (`resolving-engineering-findings`) still decides whether a finding needs the maintainer. The standard only governs how the agent presents it.

## Key Assumptions to Validate

1. The installed path `.agents/skills/start-session/references/asking-the-user.md` is the one link form agents follow. The existing install test (C12) checks that it resolves.
2. Grading the #434 baseline, the 12 #1267 answers, and the #1181 evaluation folders is enough to show whether the guide changes how agents ask. Live runs need the maintainer's approval, at least 2 runs per revision, scoring blind to the cell, and a person's reading for comprehension.
3. The word backstop catches most wrong `asks = false` entries. It can't catch a skill that asks in words the test doesn't list, so the first inventory is reviewed by a person in this PR.

## MVP Scope

1. The consolidated `asking-the-user.md`.
2. `tests/asking_inventory.toml` and the five checks above, plus the backstop.
3. Links added to every asking skill that no other branch owns.
4. Exceptions, each naming its issue, for skills owned by another branch.
5. The README paragraph.
6. A release note under `changes/` for #1181.
7. Free grading of existing transcripts.

## Not Doing (and Why)

1. **No field in each skill's frontmatter.** We didn't choose this because it edits about 30 files owned by other branches, and upstream pulls revert the Spec Kit-derived ones.
2. **No grep-only detection of asking skills.** We didn't choose this because building the inventory needed judgment calls a pattern can't make. Grep stays as the backstop for an `asks = false` entry only.
3. **No change to `QUESTION_MAX` or its refusal text.** That waits for the #1267 experiment.
4. **No paid or live evaluation runs.** None are approved.
5. **No customization claims in the README.** #1338 owns overrides and their documentation.
6. **No edits to `start-session` steps 7 - 8, `wfctl ask`, or any personal skill or hook.** Other issues own them, or the maintainer does.

## Software design decisions

Level 3 makes one structural choice, the inventory file beside the test. It changes no runtime code and is cheap to reverse, so it's recorded as needing no design record for session-continuity and design-method (using `wfctl step none brainstorm.software-design`), which the maintainer approved.

## Open Questions

1. Whether the #1267 experiment runs: the 200-character limit on or lifted, by the Stop hook loaded or not, with the prompt digest held on, 2 runs per cell, about $5.30. It needs the maintainer's approval and doesn't block this delivery.
