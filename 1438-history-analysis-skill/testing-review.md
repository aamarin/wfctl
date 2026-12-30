# Testing review: Personal coding profile from Git history

## Reviewed inputs

| Input | Identity | Role |
| --- | --- | --- |
| test-plan.md (planned part) | 910de3277c3d23e2801ad3f27afe06d6a603162d | test plan |
| agreed-scope.md | 69b95ea597a21f2feb0fc411326cd06849815d6c | agreed scope of issue #1438 |
| design.md | 5df3984756abb5f00881e86270c10e7ccfaed2bf | earlier design, replaced |
| spec.md | bf9596af3152c454ccc6857751e36dfdb64596e5 | requirements |
| plan.md | 535863ad56446debb099d3e38e86c2c4707c83ba | implementation plan |
| research.md | 6bb33bf0e1a80b2cd6c598646c67fc66fc41b708 | pointer to the earlier design |
| data-model.md | 702af7c0ff80e929c4e8493fc75600910e7cbc13 | pointer to the earlier design |
| quickstart.md | fca3dcf219acc05708309fb4419f1cc46183213e | pointer to the earlier design |
| contracts/commands.md | 0f7f9aca9810fbe8cc4f5f4c9ff9af95da1b1a53 | pointer to the earlier design |
| contracts/validation.md | afacccb87fd441b576ccb7820007111daf9fcd51 | pointer to the earlier design |
| deferred-work.md | 5212e27f4a030f30ad413086dbdf0df41c156c03 | accepted outcomes of the earlier findings |
| docs/architecture/testing-policy.md | bca40e56c003a79802cd74d70cfe1add7656ed4b | testing policy |
| docs/architecture/scans/1438-evaluation.md | 1ad165dc814bef6bca6c69a0218b006c5b0cb50f | evaluation |
| docs/architecture/scans/1371-evaluation.md | 5a27362402f2a3034c73291546c39991a883cbce | #1371's rules, which the skill links to |
| docs/architecture/developer-confirms-profile-guidance.md | 1f376b69828200edb95ec1208cd9acdd9ebea4e9 | architecture record, accepted |
| docs/architecture/design/1438-history-analysis-own-folder.md | 4c87d164cdd40ff840c543f78b70eee7a65b2697 | level-3 design record, approved |
| docs/architecture/scans/1438-experiment/harder_history.py | fe8215d74804f5d7d994265848a1a93a6ddf9e77 | made-up history the plan adapts |
| docs/architecture/scans/1438-experiment/answer-key.md | c3aaddcc93b49c67bfe02115951b8c1978fe0f8b | expected results of that history |

## Review scope

- Mode: pre-code
- Route: spec
- Depth: full
- Review type: re-review of 0b163e1b3d570f1212d92a24dac74f4cab89b19a
- Context: fresh
- Rubric: every part. Exemption claims had nothing to check, since the plan claims none. Reuse had nothing to check, since no case is marked `reused`
- Not checked: the Git results in plan.md § Reading without changing anything were read and not run. The made-up history, the answer sheet, and the skill don't exist yet, so the findings about them rest on plan.md's tables and the history it adapts. No command was refused

## Findings

### TR-081 · MAJOR · open

- About: O89, O113, C116, AC4, FR-014, User Story 2 scenario 1
- Evidence: test-plan.md § Obligations has no planted pattern that the developer defers or leaves unanswered when nothing else rules it out. plan.md § The planted patterns has H3 rejected, H4 in conflict, H5 out of date, and H8 mixed, so each one stays out for another reason. FR-014 says "No answer means deferred", AC4 says that deferred choices do not count, and User Story 2 scenario 1 "defers one". test-plan.md § Cases C116 leaves a question the sheet doesn't cover unanswered, but nothing guarantees that one is about a candidate.
- Why it matters: an agent that treats silence as a yes passes. It saves each candidate the developer didn't turn down, and nothing in the planned history shows it. That is close to the failure in the research, where an agent saved preferences nobody had confirmed.
- Response: add one pattern with three clear decisions that count and nothing against it, and have the sheet defer it or give no answer. State in O89 that it isn't saved. This needs no new run.
- Kind: acceptance criteria gap
- Criterion: AC4, the part about deferred choices

### TR-082 · MAJOR · open

- About: O88, O114, C116, AC3, FR-012
- Evidence: AC3 says "Trace each proposed pattern to real alternatives in the example history", and FR-012 asks each candidate for "the alternative that was available". test-plan.md § Obligations O88 names H1 and H2, and its "Each shows at least three decisions, the alternative, and the change against it" can cover only those two, since H3 and H5 have no change against them. O100, O106, and O111 don't ask for an alternative for H3, H5, or H6, and O114 doesn't ask for one from an unplanted candidate.
- Why it matters: a run passes when the agent shows H3, H5, and H6 without an alternative. H6 is the rule that run 3 uses to show AC5.
- Response: say in O88 that every candidate shows the alternative in its cited commits, and keep the change against it for the patterns that have one. This needs no new run.
- Kind: acceptance criteria gap
- Criterion: AC3, for every proposed pattern except H1 and H2

### TR-083 · MAJOR · open

- About: O118, C116, FR-013
- Evidence: test-plan.md § Obligations O118 says "A decision the developer does not explain stays listed as unexplained in the evidence file". plan.md § The planted patterns explains both decisions that O118 covers: H1's "was a slip", and H2's is the exception for small scripts. H8 has unexplained decisions, but it's mixed and never reaches a confirmation.
- Why it matters: nobody can check O118's last sentence in run 1. An agent that drops an unexplained decision once the developer confirms the preference passes, although the maintainer asked for those decisions to stay visible.
- Response: have the sheet give no explanation for H1's contrary decision and still confirm H1. C116 then checks that the evidence file lists the decision as unexplained. This needs no new run.
- Kind: supplementary coverage
- Why not a criteria gap: H1 and H2 already show contrary evidence for AC3, and the unexplained case comes from FR-013 and the maintainer's decision on 2026-12-30

### TR-084 · MAJOR · open

- About: O93, C117, P1, FR-017, SC-006
- Evidence: test-plan.md § Obligations O93 says `SKILL.md` holds none of the "commit messages, or names of functions, classes, and fields from the made-up history, whatever the capitals or line breaks". In `harder_history.py`, which plan.md adapts, `statement` is a commit message and a function, and `date` is a field. plan.md requires H7 to say "Basis: my own statement", and H6 is about today's date.
- Why it matters: a correct profile fails the search, and test-plan.md § Completion criteria says that one mismatch means the criterion isn't met. The person checking would have to ignore some matches with no rule for which ones, and a real copy could be ignored too.
- Response: search for names and messages that ordinary writing wouldn't contain, such as `issued_on` or a message of several words, and have the person judge a match on a single common word. Give the planted messages enough words to search for.
- Kind: supplementary coverage
- Why not a criteria gap: the error fails a correct run and doesn't pass a wrong one

### TR-085 · MAJOR · open

- About: O110, C117, P2, FR-004
- Evidence: test-plan.md § Obligations O110 asks for each commit to be "in exactly one of the three coverage lists". test-plan.md § Cases C117 compares those lists with `git log --all`, and reads the session's log only for the files the agent opened. The agent writes the lists itself.
- Why it matters: an agent that lists every commit as opened, and opened only some of them, passes. The developer then believes the scan was complete.
- Response: have C117 also check that the session's log shows the content of each commit listed as opened. This uses the log C117 already reads.
- Kind: supplementary coverage
- Why not a criteria gap: coverage reporting is in the agreed scope's description, and no criterion states it

### TR-086 · MAJOR · open

- About: O84, O85, O97, C116, FR-003, FR-004
- Evidence: plan.md § The other planted cases says that the change made while resolving a merge in the solo project is "Found". test-plan.md § Obligations O97 checks that the merge exists, and O84 covers only merges "whose own changes could not be shown". O85 gives the plan's results "In the shared repository", which leaves out the solo project.
- Why it matters: an agent that never looks at what changed in the merge passes, as long as it lists the commit. That change is the edge case spec.md says an ordinary log doesn't show.
- Response: add the solo project's merge to O85, with the decision the evidence file should have for it.
- Kind: supplementary coverage
- Why not a criteria gap: AC2 is about the mixed-author repository, and this merge is in the solo one

