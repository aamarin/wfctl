# Baseline data for #1057

These are the per-item tables behind `1057-evaluation.md`, one section per source of evidence. Each section keeps the classifier's own notes, so a reader can check any count in the evaluation against the rows that produced it. Read the evaluation first: its finding 1 defines the categories and states the limits that apply to every table here.

Sources were frozen on 2026-12-08: `specs-trunk` at `7b5bcc06`, `main` at `d4fa45ae`, and GitHub issues and PRs as of that day.


## A. Clarify questions

Counts are a/b/c/d/e/u. Question counts come from each scan header (`Asked: N`); features whose scan asked 0 had no questions. Default class is (e) unless a specific piece of evidence was found; see the Note column. Every issue head (first 1800 chars) was read; full-body searches and closer reads were done for the rows with notes plus about a dozen others.

| Feature | Issue | Asked | a/b/c/d/e/u | Example Q | Note |
|---|---|---|---|---|---|
| 40-save-uncommitted-on-remove | #40 | 3 | 0/0/0/0/3/0 | "What should removal do with it? → A: Copy it whole, history included, to   `unsaved/` like any other untracked folder (FR-019a).   Basis: An" | Issue edited 2026-10-14, one day before the scan session. |
| 109-record-leads-with-drawing | #109 | 4 | 0/1/0/0/3/0 | "What is the drawing's section called? → A: `## Boundary`, unchanged.   Basis: `pipeline-state-is-one-payload` and `session-state-is-re-deriv" | Issue title says "drawing", body says "diagram slot"; spec asked what the section is called (clarify: three words in circulation). Low confidence; "what counts as a drawing" counted (e). |
| 121-level3-records-in-pr | #121 | 1 | 0/0/0/0/1/0 | "(no Q line; findings only)" | Epic issue; scan is for its child #326 spec. Header says 1 asked, 2 deferred. |
| 188-recycle-context-between-tasks | #188 | 3 | 0/0/0/0/3/0 | "Does the cycle run `/end-session` before the reset, or only reset and   resume? → A: It runs `/end-session` first. `session-state-is-re-deri" | Q1 (does the cycle run /end-session first) is spelled out in the issue table; design.md re-opened it. Not the issue. |
| 200-is-a-session-open-now | #200 | 4 | 0/0/0/0/3/1 | "Does this feature include the caller-side wiring that presents the identity,   or only wfctl's own surface? → A: Both — the surface and the" | Whether the caller-side wiring is in scope: issue discusses surface and says skills must not reach around wfctl, but never says the wiring is included. Judged unclear. |
| 255-records-amended-vs-skill | #255 | 2 | 0/0/0/0/2/0 | "Does a branch that touches one of those records, such as by appending an   `implemented` line, get listed as waiting for an accept? → A: No." |  |
| 264-sentinel-goes-stale | #264 | 2 | 0/0/0/0/2/0 | "Do the `[P]` and `[USn]` tags count as part of a task's description? →   A: No. The checkbox, the ID, and both tags are removed, and whitesp" |  |
| 293-mirror-below-recorded-dir | #293 | 0 | 0/0/0/0/0/0 | "(no Q line; findings only)" |  |
| 299-four-facts-in-the-payload | #299 | 3 | 0/0/0/0/3/0 | "What three values does a fact carry, in the payload a consumer reads? →   A: `met`, `unmet`, `n/a`.   Decided against **`yes` / `no` / `n/a`" |  |
| 307-clarify-findings-in-repo | #307 | 4 | 0/0/0/0/4/0 | "does a scan step verify reachability, or only write?   → A: it commits the file and runs `wfctl arch check` on it. Decided against   *write" |  |
| 321-promote-a-decision | #321 | 4 | 0/0/0/0/4/0 | "local date or UTC? → A: UTC. Decided against the local date, which is what   the person running the command believes the date to be and is f" |  |
| 325-flip-clarify-and-analyze | #325 | 3 | 0/0/0/0/3/0 | "Should anything bound the re-entry? →   A: Free-form, and it stood on its own rather than taking an offered option: the   behaviour had neve" |  |
| 332-orchestrate-loop-bound | #332 | 1 | 0/0/0/0/1/0 | "When the record of past passes holds a line that cannot be read, does the   bound treat the run as still progressing or as stalled? → A: Sti" |  |
| 352-session-stopped-not-finished | #352 | 4 | 0/0/0/0/3/1 | "What is the canonical name for a stop that did not finish — *continued*,   *unfinished*, or *interrupted*? →   A: **continued**. It names wh" | Clarify quotes the issue as "should be able to say a run has been interrupted N times"; that sentence is not in the issue body as it reads today and no edits are recorded, so unverifiable. |
| 359-push-specs-to-trunk | #359 | 2 | 0/0/0/0/2/0 | "How does `check specs` treat a spec dir whose branch still has a   worktree? → A: It lists those dirs under a separate "In progress" heading" |  |
| 364-two-permission-systems | #364 | 4 | 0/0/0/0/4/0 | "Which step does a standing block hold? → A: The step that was current when   the report was made; the report names no step of its own.   Bas" |  |
| 371-write-state-before-clear | #371 | 3 | 0/0/0/0/3/0 | "Which recorded stop counts as the handoff having landed? → A: Any stop, continued or not.   Basis: brainstorm ledger entry 18 states the fix" |  |
| 384-strip-allow-notify | #384 | 3 | 0/0/0/0/3/0 | "How does a skill know it is running unattended? → A: It doesn't detect anything. It asks as written, and a run where nobody answers tries th" |  |
| 407-auto-approve-mid-session | #407 | 1 | 0/0/0/0/1/0 | "Who sees the reminder that `.workmux.yaml` has no grant line? → A: Only   someone who runs `wfctl auto-approve` with no argument, as an `ℹ`" | Issue edited 2026-09-23; scan dated 2026-11-19, so edit likely preceded clarify. |
| 412-clean-code-skill | #412 | 2 | 0/0/0/0/2/0 | "What bounds the cost of the always-loaded router? → A: A stated discipline   in the router itself — the routing table is the only thing an a" | Spec inherited "method" from the issue title; the issue uses it for architecture-design deliberately, so spec-level. |
| 416-level4-mechanism-catalog | #416 | 2 | 0/0/0/0/2/0 | "When does a reference's unvalidated note come off? → A: When a consuming   repository uses the reference on a real level-4 decision, a later" |  |
| 423-status-contract-version | #423 | 5 | 0/0/0/0/5/0 | "Where does the emitted version come from — the shipped file, or code?   → A: Code. The file records it too and a check proves they agree; a" |  |
| 432-start-session-loads-issue-context | #432 | 4 | 0/0/0/0/3/1 | "Does #432 keep the size-limit test? → A: No. It moves to #693, which asks for a person's approval when any skill grows more than 30% past it" | Issue done-when listed a size-limit test; design.md dropped it after a user remark. Issue was edited 2026-11-02/03 around the clarify session and now says "tracked in #693", so the original wording is not recoverable. |
| 445-issue-edit-verb | #445 | 2 | 0/0/0/0/2/0 | "How many notices print in that case? → A: One. wfctl checks once before   any write, prints the notice once, sends nothing, and exits 0.   B" |  |
| 497-start-refuses-untracked-branch | #497 | 4 | 0/0/0/0/4/0 | "In a worktree with no wfctl install, which check comes first? → A: The   install. The tracker question is asked only after it, from this wor" |  |
| 498-check-drawing-at-design-gate | #498 | 2 | 0/0/0/0/2/0 | "Beside the blockers, which of `doctor`'s findings does the check print, and do any of them fail it? → A: none of them; the check is a rehear" |  |
| 500-plan-defense | #500 | 2 | 0/0/0/0/2/0 | "What should `/plan-defense` do when a person types it while auto-approve is   on?   → A: Always refuse. The skill asks nothing, writes nothi" |  |
| 501-plan-review | #501 | 4 | 0/0/0/0/4/0 | "Once the pipeline is past `tasks`, should a stale review route back to `/plan-review`? → A: Always route back, and let a harmless edit be si" |  |
| 532-rework-loop | #532 | 3 | 0/0/0/0/3/0 | "Is the step's own warning listed while a pass holds the step? → A: No; it   reappears once the pass clears.   Basis: FR-003 already excludes" |  |
| 544-package-per-context | #544 | 4 | 0/0/0/0/4/0 | "How does the check know which modules are the shared core and the tracker   package? → A: Both become subpackages, `wfctl/core/` and `wfctl/" |  |
| 571-release-automation | #571 | 6 | 0/0/0/0/5/1 | "Should the check read a note's content, or only its file name? → A: It   fails a note that is empty, whitespace only, or still holds the pla" | Q about requiring checks on main answered No, then Yes in a second session (#599 folded in). Decision changed inside the feature; the issue does not mention #599. |
| 598-scans-in-spec-folder | #598 | 2 | 0/0/0/0/2/0 | "Whole file or last section? → A: The whole file.   Basis: a plan review scan ends with a `## Sign-off` section, which has no   `Verdict` lin" | Issue edited 2026-11-11, the scan date. |
| 622-security-review-panel | #622 | 2 | 0/0/0/0/2/0 | "Does the security group have to review the code group's fix commits   before the PR opens? → A: Yes. Every group, including custom groups, m" |  |
| 626-review-round-cap | #626 | 3 | 0/0/0/0/3/0 | "Should `review start` refuse on an invalid branch value? → A: Yes, like   any other invalid `review` setting, and `check config` reports it" | Issue lists "whether the cap is configurable" as a brainstorm question, so those Qs are deferred by the issue by design. |
| 627-ci-review-check | #627 | 2 | 1/0/0/0/1/0 | "How does a release PR get past the review check? → A: The maintainer   signs off on the release commit by hand. `release.py` prints the comm" | Release PR (opened by release.py, shipped in #571 days earlier) would be blocked by a required review check; issue does not mention it. Moderate: knowable from #571, not proven the author knew. |
| 628-design-passes-every-change | #628 | 2 | 0/1/0/0/1/0 | "Which changes run `design-passes`? → A: Only changes a handoff doesn't   send to Spec Kit. A branch routed to Spec Kit skips the skill, carr" | Issue goal says "every change"; accepted design-passes record says only the route that bypasses Spec Kit points to the skill. Moderate. |
| 635-arch-folder-per-branch-notes | #635 | 1 | 0/0/0/0/1/0 | "Should the summary count the spec folder's boundary exception too?   → A: Yes. The summary uses the same rule as the brainstorm gate (FR-014" |  |
| 648-design-gate | #648 | 1 | 0/0/0/0/1/0 | "May the agent run `wfctl step none brainstorm.software-design` itself? →   A: Yes, and the PR review is the human sign-off, since the claim" |  |
| 649-design-checks-by-context | #649 | 3 | 0/0/0/0/3/0 | "In a repo with a name list, does a branch still have to pass the general check as well as the per-context one? → A: No, the per-context chec" |  |
| 679-review-step-after-implement | #679 | 2 | 0/0/0/0/2/0 | "Should `check-body` require the recorded reason in the PR body? → A: Yes,   it fails a body whose "Needs a spec?" section doesn't carry the" |  |
| 698-drop-unloaded-skills | #698 | 3 | 0/0/0/0/2/1 | "Should a bare `install-skills` remove a dropped skill without `--prune`? → A: No, the existing orphan rule stands.   Basis: the manifest rec" | SC-001 baseline: issue quotes 38.8k from #432, a clone of main later measured 39.8k. Stale number, not proven the author could know. |
| 699-session-report-issue-body | #699 | 1 | 0/1/0/0/0/0 | "Does the body hide whenever the report prints a handoff, or only after the branch's first session? → A: Whenever the report prints a handoff" | Issue title says body prints "only on a branch's first session"; its Scope says hide it "when the branch has a handoff". Two scopes in one issue. |
| 700-session-start-relevant-records | #700 | 3 | 0/0/0/0/3/0 | "Should the narrowed output list the slugs it left out, or only count   them? → A: Only count them, beside `wfctl arch context --all`.   Basi" |  |
| 711-review-commands-from-trunk | #711 | 2 | 0/0/0/0/2/0 | "Every model either side's `review.commands` sets, or only the models in   the group being started? → A: Every model either side sets.   Basi" |  |
| 724-cross-layer-review | #724 | 2 | 0/0/0/0/2/0 | "What counts as an input for the trace pass? → A: Any value from outside the program: form fields, request bodies, CLI flags, config and data" |  |
| 725-sign-off-round-window | #725 | 1 | 0/0/0/0/1/0 | "After a sign-off, how do `review start`'s header and refusal describe the count? → A: They say the count is since the sign-off and name its" |  |
| 739-architecture-views | #739 | 3 | 0/0/0/0/3/0 | "When a repository has no architecture folder at all, does session start still name its two required views as missing? → A: Yes. Every reposi" |  |
| 740-svg-drawings | #740 | 4 | 0/0/0/0/4/0 | "When one heading carries both, which one is the drawing? → A: Neither. A heading's drawing is an SVG or a mermaid block, never both. Accepta" |  |
| 759-move-old-scans | #759 | 2 | 0/0/0/0/2/0 | "How does the command pick the folder name out of a scan's `Detail` path? → A: The first path segment that starts with an issue key in the re" |  |
| 799-security-control-threat-model | #799 | 3 | 0/0/0/0/3/0 | "Does a change that makes a control stricter need a threat model too? → A: Yes, any change to what a control refuses or lets through, so "add" |  |
| 809-pre-open-step | #809 | 3 | 0/0/0/0/3/0 | "What is one item a pre-open check finds called? → A: A problem, with a   kind of "to fix" or "needs a person"; the file stays the pre-open r" |  |
| 810-pre-open-import-check | #810 | 2 | 0/0/0/0/2/0 | "How long may one run of the import check take? → A: 60 seconds, the   timeout `approve-imports` already uses, and a timeout records an error" |  |
| 814-agent-accepts-records | #814 | 2 | 0/0/0/0/2/0 | "When does the agent run `wfctl arch agent-accept` on a record? → A: As soon as the record is complete, meaning `Considered` is filled and `w" |  |
| 818-whole-system-threat-model | #818 | 3 | 0/0/0/0/3/0 | "What does `/threat-baseline` do when auto-approve is off? → A: It runs upstream's bootstrap and then upstream's interview with the user. The" |  |
| 828-session-verify-durations | #828 | 2 | 0/0/0/0/2/0 | "How far back does `wfctl timings` look? → A: The last 30 days by default. `--since <N>d` changes the window, and `--since all` uses every ev" |  |
| 833-agent-accept-with-approval | #833 | 3 | 0/0/0/0/3/0 | "When the user runs review sign-off or approve-imports in their own terminal, does it still ask for the typed head sha or digest? → A: Yes, k" |  |
| 859-ask-rule-literal-star | #859 | 0 | 0/0/0/0/0/0 | "(no Q line; findings only)" |  |
| 872-test-implementation-methodology | #872 | 5 | 0/0/0/0/4/1 | "Which coverage does the gap analysis read? → A: The changed code; the repository-wide figure is CI's.   Basis: #623's completion table ("Pre" | Issue names unit/integration/system/end-to-end; plan contract has four other levels. #877 (plan contract) was created a day later, so not shown knowable. |
| 876-testing-strategy-discovery | #876 | 3 | 0/0/0/0/3/0 | "How does an area policy point at the repo-wide policy it builds on? → A: It carries no field. An area policy builds on whichever repo-wide p" |  |
| 877-test-planning | #877 | 4 | 0/0/0/0/4/0 | "What does decompose do with an obligation that no sub-feature delivers?   → A: Decompose stops and lists it under `Escalations`, and the mai" |  |
| 878-pre-code-testing-review | #878 | 3 | 0/0/0/0/3/0 | "On the spec route, which findings does `Assessment` list? → A: each open `TR` finding and each open `PR` finding that cites `test-plan.md` a" |  |
| 880-isolated-mutation-design | #880 | 3 | 0/0/0/0/3/0 | "A fault makes one selected test fail and another error. Which outcome does wfctl record? → A: `killed`.   Basis: `fault-outcome-from-test-re" |  |
| 890-doctor-testing-policy-shape | #890 | 2 | 0/0/0/0/2/0 | "Is `## Open decisions` part of a policy's shape? → A: No.   Basis: section 10 of the `testing-strategy` skill and issue #890 both list only" |  |
| 891-accept-marks-superseded | #891 | 2 | 0/0/0/0/2/0 | "What does the accept do when `old`'s status can't be read? → A: It refuses   with nothing written and prints `supersedes 'old', which has no" |  |
| 893-testing-strategy-outside-wfctl | #893 | 2 | 0/0/0/0/2/0 | "Which repository evidence counts as naming a second reviewer? → A: A   second person in `CODEOWNERS` counts with no confirmation. A review g" |  |
| 905-auto-sign-off-after-round-cap | #905 | 2 | 0/0/0/0/2/0 | "If an owing group's latest round started and never completed, does the local check sign off? → A: B, it refuses and stops for the user's sig" |  |
| 935-verify-once-per-branch | #935 | 3 | 0/0/0/0/3/0 | "Once review is done, which step does `wfctl status` show as waiting for the full run? → A: A new `full-verify` substep under `review`.   Bas" |  |
| 945-final-review-group | #945 | 2 | 0/0/0/0/2/0 | "What releases the refusal in `review start` when the first group can't run? → A: A person's sign-off on a branch commit, which also counts a" |  |
| 947-threat-markers | #947 | 4 | 0/0/0/0/4/0 | "Should `wfctl arch accept` also refuse a record whose markers and list items don't match? → A: Yes. `doctor` warns while the record is propo" |  |
| 982-store-state | #982 | 4 | 0/0/0/0/4/0 | "How do two stores running at once behave? → A: No lock of wfctl's own. The   run that loses to git's lock prints `⚠ another Git process is u" |  |

