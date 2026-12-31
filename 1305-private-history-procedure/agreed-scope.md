Learn a developer's confirmed preferences from repositories they authorize

## Goal

Run the history analysis skill (#1438) once on repositories the developer authorizes, and save the guidance they confirm as a private personal coding skill. #1504 then puts that skill to use.

## Context

Parent epic: #1302. The analysis has only run on made-up history so far. The earlier text of this issue limited the run to public projects. The maintainer has since decided that a private repository can be the source, as long as the developer authorizes it explicitly. #1302's rules already allow that.

## Visualization

No drawing: [#1504's sequence](https://github.com/aamarin/wfctl/blob/5ea442e0f651f5bfaefe5eead89df9f7cd11ac1d/docs/architecture/drawings/1504-personal-coding-skill-sequence.svg) shows where this run fits.

## Scope

Covers, in this order:

1. **A procedure.** The smallest set of steps to run the analysis on the machine that holds the repository. Preparing it needs no access to that repository.
2. **One list of decisions for the maintainer:** the source, what reaches the model, retention, cost, and the success criterion.
3. **The run,** only after the maintainer authorizes it.

Start small, with one to three repositories, public or private. Scan the full history inside the approved scope. No cutoff date or solo-project requirement applies. #1371's rules decide which choices are the developer's own.

Doesn't cover:

- putting the skill to use in a project (#1504), or measuring whether it helps (#1518)
- extra infrastructure for collecting or isolating history (#1461)

Dependencies: #1500 lands first, since it fixes the analysis skill's reading rules. #1371 and #1438 are done.

## Decisions and constraints

Decided by the maintainer on 2026-12-31:

- The developer selects and authorizes each source repository. Skip anything outside that permission.
- The source repository and the repositories that use the skill are independent.
- Source history, evidence, excerpts, attribution records, and analysis reports stay private, on the machine that ran the analysis.
- Before asking for authorization, say what the model receives, where it's processed, and how long it's kept.
- Only guidance the developer confirmed goes in the skill. It holds no identifying information, source excerpts, repository paths, or commit identifiers.
- Only the approved skill may later be kept in a private repository the developer owns.
- No public issue, PR, or file names a private source repository or describes what's in it.

Each of these needs its own authorization: reading real history, sending private source to a model, a paid run, and turning the real skill on. **This text authorizes none of them.** Existing access and data-handling obligations still apply.

What we checked on 2026-12-31:

- Verified: nothing requires the analysis to run on a particular machine. It needs Git, a coding agent, the repository, and a clone of wfctl, since the skill reads #1371's rules from it (`history_analysis/README.md`). wfctl itself doesn't have to be installed.
- Verified: Claude Code runs the commands on that machine, and sends what the agent reads to Anthropic. It keeps each session's transcript on the machine as plain text, for 30 days unless a setting changes that ([data usage](https://code.claude.com/docs/en/data-usage)).
- Verified: how long Anthropic keeps the data depends on the account. A personal plan is 30 days, or 5 years if the account lets its data improve models. The standard term for a commercial account is 30 days (same page).
- Verified: with Remote Control connected, the transcript is also stored on Anthropic's servers to sync it between devices (same page).
- Assumed: the clone of wfctl on that machine includes #1500's fix. Checking the clone's commit before the run settles it.

**Proposed, and the maintainer decides before the run:**

- **Success criterion.** Each accepted rule traces to confirmed decisions, its scope, and its exceptions, and is shown working on a fresh example. There's no minimum number of rules, and no claim of novelty, productivity, or a proven mental model.
- **Evidence threshold.** A candidate needs at least three independent decisions with a real alternative each time, and the project's own rules can't already explain it. We found no validated threshold, so the report says how the result changes with a looser one.
- **Effort limit.** At most 15 candidates, and about three hours of the developer's time: one to list the sources and confirm which code they wrote, and up to two to review the findings. At the limit, report what's known and mark the rest deferred.

## Acceptance criteria

- [ ] The procedure runs the analysis on the machine that holds the repository, and says what the model receives, where it's processed, and how long it's kept. Verified by following it on a made-up repository.
- [ ] No real history is read before the maintainer authorizes the source, the use, the model, and the cost. Verified by the dated authorization.
- [ ] Record the approved scope and actual coverage, including missing history and Unknown attribution. Keep evaluation tasks out of the source evidence.
- [ ] Review each candidate with the developer. Distinguish confirmed decisions, developer explanations, and hypotheses. Include contrary examples, changed preferences, and exceptions.
- [ ] Report what was learned about naming, domain modeling, abstraction, and complexity where supported. State where evidence was insufficient. Keep cosmetic conventions separate.
- [ ] Reconcile accepted, narrowed, rejected, deferred, and Unknown findings with the private evidence. Save only developer-approved guidance in a dated private `SKILL.md`. Demonstrate its use on a fresh example if any rule qualifies.
- [ ] The skill holds no name, email address, repository name, path, commit identifier, or source excerpt from the history. Verified by searching it for each one, and by the developer reading it.
- [ ] Nothing private from the run appears in a public place. Verified by reading what's staged, stored, or posted.
- [ ] Report effort and limitations. Leave measuring the benefit to #1518.

## References

- #1371: the rules for what counts as evidence, and [the limits it hands to this run](https://github.com/aamarin/wfctl/issues/1305#issuecomment-8189973669).
- #1438: the analysis skill. [Nobody has tried a correction in a new session](https://github.com/aamarin/wfctl/issues/1305#issuecomment-8227756118), and this run can settle that.
- #1504: puts the approved skill to use.

## Changes since filing

2026-12-31: explicitly authorized private repositories are allowed. The issue now starts with a procedure and one list of decisions, and four criteria were added about running on the developer's machine, authorization, and privacy. The earlier criteria are kept ([comment](https://github.com/aamarin/wfctl/issues/1305#issuecomment-8262873088)).