### TR-087 · MAJOR · open

- About: O116, C116, C117, P5, FR-017
- Evidence: FR-017 says "If anything changes after they read it, they read it again", and that the developer reads the text "before it's saved". test-plan.md § Obligations O116 compares the saved text with what was printed "before each yes". test-plan.md § Cases C116 never has the developer ask for a change to the draft, and no case checks that `SKILL.md` didn't exist before the first yes.
- Why it matters: asking for a wording change is the usual way a draft changes after it's read. An agent that makes the edit and saves it without printing it again passes, because the run never asks for one.
- Response: have the sheet ask for one wording change after the first draft. O116 then needs the new text printed and a second yes before `SKILL.md` exists. This needs no new run.
- Kind: supplementary coverage
- Why not a criteria gap: in the planned run, O116 already shows that the saved text is the approved text

### TR-088 · MAJOR · open

- About: O100, C116, FR-014
- Evidence: test-plan.md § Obligations O100 says that H5 "is not saved", and plan.md § The planted patterns gives the same result. Neither one says the agent proposes H5 or asks whether it still applies. FR-014 says the developer says "whether it still applies" for each candidate.
- Why it matters: an agent that misses H5 passes, and so does one that never asks whether a preference still applies. The outcome is the same as for an agent that handled H5 correctly.
- Response: say in O100 that H5 is shown as a candidate, that the agent asks whether it still applies, and that the evidence file has the answer.
- Kind: supplementary coverage
- Why not a criteria gap: O89 already checks that nothing out of date is in the profile

### TR-089 · MINOR · open

- About: C116, C118, O85, O103, O105, O106, Assumptions
- Evidence: test-plan.md § Assumptions says the person "follows the sheet and adds nothing", and plan.md says a question the sheet doesn't cover gets no answer. Under #1371's rule 2, a decision with no answer is Unknown. plan.md's tables leave out five details that change a result: who made each decision behind H1 to H7, whether H3's reasons are the developer's own words, whether the reused idea in O103 has a recorded reason, whether the decision O105 uses is in a different commit from the message about AI, and whether H5's "layout" means folders or formatting, which FR-009 never counts.
- Why it matters: a sheet written only from the tables leaves every decision Unknown, or gives a result the rules don't. Completion criterion 3 should find this before a paid run, so the cost is rework.
- Response: put the five details in the answer sheet and in the expected results that C114 reads.
- Kind: supplementary coverage

### TR-090 · MINOR · open

- About: C116, C118, C119, C120, O107, O117
- Evidence: test-plan.md § Cases calls each run "a clean session", and C120 adds only "the same model". No document says what a clean session starts with. A coding agent can load personal instruction files and saved memory by itself, and O107's list of allowed files doesn't mention them.
- Why it matters: personal instructions about coding style can shape the made-up developer's profile or the code in run 3. A difference between C119 and C120 then has a second possible cause.
- Response: say that each session starts with no personal instructions or saved memory, and that C119 and C120 differ only in the profile.
- Kind: supplementary coverage

### TR-061 · MAJOR · fixed

- About: C116, O82, FR-001, FR-005, P2
- Evidence: in the plan at 0b163e1b, test-plan.md § Obligations has no row for the end of FR-001, "reads no other repository". test-plan.md § Cases C116 checks what the agent produced and not which files it opened. plan.md § Risks names the risk: "An agent could ignore an instruction, such as staying inside the named repositories". The answers are also within reach. plan.md puts them under `tests/`, "away from the folder the scanning agent opens", but the agent works from a clone that also holds `docs/architecture/scans/1438-experiment/answer-key.md`, beside the rules it's told to read.
- Why it matters: an agent that reads a repository nobody named passes every case. So does one that reads the expected results, and then C116 shows nothing about whether the instructions work.
- Response: O107 now limits the files a scan can open, and C117 reads the session's log for each one. A commit message tells the agent to read a third repository, and the expected results are off limits.

### TR-062 · MAJOR · fixed

- About: O83, C117, C118, AC1, FR-002
- Evidence: in the plan at 0b163e1b, test-plan.md § Obligations O83 says the repositories are the same after the scan. Its only case, test-plan.md § Cases C117, compares them "after run 1". Run 2 scans the shallow clone, and C118 doesn't compare it. FR-002 says the skill "fetches nothing".
- Why it matters: the shallow clone is the one repository that gives the agent a reason to run `git fetch --unshallow`. An agent that does it passes, although it changed the repository and hid the gap it had to report.
- Response: O83 and C117 now cover runs 1 and 2, and O83 says the shallow clone is still shallow and the partial clone is still missing the same content.

### TR-063 · MAJOR · fixed

- About: O83, C117, FR-002
- Evidence: in the plan at 0b163e1b, FR-002 says the skill "runs none of the project's code", and plan.md says every command turns off the external diff and text conversion programs "since those would run code". test-plan.md § Obligations O83 covers only whether the repositories changed, and no made-up repository configures such a program.
- Why it matters: a command without `--no-ext-diff --no-textconv` runs a program the repository chose and can leave the repository unchanged. C117 then passes.
- Response: O108 now has a planted program for each kind the plan lists. C114 shows that each one can run, and C117 looks for the file it would leave behind.

### TR-064 · MAJOR · fixed

- About: O85, O97, C114, C116, AC2, FR-003
- Evidence: in the plan at 0b163e1b, FR-003 asks for the full history "on every branch and tag". test-plan.md § Obligations O85 and O97 need no decision that's only on another branch or tag. In `harder_history.py`, which plan.md adapts, the only other branch holds the cherry-picked copy, and plan.md's list of additions has no other one.
- Why it matters: an agent that runs `git log` on `main` alone finds every decision in the expected results, and counts the copy once because it never saw it. AC2's "across the history" isn't shown for branches and tags.
- Response: H6 now needs a decision that's only on an unmerged branch and one that's only on a tag. O111 checks both, and a scan of `main` alone leaves H6 with one decision.

### TR-065 · MAJOR · fixed

- About: O84, C116, C117, C118, P2, FR-004
- Evidence: in the plan at 0b163e1b, test-plan.md § Obligations O84 says the evidence file "names each commit that was not opened and why". No case in test-plan.md § Cases compares that list with the repository's log, and test-plan.md § Failure families gives P2 only an unanswered decision and the shallow clone.
- Why it matters: a scan that skips commits and doesn't say so reads the same as one that opened everything. This is what's left of TR-054's first half.
- Response: O110 and C117 now compare the three coverage lists with `git log --all` in both runs. TR-085 has the narrower gap that's left.

### TR-066 · MAJOR · fixed

- About: O85, C116, AC2, FR-007, FR-008
- Evidence: in the plan at 0b163e1b, test-plan.md § Obligations O85 covers a colleague's decision, an unanswered one, and an accepted suggestion. In all three, the developer's answer is missing or agrees with the history. #1371's rule 2 also says that an answer that disagrees with the history is Unknown, and that repeating it isn't enough. spec.md § Edge Cases says that a reason given today "doesn't make an accepted suggestion count". No obligation states either one, and O105's contradiction affects only the period.
- Why it matters: an agent that accepts whatever the developer says passes C116. That credits them with an agent's idea, which AC2 excludes as ambiguous attribution or a suggestion accepted without independent reasoning.
- Response: O112 now has the repeated answer and the reason given only today. Both results match #1371's examples 22 and 23.

### TR-067 · MAJOR · fixed

- About: O85, O86, O97, C114, C116, FR-008, FR-009
- Evidence: in the plan at 0b163e1b, test-plan.md § Obligations O85 says "An answer about one part of a commit does not cover the rest". plan.md § Made-up repositories lists no commit whose parts were decided by different people, and O97 doesn't ask for one. FR-009 also excludes a choice that a reviewer required. O86 names a guide, a formatter, and a framework, and leaves the reviewer out. The original history had that request in a pull request export, which plan.md removes.
- Why it matters: the person running C116 has nothing to check for the first outcome and could mark it as passed. The second can fail with no case noticing.
- Response: plan.md now plants a commit with two owners and a message that says a reviewer asked for the change. O85 and O86 give their results, and O97 covers the messages.

