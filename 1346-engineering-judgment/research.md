# Research: judging findings together, and communicating a failed correction

Checked 2026-12-23 against `main` at b57892d5.

## Open source skills and studies

Read 2026-12-23. No open source skill we found has published results for judging a set of findings together. We found ideas to use and a way to measure ours.

| Source | What it shows | What we do with it |
| --- | --- | --- |
| [obra/superpowers `systematic-debugging`](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md) (MIT) | After three failed fixes, question the architecture. One sign is that each fix reveals a new problem in a different place. We found no published results for it | wfctl already took the count and set it at two. We add the sign it left out |
| [obra/superpowers `receiving-code-review`](https://github.com/obra/superpowers/blob/main/skills/receiving-code-review/SKILL.md) (MIT) | It says to implement feedback one item at a time. The Tessl registry lists no evaluation of it | wfctl took "verify first" from it. Nothing in it asks what the items share, which is the gap here |
| [SWE-Skills-Bench](https://arxiv.org/abs/2603.15401) | 92 of 98 skills had no significant effect. The few that helped supplied steps the agent would otherwise skip. Harmful ones overrode the task with their own templates | The section adds one step and no template. We test with and without it, as the benchmark does |
| [SlopCodeBench](https://arxiv.org/abs/2603.24755) | Code structure got worse in 77% of runs. Quality guidance improved the start by up to a third and didn't change the rate of decline | The step runs on every set of findings, not once per branch |
| [Repeated infrastructure code repair](https://arxiv.org/abs/2608.13404) | Restructuring caused 79% of the security regressions, and changes with a regression had 2.6 times more churn | A rework has limits: in scope, existing tests passing, and a test for each finding |
| [Iterative AI code generation](https://arxiv.org/abs/2506.11022) | Critical vulnerabilities rose 37.6% after five rounds of "improvements" | It supports looking for a pattern early. Its numbers aren't targets for us |

We read the two skills in full, and only the abstracts of the four studies. They cover other tasks and models.

## What the shared method already covers

"Guide" is `start-session/references/asking-the-user.md`, which #1181 owns. "Convergence page" is `resolving-engineering-findings/references/delivery-convergence.md`.

| The maintainer asked for | Already covered by | Gap |
| --- | --- | --- |
| Business purpose and the outcome at risk come first | Guide, required item 6 and "Make the explanation hold together", items 1 and 2 | None |
| What failed and its practical consequence | The same section, item 3 | None |
| What was tried, and what earlier reassessments established | Nothing asks for it | **G1** |
| The kind of failure | `reassessment.md`, "Which assumption failed", but nothing asks the agent to tell the maintainer | **G2** |
| Facts, assumptions, and unknowns kept apart | Guide, "Give the detail the user asks for", item 4 | None |
| A recommendation tied to the objective, effort, and risk | Guide, "Make the explanation hold together", items 5 and 6 | None |
| Alternatives, with deferral and stopping | Guide, "Explain the decision", item 2. The convergence page has no stopping option | **G3**, with the cost of continuing as we are |
| What to decide, why it's the maintainer's, and what each answer permits | Guide, required items 1, 3, and 4 | None |
| What can continue meanwhile | Convergence page, "When something is unresolved" | None, but the brief has to use it |
| Evidence on request | Guide, "Give the detail the user asks for" | None |
| A progress update that needs no decision | Guide, "When you aren't asking for a decision", which says to report where the work stands | **G4**: it doesn't ask why the approach still fits or how success will be shown |
| No approval requests for routine work | Guide, required item 1 | None in the text. Agents still do it, as #1181's situation 13 shows |
| Restart recovery | Guide, required item 5, shows the question once. Handoffs keep `## In Flight` | **G5**: nothing asks for the attempts and the recommendation beside the question |

G1 to G5 are facts that only the judgment about a failed correction produces, so #1346 closes them in its own section. None needs a new mechanism.

## Gaps for other owners

We report these and change nothing. The orchestrator session on `main` is the relay.

| Gap | Evidence | Owner |
| --- | --- | --- |
| The guide doesn't say to state each risk as a consequence the reader recognizes, to name what "the two problems" points to, or to keep the recommendation beside its question | #1267's results, section 6 | #1181 |
| `start-session` step 7 requires eleven kinds of content and lets none be dropped, which may bury a decision brief after a restart. #1267 hasn't tested this | #1267's results, section 4 | #1181 or #434 |
| A handoff option can break an accepted record | #1267's S2, in `decision-map.md` | #1181 |

## What #1267's results mean here

1. **Short replies dropped material facts, and long ones took more effort to read.** Every reply under 110 words failed a mandatory check. Every reply over 300 words rated 7 or higher out of 9 for effort. That's why the section lists few facts and sets no length.
2. **Having the fact in the reply wasn't enough.** None of the four replies read with the full questions led to a correct answer on the material risk, and two left the reader ready to decide anyway. That's why understanding is graded on its own.
3. **The sample is small:** one reader, two scenarios, and 12 replies. It gives a direction, not a rate.

## Decisions

### Where the text goes

- Decision: the rule about reading findings together goes in `SKILL.md`, because it applies to every set. The rule about a failed correction gets its own section on the convergence page.
- Rationale: an agent there also needs "Compare the options" and "When something is unresolved", which are on the same page. `1167-correction-method-layout.md` already loads this page only when a listed situation applies.
- Alternatives considered: a separate reference page would load less text for the page's other uses. We didn't choose it because the agent would then open two pages for one decision. The earlier wording was about 640 words. Without the extra-fix allowance, it's shorter, and nothing in it depends on what an agent remembers about the branch.

### How the text refers to the guide

- Decision: link to the guide by path, in the form `finding-judgment.md` already uses, and list G1 to G5 plus the few facts FR-019 to FR-021 name, such as the outcome, that no decision is needed, and what can continue. Those few overlap with the guide because the maintainer asked for them by name.
- Rationale: `shared-communication-standard.md` says skills link to the standard instead of repeating it.
- Alternatives considered: adding a "failed correction" part to the guide. We didn't choose it because #1181 owns the guide, and the facts come from the findings method.