Totals: asked=187, a=1, b=3, c=0, d=0, e=177, u=6

## B. Escaped defects

Conf = confidence the issue text shaped the gap (H/M/L). "inf" = introducer inferred by me (git log -S or fix-PR text), not named in the catalog. Spec = a `<issue>-*` folder exists on origin/specs-trunk.
Categories: a missing context, b unclear scope, c lost decision, d insufficient requirements, e not attributable, u unknown / no originating issue found.

### B1. Introducers the catalog names (21)

| Defect | Sev | Pattern | Introducing PR/issue | Originating issue | Spec | Cat | Conf | Justification |
|---|---|---|---|---|---|---|---|---|
| D3 | S3 | P2 | #59 | #59 deployment key to metadata | y | d | L | Issue's Compatibility section worries a stale skill "silently loses its .claude/skills/ mirror" and wants "one loud check"; it never says the dropped mirror copy stays on disk for doctor to find. |
| D12 | S3 | one-off | #155 | #38 orphaned files after rename | n | d | L | Issue weighs "Report vs Remove", "safe against a consumer having edited the file"; silent on project-authored (never-installed) files sharing the install dir. |
| D17 | S3 | P11 | #193 | #181 sidebar skipped | n | a | M | Issue frames "the four attribute flags" and a four-row table; the sidebar has six fields, and Step 5 inherited "four". |
| D18 | S2 | P4 | #69 (#96) | #69 | y | e | H | Two spellings of "implement open" in two functions: a code slip; issue constrains nothing about it. |
| D20 | S2 | P6 | #208 | #120 foreign ancestor spec dir | y | e | H | Issue's own verification list says "no delivery.md match anywhere, asserting the result is unresolved rather than B's feature". Requirement was stated; the first fix missed it. Counter-example: the issue was good. |
| D21 | S3 | P3 | #133 | #133 fan-out review skill | y | d | L | Acceptance wants a step that "confirms every dispatched reviewer returned findings"; says nothing on reviewers still running (not yet reported vs missing). |
| D32 | S3 | P1 | #343 | #304 rule 6 | y | e | M | Issue fixed the sentence-crossing bug and its repro already contains "Both routes resolve." as a fact; the vocabulary list was a code choice. |
| D33 | S3 | P8 | #142 | none (PR #142 "Closes #84" points at a docs PR) | n | u | - | No originating issue; the wrong "allowed-tools is Claude-only" premise lived in the PR body. |
| D38 | S3 | one-off | #535 | #509 declare trunk | n | d | M | Issue says check config should report "a declared trunk that names no local or remote branch"; null, `HEAD`, and revision expressions were not named. |
| D39 | S3 | P2 | #498 | #498 check drawing at design gate | y | d | L | "Done when" has four happy/sad cases on the records; none covers "no resolvable trunk, so committed records can't be enumerated". |
| D40 | S2 | P8 | #380 | #200 is a session open now | y | e | M | Zsh word-splitting of `${VAR:+--flag}` is an environment fact the issue had no reason to carry. |
| D43 | S2 | one-off | #69 (#96) | #69 | y | d | L | Issue quotes the sentinel write (9b) and "Writing the file on a red build reports done"; never says a later-grown tasks.md must reopen it. The sentinel predates the issue, so weak. |
| D46 | S2 | P3 | #570 | #264 sentinel goes stale | y | e | M | Issue's example adds a distinct T002, discusses mtime at length; same-name task comparison was the fix's own choice. |
| D47 | S3 | P7 | #133 | #133 | y | e | M | Issue says reviewers "run the `code-review` rubric"; host built-in shadowing the name is an environment collision. |
| D49 | S1 | one-off | #608 | #40 save work on forced removal | y | d | M | Design item 3 says "Ignored **folders** that the repository lists under save_on_remove"; a listed file, or a folder containing the spec dir, falls outside the sentence. Acceptance fixture lists "a listed ignored folder" only. |
| D50 | S1 | P4 | #557 | #365 feature-paths path refused by guard | n | d | H | Whole issue is drawn for one layout: "The spec root is a worktree: specs-trunk, checked out beside the project". The default layout (spec root is the main checkout) was knowable and unstated; fix then treated main as a spec store. |
| D52 | S2 | P2 | #200 | #200 | y | d | L | Issue asks for "a per-session identity the state dir does not currently carry" but not who supplies it; code read an env var nothing set. |
| D59 | S3 | P4 | #708 | #695 approve-imports diff | y | e | M | Issue asked escaping for this call's stderr only; the three other error sites were pre-existing and outside scope. |
| D60 | S3 | one-off | #740 | #740 SVG drawings | y | e | M | Issue defers "how each check reads an SVG" to the spec; browser vs GitHub attribute resolution is implementation detail. |
| D64 | S3 | P11 | #799 | #799 threat model | y | e | M | Single-branch clone behaviour is an environment fact; issue is about a different gap. |
| D66 | S1 | P1 | #407 | #407 WFCTL_AUTO_APPROVE | y | e | M | Issue says "/start-session is not edited at all", mentions no permission rule; the `:*` rule semantics came from other work. Catalog attribution looks loose. |