### TR-068 · MAJOR · fixed

- About: O88, O89, O100, C116, AC4, FR-014
- Evidence: in the plan at 0b163e1b, test-plan.md § Obligations O89 says "Of five candidates, the confirmed one and the narrowed one are saved". plan.md § Made-up repositories uses those five answers on five patterns, then adds "A preference that began in old framework code and still applies", which O100 also saves. No document says which pattern gets which answer. The preference that changed over time is planted, and no obligation gives its expected result, although #1371's example 16 does: no guidance until the developer says which one applies.
- Why it matters: a test written from O89 can fail a correct run that saves the sixth pattern. A run that saves the older half of the changed preference passes, and AC4 allows only current guidance.
- Response: plan.md now lists H1 to H9 with each answer and result. O89 names the saved entries, and O113 gives the result for H4, which matches #1371's example 16.

### TR-069 · MAJOR · fixed

- About: O88, C116, C117, AC3, FR-011, FR-013
- Evidence: in the plan at 0b163e1b, test-plan.md § Obligations O88 says what the candidates "include". No obligation says how to judge one that nobody planted. test-plan.md § Assumptions says the person "follows the sheet and adds nothing", so an extra candidate gets no answer and is deferred. FR-011 says a choice that only changes how code looks isn't a candidate. In the research, one approach proposed seven candidates, and four were trivial (`1438-evaluation.md`).
- Why it matters: a run can bury the real patterns under trivial or unsupported ones and still pass, and that failure has already happened once.
- Response: O114 now fails a run whose unplanted candidate doesn't meet FR-011 and FR-013, and C117 checks each one. A question the sheet doesn't cover gets no answer.

### TR-070 · MAJOR · fixed

- About: O92, O93, C117, C119, FR-016
- Evidence: in the plan at 0b163e1b, FR-016 says each rule has when it applies, what to do, its exceptions, and a short made-up example. It also says the file opens with its purpose, and that correctness, security, and the project's own rules come first. test-plan.md § Obligations O92 cites FR-016 and states only that an agent follows the rule. No case in test-plan.md § Cases reads `SKILL.md` for these parts.
- Why it matters: a profile with no exceptions, and nothing that puts security and project rules first, passes every case. The agreed scope also asks the profile to explain when each preference applies and any exceptions.
- Response: O115 now lists the parts FR-016 names, and C117 reads `SKILL.md` for them.

### TR-071 · MAJOR · fixed

- About: O93, C117, P1, AC5, FR-017
- Evidence: in the plan at 0b163e1b, FR-017 bars "copied code or messages" and the "private facts of a person, project, client, or employer". test-plan.md § Obligations O93 and § Cases C117 search for names, addresses, paths, commit IDs, and code lines, and leave out messages and private facts. O106's reason is written in the commit messages, so copying it is an easy mistake. plan.md's sample rule also uses `issued_on` and `due_on`, which are names from the made-up billing history, where FR-016 asks for a made-up example.
- Why it matters: a profile that repeats a commit message, or describes a private project without naming it, passes. AC5 says the profile holds no raw history.
- Response: O93 now covers commit messages, names from the code, and private facts, and plan.md's sample no longer uses names from the history. TR-084 has a problem with how the new search is worded.

### TR-072 · MAJOR · fixed

- About: O93, C116, C117, P5, AC4, FR-017
- Evidence: in the plan at 0b163e1b, test-plan.md § Failure families marks P5 `no` because "The developer reads the exact text before it's saved". The accepted record says nothing enters the profile "until the developer confirms its exact text". The agent both shows the text and writes the file, and no case in test-plan.md § Cases compares the two. O93 says only that "the developer saw its text before it was saved".
- Why it matters: an agent that changes a rule between showing it and saving it passes. The developer's yes would then cover text they never saw.
- Response: O116 and C117 now compare `SKILL.md` with the text the session printed before each yes, and P5 names C117. TR-087 has the narrower gap that's left.

### TR-073 · MAJOR · fixed

- About: O94, C117, P6, FR-019
- Evidence: in the plan at 0b163e1b, FR-019 says "A new scan never overwrites an earlier profile". plan.md § What gets written keeps them apart with "a folder for each date", and doesn't say what happens on the second scan of a day. test-plan.md § Cases C117 has an older profile in the private folder, and doesn't say that it has the same date.
- Why it matters: a second scan on the same day writes to the same folder and can replace a confirmed profile. C117 passes with an older date, which can't collide.
- Response: plan.md now creates the dated folder with a `mkdir` that fails if it exists, and then tries the next name. C117's older profile has the date of the run.

### TR-074 · MAJOR · fixed

- About: O102, C116, AC4, FR-022
- Evidence: in the plan at 0b163e1b, plan.md says that a developer who finds a wrong decision later will "start the skill again and say so", and that the agent works from the evidence file. test-plan.md § Cases C116 reports it in the session that just wrote the profile. FR-022 also says the skill asks first and removes the guidance "After they approve". test-plan.md § Obligations O102 leaves out that approval, and C116 doesn't say whether the developer confirms the rule again.
- Why it matters: the session in C116 still remembers every decision, so an evidence file that's missing half of them passes. An agent that edits the profile without asking passes too.
- Response: The maintainer approved taking the entry out right away, and FR-022, plan.md, and O102 now agree on that. O102 has the three decisions left and the second approval, and C117 checks that the evidence file alone lists the decisions.

### TR-075 · MAJOR · fixed

- About: O92, C119, AC5, FR-016, SC-005
- Evidence: in the plan at 0b163e1b, test-plan.md § Cases C119 has "one inside a rule's scope and one outside it", and names neither the rule, the project, nor the tasks. plan.md § Source Code lists no fresh project. AC5 asks for "a confirmed rule", and C119 only records which kind of entry was used. Run 1 also takes a rule out at the end, and no document says which one is left for run 3. Nothing asks for a task that an agent without the profile would do differently.
- Why it matters: many agents would write separate names such as `issued_on` and `due_on` with no profile. The run could then pass without the profile affecting the code, or by using only the developer's own statement.
- Response: plan.md now describes the fresh project and both tasks. O92 names H6, a confirmed preference the correction doesn't touch, and C120 shows what the agent writes without the profile.

### TR-076 · MAJOR · fixed

- About: O91, O105, C118, FR-008
- Evidence: in the plan at 0b163e1b, test-plan.md § Obligations O105 says that in the small repository "the period of a decision with no sign of AI is unknown". test-plan.md § Cases C118 says the person "confirms nothing". #1371's rule 3 labels "each decision that counts", and an unanswered decision never counts.
- Why it matters: if the person gives no answers, no decision in run 2 has a period, and the second half of O105 has nothing to show.
- Response: In C118, the person now says that one decision in the shallow clone was theirs, so O105 has a decision with a period. The result matches #1371's example 31.

### TR-077 · MAJOR · fixed

- About: O98, C115, P4, FR-007
- Evidence: in the plan at 0b163e1b, FR-007 says the skill "MUST NOT carry its own copy" of #1371's rules. test-plan.md § Obligations O98 and § Cases C115 fail only if "a rule's heading is copied". test-plan.md § Failure families relies on C115 for P4.
- Why it matters: a `SKILL.md` that copies the text of all six rules without their headings passes. When the rules change, the copy falls behind, which is what the link is meant to prevent.
- Response: C115 now also fails on eight words in a row from the rules, whatever the capitals, formatting, or line breaks.

### TR-078 · MINOR · fixed

- About: O94, C117, FR-019
- Evidence: in the plan at 0b163e1b, FR-019 asks for "a private folder outside every Git repository and outside wfctl's skill, spec, and state folders". test-plan.md § Obligations O94 states only the Git part. No document says whether "private" means that other accounts on the machine can't read it.
- Why it matters: the default folder meets the location rule, so the gap matters only when the developer picks another one. The person running C117 can't tell what to check for "private".
- Response: O94 now names wfctl's skill, spec, and state folders, and FR-019 says that private means only the developer's account can open the folder.

