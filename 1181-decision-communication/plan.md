# Implementation Plan: Decision communication

**Branch**: `1181-decision-communication` | **Date**: 2026-12-20 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `spec.md` in this spec folder

## Summary

Agents explain every decision the same way because one guide holds the standard and every skill that asks links to it. This delivery does four things:

1. It rewrites `start-session/references/asking-the-user.md` so the five required items from `shared-communication-standard.md` come first, followed by the shipped defaults.
2. It adds `tests/asking_inventory.toml`, listing every shipped skill and command and whether it asks.
3. It extends `tests/test_asking_rules.py` with the five inventory rules and the backstop.
4. It adds the README paragraph.

Links go into every asking skill that no other open branch owns. Skills owned elsewhere get an exception naming their issue. Free transcript grading records the evidence for the six replies.

## Technical Context

**Language/Version**: Python 3.11+, the repository's floor.
**Primary Dependencies**: `tomllib` from the standard library to read the inventory. The change adds no runtime dependency.
**Storage**: one TOML file under `tests/`, read by the test and by `.github/scripts/asking_exceptions.py`. It adds nothing under `wfctl/` and no state.
**Testing**: `uv run pytest -q`, `uv run ruff check wfctl/ tests/`, `uv run mypy`, and `uv run wfctl install-skills --agent claude` followed by the existing install test.
**Target Platform**: wherever the test suite runs, including CI on 3.11 and 3.13.
**Project Type**: CLI with shipped agent skills.
**Performance Goals**: the new tests add under 2 seconds to the suite. They read about 92 files and run one `git show`.
**Constraints**: no edit to Spec Kit-derived or other upstream files (`vendor-upstream-skills`). No edit to `start-session` steps 7 - 8 (#434), `wfctl ask` or the auto-continue hook (#1239, #1310), or any personal skill or hook. Minimal-complexity bias.
**Scale/Scope**: 52 skill folders, including `_lib`, and 41 command files. About 33 skills ask.

## Design records read

`design.md` lists no level-3 record. Level 3 was answered by `wfctl step none brainstorm.software-design` for both contexts, which the maintainer approved.

The accepted records in force that bind this plan:

1. `shared-communication-standard.md` sets the required information, the shipped defaults, and the personal skill's role. The guide follows its order.
2. `a-rule-is-expressed-as-a-check.md` says a rule whose violation shows up in an artifact ships as a check. A missing link shows up in the skill's text, so the inventory check is the rule.
3. `vendor-upstream-skills.md` says upstream-derived skills get a layer, not an edit. Their wrappers or layering skills carry the link.
4. `agent-facts-stay-per-context.md` uses the same pattern this plan uses: a table every member must appear in, with a test that fails when one is missing.

## Constitution Check

The repository has no `.specify/memory/constitution.md`. The gates below come from `AGENTS.md` and `docs/architecture/testing-policy.md`, as recorded under Complexity Tracking.

- [x] Validation plan exists: the five `wfctl verify` commands, the new inventory tests committed failing first, `install-skills` plus the install test, and the transcript grading.
- [x] Complexity is justified: one TOML file, one test module's growth, and one script that prints the outstanding-integrations table FR-019 asks for. Research R2 records why the simpler options fall short.
- [x] Ownership is stated: the inventory file holds the classification, which only a person or agent reading each skill can make. The test computes the verdict from the inventory, the skill files, and `origin/main`'s inventory. No skill computes or stores either.
- [x] Tests fail first, per `testing-policy.md`.
- [x] Changes under `wfctl/agents/` get `uv run wfctl install-skills` and an exercise of the changed guide.
- [x] A release note under `changes/` for #1181.

Rechecked after Phase 1: still passing.

## Project Structure

### Documentation (this feature)

```text
1181-decision-communication/
├── design.md
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── asking-inventory.md
│   ├── information-prioritization.md   # approved guide text
│   └── narrative-coherence.md   # approved guide text
├── test-plan.md
├── evaluation/
│   └── grading.md        # written during implement
└── tasks.md              # written by /speckit.tasks
```

### Source Code (repository root)

```text
wfctl/agents/skills/start-session/references/asking-the-user.md   # rewritten guide
wfctl/agents/skills/<asking skill>/SKILL.md                        # one link line, for each unowned asking skill
wfctl/agents/commands/<wrapper>.md                                 # one link line, for upstream-derived skills
tests/asking_inventory.toml                                        # new
tests/test_asking_rules.py                                         # extended
.github/scripts/asking_exceptions.py                               # prints the outstanding-integrations table
README.md                                                          # one paragraph under "What it adds"
changes/1181.change.md                                             # release note
```

**Structure Decision**: the inventory and its tests live in `tests/` beside the existing link tests, the table script lives in `.github/scripts/` beside the other CI scripts, and the guide stays where PR #1257 put it. That way no installed path changes.

## Implementation order

1. Write the failing tests for C1 - C9, C21, C22, and C25 against a fake bundle and a fake `main` inventory, then commit them (PR-028).
2. Write `tests/asking_inventory.toml` from the state folder's inventory. Mark exceptions for the skills research R4 lists, which no longer include `start-session`, since it already links in step 8 (PR-011).
3. Add the link line to each asking skill or wrapper that no other branch owns, so C11 passes. Write C30 failing, then add `.github/scripts/asking_exceptions.py`.
4. Write the guide tests C13, C14, C26, and C32 failing, then rewrite `asking-the-user.md`. Copy `contracts/information-prioritization.md` in word for word as the first shipped-default section and `contracts/narrative-coherence.md` as the second, and build the other three from § Guide source text.
5. Write C17 failing, then add the README paragraph.
6. Run `install-skills`, exercise the guide, and run C12.
7. Grade the transcripts into `evaluation/grading.md`, with C5 and C8 graded in the state folder. The grading includes narrative coherence (C27, C28), information prioritization (C33, C34), and the reuse check on #1267 evidence (C29) (PR-028).
8. Add the release note and run the full verify.
9. Before the PR opens, run the walkthroughs C23, C31, C35, and C36, and record their results in the PR body's validation section (PR-028).

## Changes after the first plan review

These override `data-model.md` and `research.md` where they differ.

1. **The `asks` value is ratcheted against `main` (PR-005).** If an entry's `asks` is `true` on `main` and `false` on the branch, the test fails unless the file contains no backstop phrase and no link. Putting the phrase in `why` doesn't help a flip. That means a skill can only drop to `false` by no longer asking. An entry that isn't on `main`, or that was already `false` there, follows FR-011 unchanged: if it says `asks = false` and its file contains a backstop phrase, it fails unless its `why` contains the matched phrase and says why the file mentions asking without asking, such as a skill that only says another skill asks. A new asking entry can't carry an exception, since rule 4 rejects any exception `main` doesn't have.

   When `origin/main` is readable and holds no inventory, as on this branch, the ratchet has nothing to compare, the same as rule 4. Every entry is then checked by FR-011 alone, and the whole first inventory, with each `asks = false` reason, is the baseline the maintainer reviews in this PR. When `origin/main` can't be read at all, the check fails and names the fetch command, as FR-009 requires. C9's passing case uses a fake bundle with no `main` inventory and an entry whose `why` names the phrase, and C21 uses a fake `main` inventory for the flip.
2. **The inventory records the question type and any conflicting instruction (PR-010).** An entry with `asks = true` carries `types`, a list drawn from `decision`, `recommendation`, `comprehension`, and `approval`, which matches the distinctions in AC3 and the state folder's inventory. It may carry `conflict`, quoting an instruction in the skill that contradicts the standard, such as a fixed question string. The test fails when an asking entry has no `types` or names a type outside that list. The `conflict` field is what the AC13 review reads.

## Changes after the maintainer's narrative coherence decision (2026-12-21)

The maintainer added narrative coherence as a shipped default and approved its text, now in `contracts/narrative-coherence.md`. At that point the guide's defaults became four sections, with coherence first. The prioritization decision below makes them five, with coherence second. The coherence section takes over the organization instruction's overview and objective check and the business-objective rule, so the organization section drops them. The accepted record names organization as a shipped default, and coherence sets how a reply is organized as a whole, so the record stays as it is (PR-027). FR-017 and FR-018, O29 - O31, and C26 - C28 cover it.

## Changes after the maintainer's information prioritization decision (2026-12-21)

The maintainer added information prioritization as a shipped default, and its approved text is in `contracts/information-prioritization.md`. The guide's defaults become five sections, with prioritization first and coherence second. Prioritization takes over coherence step 5, which becomes its item 4 joined with the maintainer's "separate unrelated maintenance" sentence, and the presentation clarification's item 6, so the organization section drops the rule against narration. The accepted record already names organization and progressive disclosure as defaults, so it stays as it is. FR-021, FR-022, SC-007, O35 - O37, and C32 - C34 cover it.

## Guide source text (PR-026)

The guide's five shipped-default sections are built from the maintainer's own texts, given in chat on 2026-12-20 and 2026-12-21. They're copied below so the guide can be written and checked from this folder alone. The examples tied to other projects' issues are left out, and so is the closing line about an "engineering advisor", which is voice and tone.

1. **Decide what deserves the user's attention.** `contracts/information-prioritization.md`, copied word for word. It replaces the presentation clarification's item 6 below, so the organization section doesn't repeat it.
2. **Make the explanation hold together.** `contracts/narrative-coherence.md`, copied word for word. It replaces the organization instruction's §1 and §8 and the presentation clarification's item 2 below, so the organization section doesn't repeat them.
3. **Organize it so it's easy to navigate.** Condensed from the organization instruction §2 - §7 and §9, and the presentation clarification's items 1, 3, and 8. Every rule below keeps its meaning, and the guide may shorten the wording.
4. **Give the detail the user asks for.** Condensed from the organization instruction §3 and §4 and the presentation clarification's items 4, 5, 7, and 10. The always-visible list in item 5 is copied word for word, since it protects required information.
5. **Write so it's understood the first time.** The clarity rule below, copied word for word.

### Organization instruction (maintainer, 2026-12-20)

> **Core principle.** Optimize for the effort required to understand the situation and make an informed decision. Response length is only one factor. A well-organized explanation may be longer and considerably easier to understand than a compressed summary. Do not equate brevity with clarity.
>
> **1. Provide an immediate orientation.** When explaining a substantial situation, begin with a brief overview that establishes what we are trying to accomplish, where things currently stand, what remains unresolved, and whether anything requires my attention. Give me enough information to understand the overall situation before introducing individual topics. Do not mechanically enumerate these elements.
>
> **2. Organize around meaningful topics.** Break substantial responses into independently understandable sections when doing so improves comprehension. Use natural, descriptive headings that communicate the subject or significance of the discussion, such as "What's been fixed", "Why the historical measurements are still unreliable", "How we could handle uncertain reviews", "What I'd recommend", "What changes before we proceed", "What I need from you". These are illustrative headings, not a mandatory template. Headings should help the reader navigate the subject, rather than expose the reasoning checklist.
>
> **3. Support both forms of progressive disclosure.** Vertical progressive disclosure determines the depth of information provided: Level 1, behavior, implications, choices and decisions; Level 2, architecture, mechanisms and design; Level 3, implementation evidence and verification. Horizontal progressive disclosure determines how information within a level is organized. Separate meaningful topics so that I can understand them individually, selectively read them, interrupt the discussion, or explore one area in greater depth. A Level 1 response may contain several sections without becoming a Level 2 response. Do not compress unrelated subjects into continuous prose simply to keep the response short.
>
> **4. Preserve examples that establish understanding.** Concrete scenarios, numerical comparisons, and real examples belong at Level 1 whenever they materially improve understanding of a behavior, consequence, trade-off, or recommendation. Do not defer an example simply because it contains technical terminology, issue numbers, or quantitative information. Ask yourself: does this information help the user understand the decision, or primarily help the user verify the implementation? Preserve the former at Level 1. Progressively disclose the latter when appropriate.
>
> **5. Use visual structure intentionally.** Use conversational prose to develop understanding, short paragraphs to separate meaningful thoughts, descriptive headings to separate substantial topics, bullets for distinct facts or related considerations, tables for comparisons, alternatives, and before-and-after results when they improve comprehension, diagrams when relationships, sequences, or interactions are easier to understand visually, and numbered lists for independently actionable decisions. Use emphasis selectively to draw attention to important conclusions, material risks, and decisions. Do not eliminate useful formatting in pursuit of conversational delivery. Do not rely exclusively on formatting to convey meaning. The explanation should work both when read visually and when heard through text-to-speech.
>
> **6. Separate resolved work from outstanding decisions.** Make it easy to distinguish what has already been resolved, what remains uncertain, what you recommend, what requires my decision, and what requires explicit authorization. When multiple independent decisions or permissions are required, present them together at the end with enough context to answer each independently. Do not manufacture decisions or request unnecessary approvals.
>
> **7. Preserve decision-relevant information.** Do not remove material information merely to shorten a response. Preserve meaningful quantitative consequences, material alternatives and trade-offs, important limitations, uncertainty and confidence, additional cost or effort, privacy and security implications, and external actions and authorization requirements. Avoid minimizing a problem simply because it is smaller than another problem discussed in the same response.
>
> **8. Evaluate recommendations against the original objective.** Before recommending a solution, determine whether it actually resolves the underlying problem or merely improves how the problem is presented. Identify that distinction when it matters.
>
> **9. Adapt the amount of structure to the situation.** A simple question may require only a sentence. A focused decision may require a few conversational paragraphs. A substantial engineering discussion involving multiple related topics may benefit from an overview, descriptive sections, comparisons, and a consolidated set of decisions. Do not impose the same response structure on every interaction.

### Presentation clarification (maintainer, 2026-12-20)

> 1. The default Level 1 presentation is a concise, visually organized explanation with a descriptive title and inline bold labels. Problem and Recommendation always appear. Business objective, Impact, Decision needed, and material risks, costs, or uncertainty appear when relevant.
> 2. State the business objective when the maintainer may need context: starting a new feature, returning to unfamiliar work, introducing a new problem or capability, changing scope or direction, challenging an established assumption, or switching between unrelated efforts. When continuing an established discussion, start with the problem and the recommendation. A focused follow-up may need only a direct answer.
> 3. Use inline labels for concise explanations of a single subject or closely related decisions, and descriptive subject headings when several distinct subjects need independent attention or the user asks for a deeper explanation. Choose by the information and the reader's ability to navigate it, not by length or number of decisions. Don't repeat the whole framework under every heading.
> 4. Disclosure happens within Level 1 as well as between levels. The first reply holds the minimum needed to understand the situation and evaluate the recommendation responsibly. More comes through natural follow-up questions or a short list of relevant topics, "Available to explore further". Don't expand them automatically, since the user picks the direction. Offer topics when they help navigate a complex situation, not as a generic menu on every reply.
> 5. Always visible, whatever is deferred: material risks; financial or token costs; external processing or transmission of information; changes to approved scope; exceptions to established requirements; significant uncertainty; consequences of approval; independent authorization requirements. Implementation detail may be deferred when it doesn't change the decision.
> 6. Don't narrate routine activity, such as refreshing skills, a successful environment repair, reading planning documents, drafting a question, preparing to summarize, or announcing a question. Surface it only for a material delay, risk, blocker, unexpected change, or decision. On long work, update when something consequential changes.
> 7. Investigate, assess, and recommend, rather than only summarizing another agent, reviewer, or worktree. Distinguish verified facts, reported information, proposed changes, maintainer-approved decisions, and remaining uncertainty. Verify a decision another session reports through the decision records where possible, and never treat an unverified cross-session report as the maintainer's authorization.
> 8. No arbitrary length limits. Judge a reply by comprehension, completeness, decision quality, and cognitive effort: as concise as the situation allows while keeping everything needed for informed judgment.
> 10. Maximize decision-relevant understanding from the minimum necessary first reply. The user controls the depth and direction afterward, and never has to read a whole investigation because the agent finished one.

### Clarity rule (maintainer-approved, revision 2)

> ## Write so it's understood the first time
>
> Write each reply so the user understands it on the first reading, or when it's read aloud once.
>
> 1. Use complete sentences that name who acts and what they do. A fragment written to sound brief leaves the user to fill in what's missing.
> 2. Use one meaningful idea per sentence where practical. Preserve natural sentence flow and logical relationships between ideas. Start a new paragraph when the topic changes, so a text-to-speech reader pauses there.
> 3. Prefer familiar, precise language. Use consistent terminology throughout the explanation without sacrificing technical accuracy.
> 4. Say how the ideas connect, with words such as "because", "so", and "as a result", instead of leaving the user to infer it.
> 5. Name the thing again rather than writing "it" or "that" when two things could match. Don't pack a phrase with stacked modifiers or a buried clause. For example, write "the 12 earlier runs used the older review-limit message", not "the older review-limit message the 12 earlier runs saw".
> 6. Short isn't the goal. Cut words that add nothing, but never a step the user needs to follow the reasoning.
>
> Before sending, read the reply as if you're hearing it once. If you'd have to reread a sentence, rewrite it.
>
> This section is one of wfctl's shipped defaults. It sets how a reply reads, never what it must disclose. Voice and tone come from the user's personal skill.

## Open for the maintainer

The maintainer answered all three in a chat with the agent on 2026-12-21. The test plan's `Open clarifications` quotes each answer.

1. E1 (AC3). The maintainer approves the consolidated method once, during PR review. That answer settles the review approach, not the method, so AC3 stays open until the PR review.
2. E2 (AC6, AC12). Both criteria stay explicitly unverified, and no paid run is approved. Grading reuses #1267 evidence only where the tested behavior, the revision, and the evaluation conditions match, and lists every remaining gap separately. Deferred verification never counts as passed. #1181 stays open while any of its acceptance criteria is unresolved, so the PR body names #1181 without a closing keyword.
3. E3 (AC8). The temporary exceptions for skills owned by other active branches are approved, and the safeguards against new exceptions, regressions, and unclassified skills stay. The maintainer updates the #1155 roadmap. The delivery adds `.github/scripts/asking_exceptions.py`, which prints one table of each outstanding skill, its owning issue, and its adoption status from `tests/asking_inventory.toml`. The PR body carries its output, and the table shrinks as each owner adopts the link, so the remaining integrations stay visible until adoption is complete.

4. PR-036 (plan review round 3). The maintainer decides whether the final wording in `contracts/information-prioritization.md` stands as written. It merges their 2026-12-21 text with the agent's earlier draft, which added the two examples, "Put what matters most first", item 6, the clause joining coherence step 5 to their "separate unrelated maintenance" sentence in item 4, and the evaluation paragraph. PR-037 and PR-038 change the same grading text, so they wait on this answer too.

   Answered by the maintainer in chat on 2026-12-21: they approve the final information prioritization and narrative coherence sections as written, with no further wording. The test plan's `Open clarifications` quotes the answer. PR-036 is applied, and both contracts are the text implementation copies. The history below records how the answer was reached.

   Earlier the same day the maintainer partly answered. They support the additions in principle and asked to see the consolidated wording before approving it, so the wording stays open. They set two conditions: ranking keeps the business objective and needed context ahead of workflow constraints and approval requests, and only material, decision-relevant risks, costs, and uncertainty stay in the first reply, with minor concerns left to progressive disclosure unless a mandatory disclosure applies. Items 1 and 6 were revised for both. They approved both grading corrections for PR-037 and PR-038, which are applied. This answer isn't approval of the final wording, a fourth review round, or a plan sign-off.

   On 2026-12-21 the maintainer approved the direction of both sections and authorized fixing the round 3 MINOR findings in one pass, within the agreed scope and with no new policy or architectural decision. Before recording final approval of the wording, they asked to see the complete current text of both sections, with confirmation that prioritization stays a separate responsibility from coherence. The wording stays open, and so do a fourth round and a plan sign-off.

5. PR-012 (plan review round 3). Answered by the maintainer in chat on 2026-12-21. A branch can hand an exception to a new owner by editing the issue it names, as `data-model.md` rule 4 allows, provided the change stays visible, traceable, and tied to a valid owning issue, and the safeguards against silently adding exceptions stay intact. Rule 4 still rejects any exception `main` doesn't have, and the edit shows in the inventory diff and in the FR-019 table. The automated check confirms only the `#<n>` form, so the human reviewer verifies each owning issue during PR review, as O26 and C23 in the test plan require. That covers every exception, and for a handover it covers the new issue.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
| --- | --- | --- |
| Gates come from `AGENTS.md` and `testing-policy.md` | The repository has no Spec Kit constitution | A borrowed constitution would gate on another project's rules |
| The test reads `origin/main` through git | The maintainer asked that no exception be added silently | Comparing against a list on the branch lets the branch edit both sides |