### B2. Introducers the classifier found (11 with an originating issue)

| Defect | Sev | Pattern | Introducing | Originating issue (inf) | Spec | Cat | Conf | Justification |
|---|---|---|---|---|---|---|---|---|
| D29 | S2 | P3 | #133 work | #133 | y | e | M | Acceptance says reviewers must "return findings" and a silent one is not a pass; counting any non-empty file contradicted the skill's own rule. |
| D31 | S2 | P4 | #200 work | #200 | y | d | L | Issue argues an `end`-aware predicate is "not sufficient" but never states a caller that ended its session must be able to take the branch back. |
| D41 | S2 | P4 | guard #129/#132 | #129 worktree guard | n | a | M | Issue distinguishes create/read/mutate across worktrees; the spec root outside the repo had existed since #18/#25 and is never mentioned, so the guard refused the dir feature-paths hands out. |
| D48 | S1 | P2 | #26/#27 (#39) | #27 skip durable specs | y (26) | d | M | Issue treats "outside the worktree" as durable: "the specs are not in the worktree, teardown does not touch them, and there is nothing to rescue". Unpushed/uncommitted external dir was not considered (#56 later opened for it, per #40). |
| D51 | S2 | P5 | #571 release script | #571 | y | d | L | Issue's text has nothing on fork PRs or on who controls the head branch name used for the exemption (grep for exempt/fork/release/ finds nothing). |
| D53 | S2 | P5 | #640 | #637 record commits each group covered | n | d | L | Issue "makes wfctl, not the coordinating agent, the record"; states no trust boundary for local git state (grafts, replace refs, tags). |
| D54 | S1 | P5 | #664 | #626 round cap | y | d | L | Goal says "three rounds ... on one change"; counting method deferred to brainstorm ("How wfctl counts rounds"); a branch rename resetting it was knowable. |
| D55 | S1 | P8 | #132 guard | #129 | n | d | L | Guard issue is Claude-hook shaped; wfctl installs for Bob too (#650 fix). |
| D57 | S1 | P2 | #694 (#544) | #544 package per context | y | u | - | Issue text has no approval step; #695 says the flaw "predates the fix under review" and was designed in the PR. |
| D58 | S1 | P5 | #640 (review key) | #637 | n | d | M | Issue declares the `review` key without saying where it is read from. #711: "Only review.rounds and trunk come from the trunk's copy, since the agent can edit the branch"; the later issue #709 "assumed review start read the groups from main". |
| D61 | S2 | one-off | #660 | #627 CI check | y | d | M | Issue designs a required CI check on pushed review notes; no word on fork PRs or `pull_request_target` checkout. |