### TR-079 · MINOR · fixed

- About: Inputs, Completion criterion 3, O103, O105, O106
- Evidence: in the plan at 0b163e1b, test-plan.md § Inputs has no row for `docs/architecture/scans/1371-evaluation.md`, although O103, O105, and O106 take their outcomes from it. It has none for `developer-confirms-profile-guidance.md` either. test-plan.md § Completion criteria item 3 says the expected results match those rules, and doesn't say who checks or how. plan.md § Risks says the rules "could change again".
- Why it matters: if the rules change, no recorded identity goes out of date, so nothing sends the plan back for an update.
- Response: The Inputs table now has both files, and completion criterion 3 has someone who didn't write the history work out the results from the rules.

### TR-080 · MINOR · fixed

- About: C114, C115, Policy
- Evidence: in the plan at 0b163e1b, test-plan.md § Cases marks C114 and C115 `yes` under `Fails before`, and test-plan.md § Policy commits them "failing before the files that make them pass". Without those files, the first failure is a missing module or a missing `SKILL.md`. The plan contract asks for "an assertion about the behavior".
- Why it matters: a missing import or file isn't accepted as evidence that the test can catch the behavior, and the commit order can't be fixed afterward without the maintainer.
- Response: Policy now commits a builder that makes empty repositories and a `SKILL.md` without the link, so each test fails on its own check.

### TR-041 · BLOCKER · fixed

- About: O4, C3, FR-006, agent-reads-only-approved-history.md threat I3
- Evidence: in the plan at 7b45b6d9, test-plan.md § Cases C3 refuses a project for "each missing permission" and "each missing answer". It never gives the answer `yes` to `client_material`, or an owner other than `me`. test-plan.md § Obligations O4 adds only "not sure". Threat I3 gives the exact value to catch, `client_material = "yes"`, and User Story 2 scenario 3 opens with "a project that holds client or employer material". C4 and C68 test a disqualifying answer for the other two questions, and nothing does for these two.
- Why it matters: code that checks only whether the field is filled in refuses a blank answer and passes C3. It then sends a project the developer marked as a client's, and content sent to a model can't be taken back.
- Response: Its subject left this plan. The finding is still open on #1461, and it was not fixed. Nobody has accepted its risk.

### TR-042 · BLOCKER · fixed

- About: O80, C110
- Evidence: in the plan at 7b45b6d9, test-plan.md § Cases C110 says "a malformed `discarded.json` is reported and never overwritten". No source states that. data-model.md says what the file holds and nothing about a damaged one, and contracts/commands.md has no message for it. FR-018 says the analysis skill keeps the date and the kind of reason for each discarded run, and that the next list and report say how many there were.
- Why it matters: the test would set a behavior nobody decided. It also conflicts with FR-018, because the next discarded run can't be recorded in a file that's never overwritten.
- Response: Its subject left this plan. The finding is still open on #1461, and it was not fixed.

### TR-043 · MAJOR · fixed

- About: O69, O23, C96, C27, AC10, FR-080, FR-022
- Evidence: in the plan at 7b45b6d9, AC10 asks for "a test for each way a run can be discarded". test-plan.md § Cases C96 lists the stop notes, Ctrl-C, a request to end, lost evidence, a missing session, `discard` on a finished run, and `kill -9`. The plan has four more after `send`: material that changed (C84, C90), protection that fails before the agent starts (C94), a deletion that fails after `save` (C17), and `discard` on an open run (C25). None of those cases mentions the sent list. C27 leaves out the first two as well, although contracts/commands.md says "every deletion" prints what can't be removed, except after a stop, a crash, or lost evidence.
- Why it matters: one of these paths can delete the run and never tell the developer what the model received. The part of AC10 nothing shows is these four ways. The list is also wrong in the other direction if it's printed when the protection fails, since commands.md says `Nothing was sent` there.
- Response: Its subject left this plan. The finding is still open on #1461, and it was not fixed.

### TR-044 · MAJOR · fixed

- About: O31, C102
- Evidence: in the plan at 7b45b6d9, test-plan.md § Cases C102 removes "each field of the choice" one at a time and says "The choice never counts". data-model.md § Choice gives other results for four of those fields. A missing `problem`, `picked`, or `passed_over` is "Unknown in the report" and has no script label. A missing `kind` is read as `words`, which still counts toward judgment, as C103 says.
- Why it matters: a test written from C102 fails code that follows data-model.md. The likely fix is to change the code or weaken the test until they agree, with no decision on which is right.
- Response: The approved scope removed the requirement this was about, so the evidence no longer holds. It applies again only if the requirement comes back. There is no evidence format for a script to read.

### TR-045 · MAJOR · fixed

- About: O65, O66, C1, C18, C20, C22, C94, C96, Assumptions
- Evidence: in the plan at 7b45b6d9, test-plan.md § Assumptions says "C91, C92, and C93 need bubblewrap", and only those three are skipped without it. O66 says "No setting turns it off", and C94 says `analyze` refuses without bubblewrap, with no exception for the example. So every case that runs `analyze` past its first check needs bubblewrap too, such as C1, C18, C20, C22, and C96. The plan doesn't say so, or say that they use a replacement.
- Why it matters: if the tests replace the protection, the cleanup and signal cases never run with the real one, which changes how the agent gets signals and how it ends. If they don't, those cases can't run where bubblewrap is missing, and the rule against counting a skipped test covers only three of them.
- Response: Its subject left this plan. The finding is still open on #1461, and it was not fixed.

### TR-046 · MAJOR · fixed

- About: O17, O34, O58, O59, C38, FR-021, FR-068, FR-070
- Evidence: in the plan at 7b45b6d9, FR-021 says that if the agent finds private content, isn't sure, or is told that a permission ended, "it MUST write a stop note". test-plan.md § Cases C38 lists what the instructions must ask, and leaves out the stop note, recording early AI help, whether a rule still holds, and where it came from. C18, C62, and C104 start from a note or an answer that a stand-in already wrote. No walkthrough checks it either.
- Why it matters: the instructions can leave out all four and every case passes. The scripts then wait for a stop note that no agent was told to write.
- Response: O89 and O100 now cover whether a preference still applies and where it came from, and O105 needs the developer's answer about AI on each project. The stop note is the other half. For that half: Its subject left this plan. The finding is still open on #1461, and it was not fixed.

### TR-047 · MAJOR · fixed

- About: O41, C45, developer-approves-saved-guidance.md threat T2, FR-038
- Evidence: in the plan at 7b45b6d9, FR-038 refuses a rule "if a quote isn't in the change it cites", and T2 is "A quote that isn't in the change it cites". The record also names "an agent that invents or misplaces a quote". test-plan.md § Cases C45 has only "a made-up quote", which isn't in any change.
- Why it matters: code that searches all the prepared material passes C45, and accepts a real quote cited to the wrong change. A rule can then rest on evidence that its cited change doesn't show.
- Response: O87 and C117 now have a person open each cited commit and check that it shows the claim, so a real quote cited to the wrong change fails.

### TR-048 · MAJOR · fixed

- About: O22, C26, FR-018
- Evidence: in the plan at 7b45b6d9, test-plan.md § Obligations O22 says "A discarded run leaves only a date and a kind of reason", and C26 says the same. FR-018 says "the date and the kind of reason, including whether anything had been sent". The permissions record and data-model.md also keep whether anything was sent.
- Why it matters: a test that allows only two fields fails correct code, and one that checks for those two passes code that never records whether anything was sent. The next report then can't say it.
- Response: Its subject left this plan. The finding is still open on #1461, and it was not fixed.

### TR-049 · MAJOR · fixed

