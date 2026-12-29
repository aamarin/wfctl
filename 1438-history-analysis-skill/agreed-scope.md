Build a skill that turns authorized development history into private coding guidance

## Goal

Under #1302, give a developer a repeatable way to discover how they name variables and classes, distinguish domain concepts, break down problems and assign responsibilities. They can inspect the evidence, correct the interpretation and use confirmed preferences in a private, editable coding skill.

## Priority and boundaries

Start alongside #1371 using synthetic examples only. Use the method in [#1304’s report](https://github.com/aamarin/wfctl/blob/main/docs/architecture/scans/1304-evaluation.md) and reconcile the skill with #1371’s independently checked, approved procedure before release. #1305 owns the first separately authorized use on real history, including any inventory. #1306, #1307 and #1308 are later evaluations.

Deliver a runnable analysis skill, a usage example and tests. Use existing read-only tools or documented exports for local Git changes, GitHub pull requests and Gerrit reviews. A new collection service, bulk ingestion, managed installation for everyone and productivity claims are outside scope. Follow normal implementation approvals. This issue grants no access to real history or paid runs.

**Research first (added by the maintainer on 2026-12-28).** Before any design, compare existing research, tools, and products for finding preferences in old changes, and choose the method for the first version. The result is `docs/architecture/scans/1438-evaluation.md`, with a demonstration on made-up histories. The maintainer's approval of the method authorizes design only. Implementation remains subject to the normal approval process.

**First evaluation under #1371.** Use complete solo personal projects in one run. Exclude projects with contributions from other people, including comments. Only work before January 1, 2023 is eligible for #1305. This boundary applies to the initial evaluation. The evidence is deleted when the run ends, and only the report and `SKILL.md` stay.

These capabilities are deferred, and #1302's long-term goal still includes them:

1. Professional history, from a client or an employer.
2. Sources that mix in someone else's private content, and permission for part of a project.
3. Reusing evidence or decisions across runs, including remembered rejections and updates to an existing `SKILL.md`.
4. Agent transcripts as a source.

**A new run starts from nothing, but a finished `SKILL.md` stays usable.** The developer can keep using it in later coding sessions while every permission for its run still holds. Using it with another model needs no new permission if it holds only approved guidance that's authorized for that use. That doesn't extend to the report, the evidence, or private project information.

**Four privacy gaps are closed here (added by the maintainer on 2026-12-29).** #1371's security review found four things its approved steps don't prevent. The steps stay as approved, so this tool has to prevent them. The last four acceptance criteria cover them, and they work with #1371's step 8 and step 1 like this:

1. Step 8 keeps one line about a discarded run: the date, the kind of reason, and whether anything was sent. The list of what was sent is shown to the developer, and none of it is kept after the run is discarded. Until then, the private report can hold the names and IDs.
2. Step 8 deletes a run by itself, as soon as something goes wrong. Showing that list never delays the deletion or waits for an answer.
3. Step 1 discards the run if a secret is, or may be, someone else's. Removing the developer's own secrets doesn't change that.
4. Step 8 keeps the report and the skill in the run's folder, and an agent uses the skill by its path. Two separate folders inside the run's folder still meet that.

Meeting these criteria doesn't accept the privacy risk that's left, and doesn't allow real history. The maintainer decides both separately.

**Real history waits for a cleanup check.** A run on made-up history first has to show that the agent's sessions stay in the run's private folder and are deleted when the run ends.

## Acceptance criteria

- [ ] A second developer can follow the instructions from a clean session with synthetic Git, GitHub and Gerrit inputs and generate a private report and a separate, editable SKILL.md. Missing sources are reported as gaps.
- [ ] Apply #1371's approved rules. Enforce separate access, model analysis, storage and publication permissions. Test denied access, unexpected private content, coauthors, missing code and withdrawn permissions. Uncertainty about private content during a run, unexpected private content or a withdrawn permission deletes the whole run, including its report and guidance. If authorship of a counted decision is disproved later, invalidate the run and delete the report and skill. No real evidence or private output enters a repository, managed skill directory, synced folder or public report.
- [ ] Test the #1371 cutoff on both sides of January 1, 2023 and exclude projects with another person's review or comment even when the developer wrote all the code. Confirm authorship separately. Exclude agent involvement and unresolved or conflicting authorship. A date or an account name alone establishes no preference.
- [ ] Reconstruct decisions from changes, tests and review explanations. Compare independent opportunities across projects, deduplicate backports and show supporting and contrary examples. Check project rules, reviewer requests and viable alternatives. Include naming (of ordinary variables and functions as well as domain concepts), domain modeling, decomposition, responsibility, how much complexity the developer accepts, state, error handling and tests where evidence permits. Where the evidence permits, explain what distinction a name conveys, how the developer divides responsibilities and when they choose a new abstraction over a simpler implementation. Record missing reasons as Unknown.
- [ ] Show the difference between an observed pattern, a hypothesis about reasoning and a confirmed preference. A synthetic rename that distinguishes two domain concepts and a mandatory formatting change yield different conclusions. Sparse evidence can produce zero rules. Include a synthetic example where an older framework dictated the implementation. Show how a confirmed preference transfers to a modern solution without carrying over the obsolete constraint.
- [ ] Let the developer confirm authorship and accept, narrow, reject or defer each proposed rule. Before accepting a rule, the developer says whether it still holds, and whether it came from the language, framework, or tools of the time. One that no longer holds, or that they aren't sure about, stays in the report and out of the guidance. Only explicitly approved preferences and descriptions of how the developer thinks enter guidance. A description names the confirmed preferences it explains, and it's marked as the developer's own statement. Each rule includes scope, action, rationale where known, exceptions, example and private evidence reference. A rejected rule stays rejected for the rest of the run. Each run starts from nothing, and remembering rejections across runs is deferred.
- [ ] Demonstrate on an unfamiliar synthetic task that a coding agent can use the guidance, omit it outside its scope and disable it without affecting other users or overriding project checks.
- [ ] While an agent runs, it can open only the approved material and its own working files in the run's folder. The project copies, and anything else in that folder that the developer didn't approve, are out of its reach. Telling the agent to stay away from them isn't enough. Verified by a test that puts a made-up marker in a copied project's environment file and in a copied change the cutoff leaves out, then tries to open both from the agent's process.
- [ ] Every string the check flags as a likely password or key is removed before the developer approves the material, whoever it belongs to, and the list shows where each one was. If it is, or may be, someone else's, the run is still discarded. Verified by a test with made-up keys in code, a commit message, and a pull request comment, and a control where an ordinary commit ID stays. The usage guide says that a secret the check doesn't recognize can still be sent.
- [ ] If a run is discarded after anything was sent, the developer sees which projects and changes the model may have received, by name and ID, with none of their content. After a crash, the next start shows this before it deletes the run. Once the run is discarded, nothing from the list is kept. Verified by a test for each way a run can be discarded. If the terminal is already closed, nobody can see the list, and the usage guide says so.
- [ ] The report and `SKILL.md` are in separate folders inside the run's folder. The skill's folder holds nothing else, and `SKILL.md` doesn't say where the report is. The instructions for using the skill give an agent only the skill's path. Verified by a test that lists the skill's folder and searches the file for the report's location. The usage guide says that an agent that searches the disk could still find the report.

## Handoff

Give #1305 the invocation, input requirements and permission checklist. Record limitations for later evaluation without requiring an interview, a waiting period or a measurement pilot.
