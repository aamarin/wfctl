Build a skill that turns authorized development history into private coding guidance

## Goal

Under #1302, give a developer a repeatable way to discover how they name variables and classes, distinguish domain concepts, break down problems and assign responsibilities. They can inspect the evidence, correct the interpretation and use confirmed preferences in a private, editable coding skill.

## Priority and boundaries

Start alongside #1371 using synthetic examples only. Use the method in [#1304’s report](https://github.com/aamarin/wfctl/blob/main/docs/architecture/scans/1304-evaluation.md) and reconcile the skill with #1371’s independently checked, approved procedure before release. #1305 owns the first separately authorized use on real history, including any inventory. #1306, #1307 and #1308 are later evaluations.

Deliver a runnable analysis skill, a usage example and tests. Use existing read-only tools or documented exports for local Git changes, GitHub pull requests and Gerrit reviews. A new collection service, bulk ingestion, managed installation for everyone and productivity claims are outside scope. Follow normal implementation approvals. This issue grants no access to real history or paid runs.

**Research first (added by the maintainer on 2026-12-28).** Before any design, compare existing research, tools, and products for finding preferences in old changes, and choose the method for the first version. The result is `docs/architecture/scans/1438-evaluation.md`, with a demonstration on made-up histories. The maintainer's approval of the method authorizes design only. Implementation remains subject to the normal approval process.

**First version (narrowed by the maintainer on 2026-12-28).** It reads whole personal projects, in one run. The evidence is deleted when the run ends, and only the report and `SKILL.md` stay.

These capabilities are deferred, and #1302's long-term goal still includes them:

1. Professional history, from a client or an employer.
2. Sources that mix in someone else's private content, and permission for part of a project.
3. Reusing evidence or decisions across runs, including remembered rejections and updates to an existing `SKILL.md`.
4. Agent transcripts as a source.

**A new run starts from nothing, but a finished `SKILL.md` stays usable.** The developer can keep using it in later coding sessions while every permission for its run still holds. Using it with another model needs no new permission if it holds only approved guidance that's authorized for that use. That doesn't extend to the report, the evidence, or private project information.

**Real history waits for a cleanup check.** A run on made-up history first has to show that the agent's sessions stay in the run's private folder and are deleted when the run ends.

## Acceptance criteria

- [ ] A second developer can follow the instructions from a clean session with synthetic Git, GitHub and Gerrit inputs and generate a private report and a separate, editable SKILL.md. Missing sources are reported as gaps.
- [ ] Apply #1371's approved rules. Enforce separate access, model analysis, storage and publication permissions. Test denied access, unexpected private content, coauthors, missing code and withdrawn permissions. Unexpected private content or a withdrawn permission deletes the whole run, including its report and guidance. No real evidence or private output enters a repository, managed skill directory, synced folder or public report.
- [ ] Start with confirmed pre-AI work. Separate AI-assisted work and unknown periods. Distinguish who proposed, reasoned about and chose each solution. An account name or acceptance of agent output alone establishes no preference. Unresolved authorship stays Unknown.
- [ ] Reconstruct decisions from changes, tests and review explanations. Compare independent opportunities across projects, deduplicate backports and show supporting and contrary examples. Check project rules, reviewer requests and viable alternatives. Include naming, domain modeling, decomposition, responsibility, state, error handling and tests where evidence permits.
- [ ] Show the difference between an observed pattern, a hypothesis about reasoning and a confirmed preference. A synthetic rename that distinguishes two domain concepts and a mandatory formatting change yield different conclusions. Sparse evidence can produce zero rules.
- [ ] Let the developer confirm authorship and accept, narrow, reject or defer each proposed rule. Only explicitly approved choices enter guidance. Each rule includes scope, action, rationale where known, exceptions, example and private evidence reference. A rejected rule stays rejected for the rest of the run. Each run starts from nothing, and remembering rejections across runs is deferred.
- [ ] Demonstrate on an unfamiliar synthetic task that a coding agent can use the guidance, omit it outside its scope and disable it without affecting other users or overriding project checks.

## Handoff

Give #1305 the invocation, input requirements and permission checklist. Record limitations for later evaluation without requiring an interview, a waiting period or a measurement pilot.