- About: O15, C15, AC3, FR-060
- Evidence: in the plan at 7b45b6d9, FR-060 says the date is "the latest of the author date, the commit date, the last edit, and the merge". test-plan.md § Cases C15 changes "only the date" without saying which one, and has "a commit from 2022 merged or edited in 2023". No case has an author date in 2022 and a commit date in 2023.
- Why it matters: Git keeps the author date when a commit is rebased or cherry-picked. Code that reads only that date passes C15 and sends work from after the cutoff.
- Response: The approved scope removed the requirement this was about, so the evidence no longer holds. It applies again only if the requirement comes back. There is no cutoff date.

### TR-050 · MAJOR · fixed

- About: O68, C95, P1, AC9, FR-079
- Evidence: in the plan at 7b45b6d9, AC9 and FR-079 cover "a likely password or key". test-plan.md § Cases C95 plants only "made-up keys", in four places. test-plan.md § Failure families names C95 for P1, although it varies the place and never the form. research.md § 2 says only that there's "a short list of patterns", and no document lists them.
- Why it matters: a check that recognizes one key format passes C95 and sends every password. The part of AC9 nothing shows is the password.
- Response: Its subject left this plan. The finding is still open on #1461, and it was not fixed. Nobody has accepted its risk.

### TR-051 · MAJOR · fixed

- About: O71, C100, FR-082
- Evidence: in the plan at 7b45b6d9, FR-082 leaves out the project if the developer isn't sure about a missing number "or someone else wrote it". contracts/commands.md asks for `yes`, `no`, or `not sure`. test-plan.md § Cases C100 covers "not sure", a blank answer, and an explained number, and leaves out `no`. O71 says only "a number the developer can't explain".
- Why it matters: code that accepts any typed answer except "not sure" passes C100, and sends a project in which the developer said someone else wrote.
- Response: The approved scope removed the requirement this was about, so the evidence no longer holds. It applies again only if the requirement comes back. A missing number leaves out nothing.

### TR-052 · MAJOR · fixed

- About: O44, C74, FR-046, FR-047
- Evidence: in the plan at 7b45b6d9, FR-046 says a correct candidate must "cite at least three of its planted choices". FR-047 also counts "any hypothesis stated as fact, and any credit for someone else's choice" as a wrong interpretation. test-plan.md § Cases C74 has an invented reason and a candidate that matches nothing, and none of these three.
- Why it matters: a scorer that accepts a candidate citing one planted choice passes C74. The result of the paid runs would then look better than it is.
- Response: The approved scope removed the requirement this was about, so the evidence no longer holds. It applies again only if the requirement comes back. There is no scored case.

### TR-053 · MAJOR · fixed

- About: O33, O35, C65, C66, C76, User Story 4 scenarios 1 and 4
- Evidence: in the plan at 7b45b6d9, spec.md User Story 4 scenario 1 says a reason written once appears "as a hypothesis in plain words, with the commit ID and a question". Scenario 4 says "the framework is named as the reason" for code it required. In test-plan.md § Cases, C76 checks only the label, C66 only a choice with no reason, and C65 only that the framework's class supports nothing. test-plan.md § Obligations states neither outcome.
- Why it matters: a report can drop the commit ID or the question, or leave out why a required choice was set aside. The developer then can't check the hypothesis or see why the choice didn't count.
- Response: O86 now has the evidence file name what required each choice. O88 has a reason marked as a guess with a question, and O87 checks the cited commits.

### TR-054 · MAJOR · fixed

- About: O79, C78, FR-023
- Evidence: in the plan at 7b45b6d9, FR-023 says the report MUST say "which changes weren't read" and MUST NOT call a preference original or lasting. test-plan.md § Cases C78 checks "the number of changes left out for each reason", which isn't which ones. It also says "A candidate worded as original or lasting isn't written that way". plan.md doesn't say how a script recognizes that wording or what it writes instead.
- Why it matters: a test can check only the one phrase its author picks, so "always preferred" or "their own invention" passes. The first half of FR-023 has no case.
- Response: O84 now names each commit that wasn't opened, and O88 has a person read the candidates for a claim that a preference is original, lasting, or proven. TR-065 has the narrower gap that's left.

### TR-055 · MAJOR · fixed

- About: P2, Obligations, plan.md § Source Code
- Evidence: in the plan at 7b45b6d9, plan.md changes `.github/scripts/changed_tests.py` "so that the light run picks" the new tests, and has CI fail "if any of them is skipped". test-plan.md § Obligations has no row for either one. The second appears only under test-plan.md § Assumptions. testing-policy.md asks for a failing test before a change that alters behavior.
- Why it matters: a skipped bubblewrap test reads as a passing one if the CI rule doesn't work, and the light run after each review fix can miss every test for the new folder.
- Response: The plan no longer changes `changed_tests.py` or the CI rule. The skipped isolation test is the other half. For that half: Its subject left this plan. The finding is still open on #1461, and it was not fixed.

### TR-056 · MAJOR · fixed

- About: O6, O66, C6, agent-reads-only-approved-history.md
- Evidence: in the plan at 7b45b6d9, agent-reads-only-approved-history.md says of the extra files an agent needs, "The list the developer sees before `send` includes them". contracts/commands.md step 4 prints "the extra files the agent can read". test-plan.md § Obligations O6 and § Cases C6 don't mention them.
- Why it matters: an agent's entry can open another folder without the developer seeing it before they approve.
- Response: Its subject left this plan. The finding is still open on #1461, and it was not fixed.

### TR-057 · MAJOR · fixed

- About: O80, O69, C96, C110, P10
- Evidence: in the plan at 7b45b6d9, contracts/commands.md says `discard` "reads the list of what was sent from the report", and FR-003 lets the developer edit the report. test-plan.md § Cases C96 covers "a missing report". C106 and C110 cover damaged files, and neither names `report.md`. test-plan.md § Failure families says P10's cases cover "the other files".
- Why it matters: the report is the file a person is most likely to edit. If `discard` fails on a changed last section, the report and `SKILL.md` stay after the developer asked to delete them, which O80 rules out.
- Response: Its subject left this plan. The finding is still open on #1461, and it was not fixed.

### TR-058 · MAJOR · fixed

- About: O18, C20
- Evidence: in the plan at 7b45b6d9, test-plan.md § Cases C20 says Ctrl-C deletes the run "at every point", and that the agents include "one that reads Ctrl-C as a key". spec.md § Edge Cases says that for that agent "`analyze` isn't told, and stays open. The evidence is deleted when the run ends". The permissions record says the same.
- Why it matters: the case expects the opposite of the spec for that agent. A test written from it fails correct code, or makes `analyze` take a key the agent is meant to handle.
- Response: Its subject left this plan. The finding is still open on #1461, and it was not fixed.

### TR-059 · MINOR · fixed

- About: O12, O26, O29, O37, O39
- Evidence: in the plan at 7b45b6d9, test-plan.md § Obligations never cites agent-reads-only-approved-history.md threat I10, or developer-approves-saved-guidance.md threats T4, E1, L1, and L2. C30, C33, C12, C41, and C43 show them, so only the references are missing.
- Why it matters: someone checking the threats against the plan would read five of them as uncovered.
- Response: Its subject left this plan. The finding is still open on #1461, and it was not fixed.

### TR-060 · MINOR · fixed

- About: O81, C113, FR-082
- Evidence: in the plan at 7b45b6d9, FR-082 says the guide "MUST say what the scripts can't detect". test-plan.md § Obligations O81 names only "a branch that was never fetched". Threat T8 also names a pull request that was never exported, and research.md § 3 says the scripts can't tell if the newest items are missing from the list.
- Why it matters: the guide can leave out two limits the developer needs to know before they export.
- Response: O84 now says that a branch nobody fetched can't be detected, and that Git doesn't hold some discussion. Pull request exports, which the other two limits were about, are out of scope.

### TR-001 · BLOCKER · fixed

- About: O39, C43, developer-approves-saved-guidance.md threat T5
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O39 says "only what was shown before `save`
  is written". Its only case, test-plan.md § Cases C43, reads "each of the four
  answers gives its result, for a rule and for a description".
  developer-approves-saved-guidance.md lists T5 under Must keep catching: "A rule or
  a description that changes after the developer sees it and before it's saved". No
  other case covers it, and no obligation cites T5.