### B3. No originating issue found (14), all (u)

D14 (74c0a591, no issue), D15 (aae89e7e, no issue), D27 / D11 / D25 / D26 (initial commit 822d2825), D44 (6f476679), D56 (4e7b7058), D5 (6f476679), D37 (#47/#57 vendored tree), D6 (#59/#112, unclear), D24 (cdb68d7a / 1d4eb8ee, no issue number), D8 (230484b2). Introducing work predates the issue-per-change habit or carries no issue; nothing to judge.

### B4. Not attempted
21 of the 66 rows were not attempted, to bound the cost. 45 of 66 were attempted.

## C. Scope and rework, issue to PR

Sample: 239 merged non-release PRs, merged 2026-08-31 to 2026-12-07, each with at least one closing issue reference. Sorted by merge date, every 6th starting at the 3rd = 40 PRs. First closing issue used where a PR closes several. Data: GraphQL (issue body, comments, userContentEdits, timeline; PR body, commit count, reviews).
Depth: rows marked [deep] had issue + comments + PR body read; rows marked [signal] were judged from edits/comments/commit counts/PR keywords/follow-up cross-refs only.
Categories: a missing context, b unclear scope, c lost decision, d insufficient requirements, e not attributable to the issue, none = no problem found.

| PR | Issue | Depth | Class | Evidence |
|---|---|---|---|---|
| 130 | 105 | deep | none | Issue found one failing command; PR found three. Issue already said "`pytest` ... should be checked alongside". |
| 132 | 129 | deep | none | Maintainer comment 1 min after first commit re-routed where the hook ships (#85 blocker); #136, #137 split out by design. Ordinary decomposition. |
| 164 | 111 | deep | e | Issue sat 5 days "blocked on #85"; comment: "this is not design work any more - it is opening a PR for a branch whose blocker disappeared". |
| 190 | 189 | deep | none | PR: "Deferred: the level-2 pass itself" - matched the issue's own scope. |
| 208 | 120 | deep | e | Issue AC2 ("a mismatch resolves to unresolved, never to the ancestor's feature") only partly met; #263 same day: "#120 named this and closed without it." Delivery gap, not an issue defect. |
| 224 | 222 | signal | none | 2 commits, no comments. |
| 238 | 35 | deep | b | Umbrella "inventory" issue, 27 days old. Comment: "A2 and A3 look obsolete." Panel finding on PR: "The issue's symptom is unchanged" -> extra commit; PR delivered only A1 (worktree_dir). |
| 253 | 244 | signal | none | 3 commits, no comments. |
| 272 | 173 | signal | none | 2 commits; PR notes a policy tension, unfiled. |
| 285 | 283 | deep | none | Issue self-contained; 2 commits. |
| 310 | 300 | signal | none | Audit issue, 2 commits. |
| 319 | 240 | deep | c | Body edited twice (17:42, 17:43 on 09-06) after work began; implemented, 3-reviewer panel, then parked: "Held - the 'zero steps' premise does not hold, and the flip authorizes unattended issue creation". Later: "the 'What' / 'Why now' sections above are wrong"; #131 (tracker writes are outward-facing) was the decision the issue did not carry. Re-landed 09-10 behind #280. |
| 338 | 332 | deep | d | Comment before PR: body "understates it - a pass that succeeds can be unable to change what the predicate reads". Minor; fixed pre-PR. |
| 367 | 366 | signal | none | 4 commits, no comments. |
| 379 | 364 | deep | a | Comment: "Re-scope: the premise this issue opened with is refuted" (4 probes). 15 commits, +1826. Premise asserted without a test. |
| 393 | 392 | deep | none | Clear AC list. PR names an unfiled follow-up. |
| 427 | 420 | deep | none | Issue's "expected answer" rejected in comment ("too broad"), but the issue said "that is the thing to argue in the record, not to assume". Worked as designed. |
| 449 | 397 | signal | none | 5 commits, no comments. |
| 477 | 276 | deep | e | Bug issue on the Stop hook; PR removed the whole checker, driven by broader issue #476. 276 closed as side effect. |
| 511 | 498 | deep | d | Comment changed the flag in "Done when" item 3: "`--dry-run`, not `--check`" (name collision with `arch check`). Minor. |
| 540 | 539 | signal | none | Small test fix. |
| 550 | 545 | deep | a | Issue asked for a second rule in `conversation-response-shape`; PR: "left undone on purpose ... that rule belongs to `conversation-response-shape`, which left wfctl's bundle in #485". |
| 566 | 293 | deep | none | 31 days from filing to PR; 24 commits; follow-ups are new findings. |
| 581 | 579 | deep | e | Issue is itself rework: "fixes ... committed on the #264 branch after its last push, so PR #570 merged without them". Process, not issue text. |
| 601 | 359 | deep | none | Long, evidence-rich issue with "What is not the problem". 47 commits, +5024; open questions in PR are new design choices. |
| 641 | 628 | deep | none | PR: "The issue proposed ... `wfctl arch none`. We didn't do that" with reasons. A proposal rejected on argument. |
| 660 | 627 | signal | none | Follow-ups #654, #658 are new findings (fork PRs, forged note). 29 commits. |
| 674 | 649 | deep | b | Bundle issue; spec split it into #655/#656/#657 (PR closes 649+657); #652 "649-contexts-module record differs from the #649 tasks", #653 "Two open choices". Open question and sequencing lived in comments (item 3 waits on #544). |
| 704 | 703 | signal | none | 2 commits. |
| 717 | 711 | deep | d | PR: "The change differs from the issue's proposal in two places": unreadable trunk `wfctl.json` stays refused; warn only when branch sets `review.commands`. Edge cases absent from the issue. |
| 733 | 732 | signal | none | Refactor, 1 commit. |
| 753 | 752 | signal | none | 1 commit. |
| 781 | 769 | signal | none | 1 commit; follow-ups new. |
| 820 | 799 | signal | none | 17 review rounds but 1 commit; follow-ups from acceptance run. |
| 846 | 833 | signal | none | Follow-ups #849-#851 new findings. |
| 903 | 745 | deep | b | Two edits same day (18:05, 19:49) plus comment "Scope addition from #739" (Context Map drawn by stability). Scope grew in a comment within hours; before first commit (11-30). Minor. |
| 913 | 891 | signal | none | 1 commit. |
| 970 | 954 | deep | e | PR: "Not done: the issue asks for a render of the three drawings ... The machine this ran on has no SVG renderer." Environment limit. |
| 991 | 988 | signal | none | Follow-up #990 is a described sub-feature case. |
| 1013 | 115 | deep | none | Filed 09-01, merged 12-06 unchanged; stale doc follow-up #1012 is PR-side. |

### Counts (n=40)
a 2, b 3, c 1, d 3, e 5, u 0, none 26. (14 of 40 had something; 26 had no problem found.)
Deep reads: 26. Signal-only: 14 (all classed none; they might hide undetected issues).

### Search follow-ups
GitHub search rate limit hit after about 17 issues. For the rest, follow-ups came from issue timeline cross-references (first 40 events) and PR "Filed as" text.

## D. Agent-filed issues, duplicates, and drawings

Data: `gh issue list --state all` (740 issues, all authored by `aamarin`, the one account that humans and agents share), plus GraphQL for edits, comments, reopen/duplicate events.

### How "agent-filed" was identified
Author does not discriminate (740/740 `aamarin`). I used body phrasing: "found by the review panel on #N", "Found in #N's code review, round 4", "left out of that PR", `/speckit.analyze on ... found`, the decompose template (`## Entry Points` + `## Estimate`, 49 issues), and issues born from end-session / session work. This is inference, not provenance: some rows may be human-written with agent help. Nothing in the issue says which skill filed it.

### Table 1: sampled agent-filed issues (36)
Legend: prov = names originating PR/issue; AC = acceptance criteria or "done when"; fate as of today; edits = body edits after filing. Problem class: a missing context, b unclear scope, c lost decision, d insufficient requirements, f duplicate, fine.

### Review findings left unfixed (12)
| # | filed | fate | prov | AC | class | note |
|---|---|---|---|---|---|---|
| 14 | 08-01 | done 0d | Y | no | fine | "Surfaced while reviewing #13", 10 ruff findings, fixed same day |
| 171 | 09-04 | OPEN 94d | Y | no | d | "Candidate fixes, none chosen"; "Found by: review panel on #149 phase 1"; no done-criteria |
| 203 | 09-05 | OPEN 93d | Y | yes | fine | "Three homes, one pin", has DoD; stale anyway |
| 260 | 09-06 | done 0d | Y | no | fine | "Two decisions, not one"; source named |
| 355 | 09-11 | OPEN 87d | Y | yes | fine | "How it surfaced", "Why it is not #335"; stale |
| 429 | 09-19 | OPEN 79d | Y | yes | b | "Two findings from #422's review panel ... share a shape": two issues bundled |
| 658 | 10-26 | OPEN 42d | Y | no | d | "Each review round of #627 found more forms"; no done-criteria |
| 715 | 11-04 | OPEN 33d | Y | yes | fine | "found in the review of #711, left out of that PR" |
| 807 | 11-18 | OPEN 19d | Y | no | b | two findings in one issue ("The code review panel on #797 found both") |
| 895 | 11-29 | OPEN 8d | Y | no | d | clear problem + example, no AC |
| 975 | 12-05 | OPEN 2d | Y | no | d | "found in review of #959 and left out" |
| 1027 | 12-06 | OPEN 1d | Y | no | fine | one-line fix named, "Found in #255's code review, round 4" |

### Analyze findings (5)
| # | filed | fate | prov | AC | class | note |
|---|---|---|---|---|---|---|
| 408 | 09-17 | OPEN 81d | scan path only | no | c | "`/speckit.analyze` on 339 found four places... settling this is a human's call"; no issue ref, decision left to a person, sat 81d |
| 504 | 09-27 | OPEN 71d | Y | no | c | two options listed, none chosen |
| 652 | 10-26 | done 0d | Y | no | fine | "unattended run shouldn't rewrite the tasks...", explicit what-not-to-do |
| 600 | 10-15 | done 5d | Y | no | fine | "found six problems that each need a design choice"; closed with 3 comments |
| 331 | 09-10 | done 1d, 2 edits | Y | yes | f | rewritten at 04:41 next day to absorb #333 (see dupes) |

### Delivery (decompose) issues (10)
| # | filed | fate | prov | AC | class | note |
|---|---|---|---|---|---|---|
| 12 | 08-01 | NOT_PLANNED 0d | Y | yes | f | "Superseded by #10", filed 80 min after #10 |
| 31 | 08-09 | done 8d | Y | yes | fine | has Provenance, Entry Points, Out of Scope |
| 120 | 09-01 | done 4d | Y | yes | fine | 6 KB, file:line entry points |
| 828 | 11-19 | done 1d | Y | yes | fine | |
| 567 | 10-09 | OPEN 59d | Y | yes | fine | stale |
| 576 | 10-11 | OPEN 57d | Y | yes | fine | "Source Task: none, found by a review panel on PR #573" (priority low) |
| 583 | 10-12 | OPEN 56d | Y | yes | fine | stale |
| 587 | 10-12 | OPEN 56d | no | yes | d | "Entry Points: None yet"; "needs a design before it can be estimated" |
| 684 | 11-01 | OPEN 36d | Y | yes | fine | stale |
| 952 | 12-03 | OPEN 4d | Y | yes | fine | |

### End-session / session-born new work (9)
| # | filed | fate | prov | AC | class | note |
|---|---|---|---|---|---|---|
| 239 | 09-06 | done 0d | no | no | fine | "Not a write bug, a reporting one"; shapes, none decided; fixed same day |
| 244 | 09-06 | done 0d | Y | yes | fine | "Child of #147" |
| 354 | 09-11 | OPEN 87d | Y | no | c | "Open questions for the design pass"; "Why this is not #352" |
| 371 | 09-13 | done 1d | Y | no | fine | "The open question this issue has to answer first" |
| 386 | 09-15 | OPEN 83d | Y | no | d | Codex/Copilot port, evidence but no AC |
| 446 | 09-22 | OPEN 76d | Y | yes | fine | 87 of 124 open issues lack priority; filing path cannot set a label |
| 575 | 10-11 | OPEN 57d | Y | yes | fine | |
| 914 | 12-01 | OPEN 6d | Y | no | d | lists 5+ files, no AC |
| 938 | 12-02 | OPEN 5d | Y | yes | fine | 7 KB |

Tally (36): fate: 11 closed completed, 1 not planned, 24 open (17 open more than 30 days, 7 newer). Reopened: 0. Edited after filing: 1 of 36 (#331, rewritten to absorb #333). Outside the sample, #5 was rewritten three days after filing ("Updated 2026-08-01 after design", four acceptance criteria changed). Class: fine 22, d 7, c 3, b 2, f 2. Source split: review 12, analyze 5, decompose 10, end-session 9. Review-cap-specific provenance ("round cap") appears in only a few; the "found by the review panel ... left out of that PR" pattern is the dominant shape.

Provenance was present in 34 of 36 (only #587 and #239 lack an issue reference; #408 has only a scan path). Acceptance criteria present in 19 of 36: 10 of 10 decompose rows, but only 4 of 12 review rows and 1 of 5 analyze rows. Review- and analyze-sourced issues were written as prose problem statements and most of them have no AC; decompose issues use a template that forces AC.

### Table 2: duplicates across all 740 issues
No issue has stateReason DUPLICATE and no MarkedAsDuplicate event exists. Duplicates were closed by comment ("Closing as a duplicate of #N", "Folded into", "Superseded by", "Merged into"). 15 pairs found by scanning every comment and body:

| closed | filed | closed | survivor | survivor filed | survivor open when 2nd filed? | note |
|---|---|---|---|---|---|---|
| 12 | 08-01 | 08-01 NOT_PLANNED | 10 | 08-01 (80 min earlier) | yes | "Superseded by #10" |
| 37 | 08-10 | 10-12 | 40 | 08-12 | #37 open, yes | "Closing as a duplicate of #40" (2 months late) |
| 131 | 09-03 | 09-03 (8 min) | 127 | 09-03 (24 min earlier) | yes | "Filing this separately was the wrong call" |
| 161 | 09-04 | 10-20 | 382 | 09-15 | yes | sweep closure |
| 225 | 09-06 | 10-20 | 402 | 09-16 | yes | sweep closure |
| 233 | 09-06 | 10-20 | 247 | 09-06 (4h later) | yes | #247 then noted #233 asked one thing it didn't cover |
| 312 | 09-09 | 11-01 | 432 | 09-20 | yes | "covered by #432" |
| 333 | 09-10 | 09-11 NOT_PLANNED | 331 | 09-10 (80 min earlier) | yes | "Merged into #331"; #331 rewritten overnight |
| 377 | 09-14 | 09-14 NOT_PLANNED | 378 | 09-14 (63 min later) | yes | "Found during review of #364 (r2 and r3)" |
| 413 | 09-18 | 10-20 | 590 | 10-12 | yes | sweep closure |
| 428 | 09-19 | 10-20 | 426 | 09-19 (21h earlier) | yes | "ran the same experiment" |
| 459 | 09-23 | 09-26 | 487 | 09-25 | yes | superseded by an epic, not a pure dup |
| 521 | 09-28 | 09-29 | 502 | 09-26 | yes | "Closed #521 as a duplicate" |
| 845 | 11-21 | 11-21 (5 min) | 833 | 11-20 | yes | "Folded into #833" |
| 957 | 12-04 | 12-04 (10 min) | 728 | 11-06 | yes | "Folded into #728" |

Count: 15 pairs (about 2% of 740). In all 15 an earlier open sibling existed when the later one was filed, so a title/body search would in principle have found it. 7 closed within a day of filing (12, 131, 333, 377, 521, 845, 957), meaning the filer noticed straight away; 8 were closed late: five in one triage on 2026-10-20 (161, 225, 233, 413, 428), others weeks later (37, 312, 459). Who filed: not determinable, the account is shared. #131, #845 and #957 read like agent self-corrections. The tracker config has no search verb, and `wfctl issue list` returns at most 20 open issues assigned to the current user (#296), so an agent can't check through wfctl whether an issue about the same work exists before filing.

### Diagrams added after filing
Mermaid appears in 9 issues. Added by later edit (diff history): #1055 (05:13 flowchart added 7 min after filing), #1037 (added ~9h after filing, 07 Dec), #623 (added 26 Nov, 2 edits after filing), #871 (added 3h after filing). #100 and #1057 had it from the first captured revision or early. 121 of 740 issues carry ASCII box diagrams (other arrows) in the body from filing, so diagrams are common in this repo's issues but rarely added as a repair.

### Limits
- Agent vs person is inferred from phrasing. The sample is a spread, not random; the 36 were chosen to cover the four sources over time.
- Only issues touched by the "found by" phrasing were sampled for review findings; the review-round-cap path (`agent-sign-off` filing) specifically is hard to isolate. #1024 and #905 are the specs for it, and their issue output lies mostly in the last two weeks.
- "Class" is my judgment; I did not read every body in full. Fate for open issues says stale, not wrong: maintainers may have deprioritised them.
- Edit diffs show at most that a section appeared, not why.

## H. PFMS issues

PFMS is a private repository, so this section records the shape of each issue and leaves its subject matter out. Both bodies were read on 2026-12-08, and neither had been edited since it was filed (GitHub's `lastEditedAt` is empty).

| Issue | Kind | Filed | Comments | Drawing | Body sections | Downstream |
| --- | --- | --- | --- | --- | --- | --- |
| PFMS #1335 | Enhancement | 2026-11-29 | 0 | ASCII before and after, first thing in the body | Context, Entry Points, Acceptance Criteria, Verification | Open, no PR. Nothing to trace yet |
| PFMS #1415 | Research | 2026-12-06 | 3, about 43,600 characters in all | None in the body. The acceptance criteria ask for data-flow diagrams as a deliverable | Context, Entry Points, Acceptance Criteria, Verification, Dependencies, References, Estimate, Out of Scope | Open, no PR. The research is in progress |

Body and comments on PFMS #1415:

1. The body's Dependencies section says "Depends on: None". The first comment names one open issue as a prerequisite to persisted imports, says two others must be resolved before the external account mapping is fixed, and tells the reader not to duplicate two issues that already track reporting.
2. One acceptance criterion asks for "the simplest option meeting a stated freshness target". The third comment (2026-12-07) sets cost and financial integrity as the priority instead, and says the earlier hourly proposal "is no longer the preferred MVP default". The body still reads as before.
3. The third comment states its own authority: "No schema, provider contract, paid pricing, or formal architecture record has been accepted by this comment. No code changes or additional issues are requested at this stage."
4. The body's Out of Scope section rules out production integration and schema migrations, and its Estimate says "research and design only".
