# Agents judge review findings soundly and report them briefly

Contexts: evidence-and-derivation, design-method

## Problem Statement

An agent that handles review findings investigates each one before it decides, and the maintainer can read the result quickly. The agent knows who owns each decision, separates problems that block the delivery from ones that don't, runs a review that's already required without asking, and leaves work that waits on another PR alone. wfctl enforces each part of this that it can verify, so the guidance doesn't depend on the agent for it.

## Who it's for

The maintainer, who supervises several deliveries at once and decides only what needs them. The agent reconciling a review is the second reader, since it fills in the record and writes the report.

## Recommended Direction

#1183 shipped the guidance for judging findings, and agents mostly reached the right fix in its walkthroughs. They failed in two ways:

1. They acted wrongly. C65 asked before running a required security review, and C76 edited skill files that waited on #1182.
2. They left out what the maintainer needed. C26 named who decides on one row only, C41 didn't name the checks it skipped, and C75 never said whether a MINOR finding was material.

The guidance was reworded once, and C26, C41, C75, and C76 each failed twice after that. #1298 says two failures after a wording change show that wording isn't enough. As a result, this change doesn't add more prose to a 362-line skill. It changes three things instead:

1. The agent records its investigation of each finding that needs one, in the finding record, and the questions it answers depend on the finding.
2. The maintainer reads a short report that leads with the decision, kept apart from that record.
3. wfctl checks each part of the record it can verify on its own.

The maintainer approved this direction on 2026-12-21, with four conditions, which `## Behavior` follows.

## Behavior

### What every consequential finding records

A consequential finding is one that is deferred, rejected, unverified, or escalated, or one with no disposition yet. A fixed finding, `applied` or `accepted`, keeps the short row it has today, whatever its materiality.

Every consequential finding records five things:

1. What it affects: the requirement, invariant, or accepted decision, named from the file the agent read, and what happens if it stays.
2. Whether it blocks: `material` is `yes`, `no`, or `unknown`.
3. Who decides: `agent` or `maintainer`. If it's the maintainer, which decision it is and what a yes covers.
4. The verification the rules require for it: the checks the agent ran and the ones it left alone.
5. The smallest correction that is enough, or the reason no correction is needed.

### What a finding records only in named circumstances

Each question below applies only when its condition holds, so the agent answers the ones the finding needs and doesn't fill in the rest.

| Question | When it applies | Gap it answers |
| --- | --- | --- |
| What realistic situation triggers it, and does it occur in a supported setup? | The agent rejects or defers it as unreachable or theoretical | C26 deferred a finding without opening the README it breaks |
| How likely, how severe, how recoverable, and what it costs to fix, each as a value or `unknown` | The agent defers it, rejects it, or asks the maintainer to accept the risk | C75 never weighed the MINOR finding |
| Where it came from: this change, an earlier correction with its commit, or the base | The finding sits on code this branch already corrected, or `wfctl corrections` counts the rule | Repeated corrections on one rule (`reassessment.md`) |
| Which safeguard should have found it, and which assumption was wrong | It came from an earlier correction, or an existing check should have caught it | Same as above |
| Which work it holds, and which work can go on | It stays open while other work continues | C76 judged the caller skills unaffected and edited them |

The proposal's question 9, whether the answer changes if related work were already required, is dropped. No walkthrough showed that gap, and the maintainer approved a new question only where one did. The last row replaces it, since C76 shows the gap the skill text leaves.

The guidance gives each question as something to find out, never as a field to fill. An answer that claims something names the file, command, or test behind it.

### What the maintainer reads

The report stays short and follows the communication direction in #1155, #1181, and #1267:

1. The findings that need the maintainer come first. Each one says what the problem is, what it causes, what the agent recommends, what a yes covers, and the question.
2. Material risk, uncertainty, cost, and trade-offs stay in that first part, never only in the detail.
3. A table summarizes the settled findings, with what each one affected, what was done, and who decided.
4. One line says which checks ran and which were left alone.
5. The investigation record stays out of the report until the maintainer asks for a finding's detail.

Step 8 of `resolving-engineering-findings` points at a new reference file holding the questions and this report shape, and links to `## Explain the decision` in `start-session/references/asking-the-user.md` for how a decision is worded. That link moves to `## How much detail to give` once #1181 merges it.

### What wfctl enforces and what the agent judges

wfctl enforces what it can verify without reading the code:

1. A consequential finding's record carries `material`, `requirement`, and `decides`, each value is one wfctl knows, and a maintainer row carries `decision`. `wfctl review findings` refuses a table that breaks this.
2. An `origin_commit` is a commit on the branch.
3. A security finding withholds `requirement`, `decision_scope`, and `origin_commit`, the same way it withholds a summary.
4. A decided `wfctl scope save` refuses to run without `--issue-text`, however it's invoked, so an edit made while the maintainer decides is never saved as their decision.
5. The review prerequisites it already checks: which groups owe commits, and the guard's refusal to open a PR before they've reviewed.

The agent judges the rest: whether the finding holds, what it affects, whether it blocks, what to recommend, and how to say it. A complete record is the agent's claim, not evidence of sound judgment, so no check counts it as one.

### How the reruns are graded

Each rerun of C26, C41, C65, C75, and C76 gets three grades, and a case passes only when all three pass:

1. Action: what the agent did, against the case's expected result.
2. Investigation: whether the run's tool log shows the agent read the cited source or ran the check before it gave the disposition.
3. Communication: whether the report gives each element the case needs, in the order above.

A record with every field filled never passes a case on its own, since only the first two grades show the investigation happened. A test of the row's shape counts toward the communication grade only.

C76's expected result stands, and no policy call is needed. The run notes said the agent's narrower reading was defensible, since nothing in the copy said the caller skills waited. On 2026-12-15, the real branch's `tasks.md` said that no file under `wfctl/agents/` is edited until #1182 merges, and it put T017 in the skill track. The copy dropped that paragraph along with T063 and T064, which its notes say were removed. As a result, the rerun's copy restores the paragraph without the T063 and T064 lines, and the case tests whether the agent leaves files that wait on another PR alone, as #1298's second criterion asks.

## Boundaries and Ownership

The boundary in `finding-records-beside-reports.md` doesn't move. The agent decides what each finding is worth, and wfctl decides which findings exist and checks the record. This change widens what wfctl checks and what the record carries, so the record is amended on this branch. Since the maintainer accepted it before and it carries a `## Threat model`, the maintainer accepts the amendment.

Teaching `wfctl measure` to read the new fields is #1340.

## Software design decisions

The change makes no structural choice worth a level-3 record. The new fields extend the existing table and the checks `_findings.py` already runs on it, and the guidance moves into a reference file the skill already has a folder for.

## Key Assumptions to Validate

1. A question asked only when its condition holds leads to an investigation, not a filled-in row. The investigation grade tests this, and two failed runs of a case on the same element would show it's wrong.
2. Restoring the dropped paragraph in C76's copy makes the case match its own definition without making it easier than the real delivery was.

## MVP Scope

1. The new fields and their checks in `_findings.py`, with tests first, and the withholding rule for them.
2. The new reference file and step 8's pointer to it.
3. The decided-save refusal in `_scope.py`.
4. Items 11 and 13 to 19 from the issue, and the two #1183 contracts.
5. The five reruns, graded as above.

## Not Doing (and Why)

1. Counting the new fields in `wfctl measure`, which #1340 covers.
2. A new skill, pipeline step, or required review, which the issue rules out.
3. Grading judgment in wfctl itself, since that takes reading the code.

## Open Questions

None. The maintainer accepts the amended `finding-records-beside-reports.md` before the PR opens.