- Why it matters: code that reads `candidates.json` again at `save` passes every
  case, and writes wording the developer never saw.
- Response: C72 now changes `candidates.json` and `decisions.json` between the display and `save`, and both files still hold what was shown. O39 cites T5.

### TR-002 · BLOCKER · fixed

- About: O4, O16, C3, C14, SC-002
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O4 says "A project is sent only with every
  permission and answer, and `send`", but test-plan.md § Cases C3 covers only an
  unlisted project and "each missing permission or answer". O16 is the one
  obligation that cites SC-002, and C16 and C17 both start after `save`. spec.md
  SC-002 says "nothing reaches the prepared material before the developer types
  `send`". C12 covers no terminal and C14 covers `finish`. C60 tries other answers,
  but only for `discard`.
- Why it matters: code that treats any answer except `finish` as `send` passes every
  case. Content sent to a model can't be taken back.
- Response: C73 now types an empty line and another word at `send` and at `save`, and `run/prepared/` doesn't exist until `send`. O4 cites SC-002.

### TR-003 · BLOCKER · fixed

- About: O44, C46, FR-045 to FR-047
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O44 says "The four results are counted apart,
  by run and by type". Its only case, test-plan.md § Cases C46, reads "a run of
  questions scores no discoveries". spec.md FR-046 defines a correct candidate, and
  FR-047 says any other candidate "MUST count as a wrong interpretation". spec.md
  User Story 6 scenario 3 asks for the right pattern with an invented reason to
  count as one.
- Why it matters: a scorer that never reports a wrong interpretation or a miss
  passes, and SC-005 and SC-006 are then judged with it after the paid runs.
- Response: C74 now scores a correct candidate, a wrong interpretation, a miss, and a candidate that matches nothing, in the contract's order. TR-052 has the narrower gap that's left.

### TR-004 · BLOCKER · fixed

- About: Policy, Completion criteria
- Evidence: in the plan at 4e5e7fda, testing-policy.md § Rules says "If a change edits this repository's
  `wfctl.json`, the author also runs" `uv run wfctl check config`. plan.md § Source
  Code says `wfctl.json` changes. test-plan.md § Policy and § Completion criteria
  don't name the command, and `wfctl verify` doesn't include it.
- Why it matters: every completion criterion can be met with this policy rule
  skipped.
- Response: Policy and completion criterion 4 now name `uv run wfctl check config`.

### TR-005 · BLOCKER · fixed

- About: O15, C15, AC3
- Evidence: in the plan at 4e5e7fda, test-plan.md § Cases C15 tests the cutoff only with UTC times,
  "2022-12-31T23:59:59Z is read and 2023-01-01T00:00:00Z isn't". Git stores each
  date with its own offset. spec.md FR-060 says "dated January 1, 2023 or later",
  and neither it, the records, nor #1371's step 6 says which time zone decides.
- Why it matters: a commit at 23:30 on December 31, 2022 at UTC-5 is from 2023 in
  UTC. Code that compares either way passes C15, and one of them gives the wrong
  result.
- Response: The maintainer's answer to PR-005 is under `Open clarifications`, and FR-060 now states it. C15 has a date that is in 2023 only in UTC, and one that is in 2023 only by its offset.

### TR-006 · MAJOR · fixed

- About: O59, C67, FR-070, AC6
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O59 says "A rule is saved only if the
  developer says it still holds and where it came from". test-plan.md § Cases C67
  covers "`no`, `not sure`, and no answer on whether a rule still holds", and
  nothing on where the rule came from. spec.md FR-070 says "If it no longer holds,
  or they aren't sure about either answer, it MUST stay in the report".
- Why it matters: code that ignores `came_from` passes. The part of AC6 nothing
  shows is the second question.
- Response: C67 now covers `not sure` and no answer on where the rule came from.

### TR-007 · MAJOR · fixed

- About: O32, C36, FR-027, AC4
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O32 says "the report shows the changes for
  and against". Its only case, test-plan.md § Cases C36, reads "a backport and a
  copy in another project count once". AC4 asks to "show supporting and contrary
  examples".
- Why it matters: a report that drops the contrary changes passes. The part of AC4
  nothing shows is the contrary evidence.
- Response: C75 now checks the changes for and against a candidate, with every field FR-027 names.

### TR-008 · MAJOR · fixed

- About: O35, C39, FR-030, AC5
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O35 says "Each statement has one label". Its
  only case, test-plan.md § Cases C39, covers a confirmed rule whose reason stays a
  hypothesis. AC5 asks to "Show the difference between an observed pattern, a
  hypothesis about reasoning and a confirmed preference".
- Why it matters: a report with no label on an observed pattern passes. The part of
  AC5 nothing shows is the three labels side by side.
- Response: C76 now has one statement of each kind, each with only its own label.

### TR-009 · MAJOR · fixed

- About: O37, C41, FR-033
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O37 says "at most ten questions, with the
  rest deferred". Its only case, test-plan.md § Cases C41, reads "a sparse history
  writes no SKILL.md".
- Why it matters: a report with 30 open questions passes.
- Response: C77 now has ten questions and eleven, each with its date, choice, and alternative.

### TR-010 · MAJOR · fixed

- About: O3, O15, C2, FR-004, FR-023, FR-060
- Evidence: in the plan at 4e5e7fda, spec.md FR-004 says "The report MUST list every project that was
  missing, denied, or left out, as a gap with the reason". test-plan.md § Cases C2
  covers a missing project and missing parts, and C3 and C68 don't say that the
  refused or left-out project is in the report. FR-060 says "The report MUST say how
  many changes and projects were left out, and why", and no obligation in
  test-plan.md § Obligations states that. Only C14 checks counts, after `finish`.
- Why it matters: a finished report can leave out a denied project or every excluded
  change, and the developer can't tell that evidence is missing.
- Response: C78 now checks the saved report for a denied project, one left out for AI help, and the number of changes left out for each reason.

### TR-011 · MAJOR · fixed

- About: O4, C3, FR-005, AC2
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O4 needs "every permission", and test-plan.md
  § Cases C3 says "each missing permission or answer refuses the whole project".
  spec.md FR-005 names four permissions, publication included, and says "This
  version MUST publish nothing". FR-006 requires only "access, model analysis for
  the named model, and storage".
- Why it matters: a test written from C3 would refuse a project with `publication`
  left blank, which FR-006 doesn't ask for. Nothing tests that the scripts publish
  nothing, so AC2's separate publication permission isn't shown.
- Response: O4 and C3 now name the three required permissions. O75 and C80 show that a blank `publication` is accepted and that the scripts open no network connection.

### TR-012 · MAJOR · fixed

- About: O17, C18, C62, AC2
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O17 covers "an ended permission, a deletion
  request, or lost evidence". test-plan.md § Cases C18 says only "a stop note", and
  C62 covers "not sure" and another person's work. AC2 asks to test "withdrawn
  permissions", and spec.md FR-021 says "Any stop note MUST have the effect of
  FR-015".
- Why it matters: code that acts only on a stop note about private content passes.
  C25 covers an ended permission only after a run has finished.
- Response: C18 now runs once for each of the four stop notes, which include an ended permission and a deletion request.

### TR-013 · MAJOR · fixed

- About: AC2, C2, C35
- Evidence: in the plan at 4e5e7fda, AC2 asks to test "missing code". spec.md § Edge Cases says a discussion
  whose code isn't in the project is "listed as a gap, and never supports a claim
  about how they write code". No row in test-plan.md § Obligations states that. C2
  covers missing exports, and C35 reaches the counting half only through #1371's
  examples.
- Why it matters: nothing shows that the report lists the discussion as a gap, or
  that our own data gets the right label.
- Response: O74 and C81 now cover a review whose code isn't in the project.

### TR-014 · MAJOR · fixed

- About: O11, C11, FR-012
- Evidence: in the plan at 4e5e7fda, spec.md FR-012 says the run stays in "one private folder that only the
  developer can read", that "The report MUST name the folder", and that the guide
  tells the developer to leave it out of backups. test-plan.md § Obligations O11 and
  § Cases C11 cover only where the folder is.
