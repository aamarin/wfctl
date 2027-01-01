Learn a developer's confirmed preferences from repositories they authorize

## Goal

Run the history analysis skill (#1438) once on repositories the developer authorizes, and save the guidance they confirm as a private personal coding skill. #1504 then puts that skill to use.

The skill covers three dimensions of how the developer works:

1. **Personal coding style:** naming, vocabulary, code organization, readability, formatting, and other conventions.
2. **Mental models:** how they think about a problem, model the domain, break down complexity, and assign responsibilities.
3. **Engineering judgment:** how they weigh alternatives, manage dependencies, and decide when an abstraction or added complexity is justified.

Cosmetic conventions are valid preferences, but they don't meet this goal alone.

The purpose is #1302's: to help coding agents produce software that the developer can independently understand, maintain, debug, and extend, including when AI services are unavailable.

## Context

Parent epic: #1302. The analysis has only run on made-up history so far. The earlier text of this issue limited the run to public projects. The maintainer has since decided that a private repository can be the source, as long as the developer authorizes it explicitly. #1302's rules already allow that.

## Visualization

No drawing: [#1504's sequence](https://github.com/aamarin/wfctl/blob/1325d757ce4bc57602df5e57de70fb8c8bc1d0b0/docs/architecture/drawings/1504-personal-coding-skill-sequence.svg) shows where this run fits.

## Scope

Covers, in this order:

1. **A procedure.** The smallest set of steps to run the analysis on the machine that holds the repository. Preparing it needs no access to that repository.
2. **One list of authorizations for the maintainer:** the source, the model, where it's processed, retention, subscription usage, and privacy. The limits and success criteria are already decided below.
3. **The run,** only after the maintainer authorizes it.

Start small, with one to three repositories, public or private. Scan the full history inside the approved scope. No cutoff date or solo-project requirement applies. #1371's rules decide which choices are the developer's own.

Doesn't cover:

- putting the skill to use in a project (#1504), or measuring whether it helps (#1518)
- extra infrastructure for collecting or isolating history (#1461)

Dependencies: #1500 and #1521 land before the run. The first fixes the analysis skill's reading rules, and the second fixes the guide's correction example. #1371 and #1438 are done. Nothing else has to land first.

**Before the run, the maintainer measures the repository on their own machine** and shares only the totals. If one session can reasonably hold the history, the run uses the analysis skill as it is. If it can't, this issue names the specific limit before any work on batches resumes. There's no fixed size limit.

These are deferred, and none of them blocks the run: batches (#1529), a date range (#1522), installing and updating skills (#1513), guided setup (#1517), loading the skill automatically (#1442), and measuring the benefit (#1518).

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

**How the run is judged,** decided by the maintainer on 2026-12-31:

- **Three outcomes are reported separately:**
  1. **Analysis completed.** It followed the approved method, stayed in the authorized scope, and reported its findings and limits accurately. It can succeed even if the developer confirms nothing, and the evidence bar isn't lowered to produce a preference.
  2. **Personal coding skill accepted.** It produced a private `SKILL.md` with only confirmed guidance. Each rule traces to confirmed decisions, its scope, and its exceptions, and is shown working on fresh examples, including exceptions where they apply. The developer reads the complete skill, approves it, and says whether it represents their preferences and is valuable enough to use. If nothing qualifies, or they don't find it useful enough, this outcome is unmet. There's no minimum number of rules, and no claim of novelty, productivity, or a proven mental model.
  3. **Easier to maintain.** Not measured here. #1518 covers it separately, at a lower priority.
- **Evidence threshold.** A candidate needs at least three independent decisions with a real alternative each time, and the project's own rules can't already explain it. Three is provisional. It makes a pattern eligible for review and doesn't show that the preference is valid. The report says what a threshold of two would have added.
- **Effort limit.** The developer reviews at most 15 candidates, in about three hours. The limit covers their review and not the scan, which still covers the full authorized history. The rest is reported as deferred.
- **What comes first.** All three dimensions are covered, and mental models and engineering judgment come before coding style. Within them, the order is mental models and problem decomposition, naming and domain vocabulary, domain modeling, responsibilities and dependencies, abstraction, tolerance for complexity, and reasoning and trade-offs. Lasting preferences are kept apart from past practices, framework limits, and project constraints.
- **Who decides.** The agent judges the evidence, establishes who made each decision, shows counterexamples and uncertainty, and recommends. The developer decides whether a preference and its reasoning represent them, whether it still applies, what to accept, change, reject, or defer, and whether the skill is useful enough. No score, threshold, or independent review replaces that. An independent review checks only the evidence and whether the method was followed.
- **Removal test.** After the run, a new session corrects a copy of the skill and its evidence. Guidance that lost its support comes out, unrelated guidance stays, and the originals don't change.
- The run uses Opus 5.6 at medium effort.

## Acceptance criteria

- [ ] The procedure runs the analysis on the machine that holds the repository, and says what the model receives, where it's processed, how long it's kept, and which sessions send it, including the removal test. Verified by following it on a made-up repository.
- [ ] No real history is read before the maintainer authorizes the source, the use, the model, and the cost. Verified by the dated authorization.
- [ ] Record the approved scope and actual coverage, including missing history and Unknown attribution. Keep evaluation tasks out of the source evidence.
- [ ] Review each candidate with the developer. Distinguish confirmed decisions, developer explanations, and hypotheses. Include contrary examples, changed preferences, and exceptions.
- [ ] Report what was learned about naming, domain modeling, abstraction, and complexity where supported. State where evidence was insufficient. Show cosmetic conventions in their own group.
- [ ] Reconcile accepted, narrowed, rejected, deferred, and Unknown findings with the private evidence. Save only developer-approved guidance in a dated private `SKILL.md`. Demonstrate its use on a fresh example if any rule qualifies.
- [ ] The skill holds no name, email address, repository name, path, commit identifier, or source excerpt from the history. Verified by searching it for each one, and by the developer reading it.
- [ ] Nothing private from the run appears in a public place. Verified by reading what's staged, stored, or posted.
- [ ] A new session checks the evidence and whether the method was followed, and doesn't judge the preferences. Verified by its report.
- [ ] The developer reads the complete skill after trying it on fresh examples, and says whether it represents them and whether they'd use it. Verified by their two answers.
- [ ] The removal test takes out the guidance that lost its support, keeps the rest, and leaves the original skill and evidence unchanged. Verified by comparing the copies with the originals.
- [ ] Report the three outcomes separately, with effort and limitations. Leave measuring the benefit to #1518.

## References

- #1371: the rules for what counts as evidence, and [the limits it hands to this run](https://github.com/aamarin/wfctl/issues/1305#issuecomment-8189973669).
- #1438: the analysis skill. [Nobody has tried a correction in a new session on real history](https://github.com/aamarin/wfctl/issues/1305#issuecomment-8227756118), and the removal test checks that.
- #1504: puts the approved skill to use.

## Changes since filing

2026-12-31: explicitly authorized private repositories are allowed. The issue now starts with a procedure and one list of decisions, and four criteria were added about running on the developer's machine, authorization, and privacy. The earlier criteria are kept ([comment](https://github.com/aamarin/wfctl/issues/1305#issuecomment-8262873088)).

2026-12-31: the maintainer approved the limits, the success criteria, and the removal test. The proposed success criterion became three separate outcomes, the division of decisions was added, #1521 became a dependency, and three criteria were added. No criterion was dropped, and no real run is authorized ([comment](https://github.com/aamarin/wfctl/issues/1305#issuecomment-8264724653)).

2027-01-01: the maintainer narrowed the immediate delivery. #1529 is deferred and no longer blocks the run, the repository is measured first, and the goal names the three dimensions. Cosmetic conventions can now be confirmed, in their own group. No criterion was dropped, and no real run is authorized.