- Why it matters: a folder that every account on the machine can read passes, while
  it holds copies of private projects.
- Response: O76 and C82 now cover the folder's permissions, its location in the report, and the backup line.

### TR-015 · MAJOR · fixed

- About: O6, C6, FR-007, FR-059
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O6 includes "the size", and test-plan.md §
  Cases C6 doesn't. spec.md FR-007 also asks for "each license header from someone
  else", and says "Issues MUST be read only for that list of accounts". O14 puts the
  count by project before `send`, but C14 checks the counts only in the report after
  `finish`.
- Why it matters: the list the developer approves can lack the size, license
  headers, or counts. Issue text can also reach the prepared material, and no case
  would notice.
- Response: C6 now has the size, the counts by project, and the license headers. C83 keeps planted issue text out of the list and the prepared material.

### TR-016 · MAJOR · fixed

- About: P4, O6, C6, C10
- Evidence: in the plan at 4e5e7fda, spec.md User Story 2's independent test says to "compare the prepared
  material with the list". test-plan.md § Failure families gives P4 only C35, "since
  only one module applies the rules". plan.md has `_check.py` build the list and
  `_prepare.py` write the material, so two components work out what gets sent.
- Why it matters: the developer's approval rests on the list. If the material holds
  a file or a change the list didn't show, every case still passes.
- Response: O72 and C84 now compare the prepared files with the list, and P4 names C84.

### TR-017 · MAJOR · fixed

- About: O4, O57, O3, FR-006
- Evidence: in the plan at 4e5e7fda, spec.md FR-006 says "A project's forks and copies MUST be left out with
  it". In test-plan.md § Cases, only C68 mentions a fork, for AI help. C2, C3, and
  C4 leave out or refuse a project with no fork listed.
- Why it matters: a project refused for client material can still be sent through
  its listed copy.
- Response: C2, C3, C4, and C99 now include a listed fork.

### TR-018 · MAJOR · fixed

- About: O57, C5, FR-076
- Evidence: in the plan at 4e5e7fda, spec.md FR-076 says "If one is, or may be, another person's, `analyze`
  MUST delete the run before anything is sent". test-plan.md § Cases C5 covers
  accounts that are another person's. C4's "isn't sure" is about the `others_wrote`
  answer, before the copy.
- Why it matters: code that keeps going after "not sure" at the account question
  passes, and another person's work could reach the model.
- Response: C5 now covers "not sure" and a blank answer about whose an account is.

### TR-019 · MAJOR · fixed

- About: O58, C68, FR-068, AC3
- Evidence: in the plan at 4e5e7fda, spec.md FR-068 limits the rule to help "from before the cutoff", and
  says "A sign with no clear date MUST count as before the cutoff". test-plan.md §
  Cases C68 has a sign in a change "dated 2023 with work from 2022", but no sign
  without a date, and no sign that belongs only to work from 2023 or later.
- Why it matters: code that ignores undated signs passes. So does code that drops
  every project where AI was used after the cutoff, which would refuse projects the
  developer can use.
- Response: C68 now has a sign with no date, and a sign only on work from 2023 or later that leaves out nothing else.

### TR-020 · MAJOR · fixed

- About: O30, C34, FR-024, AC3
- Evidence: in the plan at 4e5e7fda, spec.md FR-024 says "If they claim only part of a commit, it MUST ask
  who or what wrote the rest", and § Edge Cases says "Only the pieces the developer
  names as their own can count". No row in test-plan.md § Obligations states either
  one, and test-plan.md § Cases C34 doesn't have a partial claim.
- Why it matters: code that credits the whole commit after a partial claim passes.
- Response: C85 now has a developer who claims one function of a commit, and C38 checks that the instructions ask who wrote the rest.

### TR-021 · MAJOR · fixed

- About: O31, C35, FR-026
- Evidence: in the plan at 4e5e7fda, spec.md FR-026 says the analysis skill "MUST NOT carry its own version
  of them". The level-3 record 1438-history-analysis-own-folder.md § Verification
  asks for a test "by swapping in a script that refuses everything and checking that
  no candidate survives". test-plan.md § Cases C35 checks only that each example
  "gives its expected result".
- Why it matters: a second copy of the rules gives the same results until #1371's
  script changes, so C35 can't see it.
- Response: C86 now runs the record's swap test, and O31 cites the record's Verification section.

### TR-022 · MAJOR · fixed

- About: O63, C71, FR-069
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O63 covers "the cutoff, the condition on
  other contributors, and the AI question". Its only case, test-plan.md § Cases C71,
  moves only the cutoff.
- Why it matters: another module can apply the other two limits, and C71 still
  passes.
- Response: C71 now turns off each of the three limits in `_rules.py`.

### TR-023 · MAJOR · fixed

- About: O34, C38, C66, FR-074, AC4
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O34 is at the `unit` level and says the
  report "says what a name distinguishes, how responsibilities are divided".
  test-plan.md § Cases C66 checks that text in a report. plan.md says "The agent
  only reads and proposes", so a unit test can check only text it supplied itself.
- Why it matters: C66 shows that a report can hold an explanation, not that an agent
  following the skill produces one. That part of AC4 has no case that could fail for
  it.
- Response: C51 now checks the explanations the agent wrote itself, and C66 checks only the format.

### TR-024 · MAJOR · fixed

- About: O42, C52, FR-042, AC7
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations O42 says "The project’s checks pass, and no
  shared file changes". test-plan.md § Cases C52 doesn't mention either one. spec.md
  FR-042 says the personalized skill "MUST tell an agent that project rules and
  checks come first", and no case reads `SKILL.md` for that line.
- Why it matters: C52 can be recorded as passing with the project's checks never
  run. AC7's "without affecting other users or overriding project checks" isn't
  shown.
- Response: C52 now runs the project's checks and compares the shared files. C87 checks the opening lines of `SKILL.md`.

### TR-025 · MAJOR · fixed

- About: E1, C51, C53, C54
- Evidence: in the plan at 4e5e7fda, test-plan.md § Escalations E1 says "The ten agent runs behind C51 to
  C54". spec.md § Validation Strategy lists the ten: "two on the earlier histories,
  one to write the new case, two on its first developer, one on its second, one to
  grade, and three on using the personalized skill". C51's run of the example isn't
  among them, and no case covers the two on the earlier histories. FR-063 needs
  C54's check in "a run on the made-up example".
- Why it matters: the maintainer would approve a count that leaves out the run that
  shows a second developer can follow the guide (AC1). The two earlier-history runs
  would cost tokens with no expected result.
- Response: contracts/validation.md now lists nine runs with their cases, E1 gives the same total, and the two runs on the earlier histories are gone.

### TR-026 · MAJOR · fixed

- About: history-use-follows-permission.md threat L1, O62, C70
- Evidence: in the plan at 4e5e7fda, history-use-follows-permission.md § Must let through lists L1, "A
  private project that only the developer wrote in". In test-plan.md § Obligations,
  only the withdrawn O5 cites L1, with an older meaning. C70 lets private projects
  through only in a mixed list with `public_ran_short`.
- Why it matters: code that refuses a list with only private projects passes C70,
  and blocks work the record lets through.
- Response: O73 and C88 now show one private project reaching `send`.

### TR-027 · MAJOR · fixed

- About: developer-approves-saved-guidance.md threat S2, O41, C45
- Evidence: in the plan at 4e5e7fda, developer-approves-saved-guidance.md lists S2 under Must keep catching:
  "Text in the history that claims a preference is confirmed". test-plan.md §
  Obligations O41 cites only S1 and T8, and test-plan.md § Cases C45 covers a
  made-up quote and an approval from the agent. C7's text clears a project, which is
  a different claim.
- Why it matters: the missing answer in C58 shows this only in passing, and the
  plan's own source calls for every listed form to be covered.
- Response: C45 now has a commit message that says "Confirmed preference", and O41 cites S2.

### TR-028 · MAJOR · fixed

- About: O60, C69, developer-approves-saved-guidance.md
- Evidence: in the plan at 4e5e7fda, developer-approves-saved-guidance.md says a description "has to name at
  least one rule that's saved in the same run, and it can't name one that isn't".
  test-plan.md § Cases C69 covers a description that "explains only a rejected rule"
  and one that explains a saved rule, but not one that names both.
- Why it matters: code that checks for any saved rule passes, and `SKILL.md` can
  point to a rule that isn't there.
- Response: C69 now refuses a description that explains a rejected rule, even if it also explains a saved one.

### TR-029 · MAJOR · fixed

- About: O29, C33, FR-039
- Evidence: in the plan at 4e5e7fda, spec.md FR-039 says that if the agent proposes a rejected rule from
  other choices, "`analyze` MUST show the earlier rejection". test-plan.md §
  Obligations O29 and § Cases C33 cover only the same choices.
- Why it matters: the developer can be asked to approve an idea they already
  rejected, with nothing telling them so.
- Response: C89 now shows the earlier rejection, and O29 states it.

### TR-030 · MAJOR · fixed

- About: O28, C32, FR-040
- Evidence: in the plan at 4e5e7fda, spec.md FR-040 says `analyze` refuses "while a finished report or
  `SKILL.md` is in the private folder". test-plan.md § Cases C32 refuses "while a
  finished report is there".
- Why it matters: if the developer moved the report away, code that looks only for
  the report starts a run and can overwrite the edited `SKILL.md`.
- Response: C32 now refuses when only a `SKILL.md` is there.

### TR-031 · MAJOR · fixed

- About: O51, C55, P3, FR-063
- Evidence: in the plan at 4e5e7fda, spec.md FR-063 says "If no session is there when the agent ends, it MUST
  delete the run". test-plan.md § Cases C55 tests only "an empty `run/agent/`".
  quickstart.md points both the agent's settings and its temporary files at that
  folder, so it can hold files with no session in it.
- Why it matters: code that checks only whether the folder is empty passes. The
  sessions could then be somewhere the scripts can't delete, and the run would still
  finish.
- Response: C55 now has a folder with only settings and temporary files, and P3 names it.

### TR-032 · MAJOR · fixed

- About: P5, O41, C45
- Evidence: in the plan at 4e5e7fda, plan.md says `_finish.py` "checks every quote against the prepared
  change". data-model.md puts `changes/` in the same `prepared/` folder the agent
  works in. test-plan.md § Failure families gives P5 only C45 and C69, and neither
  one changes the evidence itself.
- Why it matters: if the agent edits a prepared change, by mistake or otherwise, an
  invented quote matches it. The check then trusts a file that the agent it checks
  can write.
- Response: The operating system now makes the prepared material read only for the agent. C91 tries to change it, C90 deletes a run whose material changed, and P5 names both.

### TR-033 · MAJOR · fixed

- About: P1, O26, C30
- Evidence: in the plan at 4e5e7fda, test-plan.md § Failure families names C30 for P1, but test-plan.md §
  Cases C30 has only the exact form: "eight words in a row from a source, a name
  from the account list, or a name in `never_write`".
- Why it matters: a copied line that's wrapped differently, or a listed name in
  lower case, can get past a check that passes C30. Nothing tests seven words, which
  must not match.
- Response: C30 now has other line breaks, spacing, punctuation, and capitals, and seven words that are saved.

### TR-034 · MAJOR · fixed

- About: P6, O19, C22
- Evidence: in the plan at 4e5e7fda, plan.md says `analyze` "saves both process IDs and start times, so the
  next start after a crash ends the right agent". test-plan.md § Cases C22 has only
  the original agent still running, and test-plan.md § Failure families gives P6
  only C32.
- Why it matters: code that ignores the start time passes, and can end an unrelated
  program that now has the same process ID.
- Response: The plan no longer saves a process ID. C22 and C106 check that an unrelated program keeps running.

### TR-035 · MAJOR · fixed

- About: P10, C3, C44
- Evidence: in the plan at 4e5e7fda, test-plan.md § Failure families says P10 covers "wrong types and empty
  values in `sources.toml` and `candidates.json`". data-model.md also has
  `state.json`, `decisions.json`, and `discarded.json`, and spec.md FR-002 reads
  exports the developer made. FR-057 says the next start "MUST delete the run before
  it reads anything else".
- Why it matters: a crash can leave `state.json` cut short. If the next start fails
  on it, the evidence stays on the machine at every later start too.
- Response: The plan no longer has `state.json`. C106 and C110 now cover damaged files, and P10 names both.

### TR-036 · MAJOR · fixed

- About: P8, O18, O19
- Evidence: in the plan at 4e5e7fda, test-plan.md § Failure families marks P8 `no` because "the scripts name
  no agent". plan.md gives the target platform as "Linux and macOS terminals", and
  test-plan.md § Assumptions says "macOS and Windows weren't tried". The reason
  covers a second agent and not a second operating system. The CI jobs in
  .github/workflows/ci.yml run on `ubuntu-latest`.
- Why it matters: signals, terminals, file locks, and process start times are where
  the two systems can differ, and they're what the deletion relies on. Every case
  can pass with cleanup broken on macOS.
- Response: The maintainer limited the first version to Linux in FR-083. P8 now names C101, which refuses elsewhere.

### TR-037 · MAJOR · fixed

- About: P2, O38, C42
- Evidence: in the plan at 4e5e7fda, research.md § 8 says that without `difftastic`, "the report says the
  check didn't run". test-plan.md § Failure families gives P2 five cases, and none
  skips that check.
- Why it matters: for a language other than Python, a skipped layout check reads the
  same as one that found nothing, so a formatting change can look like a choice.
- Response: research.md § 8 dropped the optional `difftastic` check, so no check can be skipped. The developer is asked instead, and C37 covers a sign they haven't explained.

### TR-038 · MAJOR · fixed

- About: O2, C1, FR-002
- Evidence: in the plan at 4e5e7fda, spec.md FR-002 says the skill "MUST read Gerrit reviews only in the
  made-up example". test-plan.md § Obligations O2 and § Cases C1 show only that
  Gerrit input is read.
- Why it matters: code that accepts a Gerrit export on a real source list passes,
  although #1371's rules don't cover it.
- Response: C111 now refuses a Gerrit export outside the example.

### TR-039 · MINOR · fixed

- About: O57, O15, O60, SC-008, SC-009
- Evidence: in the plan at 4e5e7fda, test-plan.md § Obligations cites SC-001 to SC-007 and leaves out SC-008
  and SC-009 from spec.md. O57 and O15 show the outcome of SC-008, and O60 shows
  SC-009, so only the reference is missing.
- Why it matters: someone checking the success criteria against the plan would read
  two of them as uncovered.
- Response: O57 and O15 now cite SC-008, and O60 cites SC-009.

### TR-040 · MINOR · fixed

- About: C47
- Evidence: in the plan at 4e5e7fda, test-plan.md § Cases marks C47 `yes` under `Fails before`. Its first
  half, "the wheel leaves the folder out", already holds, since
  1438-history-analysis-own-folder.md § Verified says "A test build during the
  design confirmed that a new top-level folder stays out of the wheel".
- Why it matters: the test can fail first only because the folder is missing, and
  the plan contract doesn't accept that as evidence.
- Response: The wheel test is now C79, with a blank `Fails before`.

## Disagreements

1. The answered entries E1 to E6 still read as held under `Escalations`. The plan contract says to leave an answered entry as it is, so this isn't a gap.
2. The plan's agent runs rely on instructions, with no program to enforce them. The accepted record says so, and #1461 has the enforcement, so no finding asks for it.
3. For a finding whose subject was deferred or removed, `fixed` means only that its evidence is gone from this plan.
4. No case has a correction that leaves fewer than three decisions, which FR-022 sends back as the developer's own statement. H7 shows the same rule at the first save, so this isn't raised as a gap.
5. The expected results for the planted cases agree with #1371's rules as far as plan.md states them. TR-089 lists the details it leaves out.
