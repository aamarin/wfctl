# Plan review scan for #1400

## Review 2026-12-26T15:55Z

- Verdict: unsatisfied
- Reviewed: plan.md 637c9191617ecf53c52044f4701fcdc8ce199efc, spec.md ce0331657cd4e8add0c40d6c7c2c53e0e160a575, design.md d54b11a3303deefc40c83520bc920adc7be5a6a8, test-plan.md (planned part) fc2e2dd789ada2b605b4ac292e93b6b382bad34b, .specify/memory/constitution.md absent, research.md 491e9326e9a31609700c14ffd5d0825bfb1df9df, data-model.md 84cd84549f4c903a2730e5066384522d2f566b90, quickstart.md d2a2d1b1acd86cb164b91cafcdcfbd208ce59f67, contracts/cli.md 07a2234851ee773c9413bc9a814fec9e367a8f20, contracts/readers-and-policy.md 7768abfb6080d02d3b17c581fea4e082351ea4a6, agreed-scope.md ffc477c1249e0b7861cb92bb75f137db44e022c5, testing-review.md bd60e95214b87a4392a6826bbbc419c01ea9c94c, docs/architecture/conversation-copies-need-permission.md 775c4290c22f2b3f6412c1055e55e367351f02e3, docs/architecture/removal-keeps-last-evidence.md 5e1de7a58bb2df1381d458f631876d9a03fdb10c, docs/architecture/design/1400-copy-keeps-raw-lines.md 516a2c68d4b7ad42edae262d8646f5de056cb2b0, docs/architecture/design/1400-one-reader-per-cli.md 4d76d7aadae24da4059677b576b3703f5d887879, docs/architecture/prompt-approves-person-commands.md 372e5138f9bd82269b54132c62cf613f82a65b49, docs/architecture/agent-facts-stay-per-context.md 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c, docs/architecture/session-identity-from-named-agent.md 723681b9e22e1bdd43eb258938e760d7354d74e8, docs/architecture/contexts-are-packages.md ea2417c58f3a66d5876039016768e3656040a9c4, docs/architecture/review-reports-stay-local.md 3de8225db6d88daed1e80c71efad8320231aa659, docs/architecture/domain/wfctl.md 1ed924dd4bc439e37e8917e028cf69462dfd0733, docs/architecture/settings-edit-asks-first.md 1e1e3f8593adf808b334bfe4a9ee312e13a5baa9
- Review type: full (no earlier report)
- Open: BLOCKER 8 · MAJOR 31 · MINOR 9 · Fixed since the earlier review: 0
- Detail: plan-review.md
- Reason: first

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-035, PR-046, PR-047) |
| Requirements and traceability | Outstanding (PR-035, PR-038, PR-039) |
| Architecture and boundaries | Outstanding (PR-037, PR-043, PR-046, PR-047, PR-048) |
| Adversarial implementation and verification | Outstanding (PR-036, PR-040, PR-044) |
| Testing adequacy | Outstanding (PR-001 to PR-034, carried from TR-001 to TR-034) |
| Security and reliability | Outstanding (PR-041, PR-042, PR-045) |

### Findings

- **PR-001, BLOCKER, open.** Carried from TR-001. No case shows that a saved line stays after the CLI removes it, and research.md R3 describes a rewrite that would drop it.
- **PR-002, BLOCKER, open.** Carried from TR-002. C31 can pass when the removal reads `CLAUDE_CONFIG_DIR` from its own shell instead of using the recorded folder.
- **PR-003, BLOCKER, open.** Carried from TR-003. No case covers a conversation inside the worktree recorded on another branch, and SC-003 conflicts with the record's branch-only scope. Waits on the maintainer.
- **PR-004, BLOCKER, open.** Carried from TR-004. C18 doesn't cover another repository reusing a removed worktree's path, so an unpermitted conversation could be copied.
- **PR-005, BLOCKER, open.** Carried from TR-005. No case shows that the three commands refuse to run when their ask rules or the guard hook are missing.
- **PR-006, MAJOR, open.** Carried from TR-006. C14 and C25 don't cover lines with no time or lines wfctl can't read, which have their own rules.
- **PR-007, MAJOR, open.** Carried from TR-007. Only a damaged settings file is tested, while damaged hold, expiry, loss, or permission files could silently delete or expose evidence. Waits on the maintainer, for a removal with an unreadable permission.
- **PR-008, MAJOR, open.** Carried from TR-008. C56 doesn't cover a helper that stays alive after wfctl ends it, so a session start could still hang.
- **PR-009, MAJOR, open.** Carried from TR-009. No source says what happens to shared messages in a fork that was saved before its original expired. Waits on the maintainer.
- **PR-010, MAJOR, open.** Carried from TR-010. C39 has no row for a Bob Shell session or for an original that grew after its copy was checked.
- **PR-011, MAJOR, open.** Carried from TR-011. C37 doesn't show that an accepted loss for Bob Shell leaves out a later session, or that it stays on one branch.
- **PR-012, MAJOR, open.** Carried from TR-012. No case covers a session started in a subfolder, which the described search could miss without a message.
- **PR-013, MAJOR, open.** Carried from TR-013. C10 doesn't show the 90-day default, the separate storage, or a shorter period applying to existing copies.
- **PR-014, MAJOR, open.** Carried from TR-014. C26 doesn't show the hold's recorded facts or an overdue review date, and data-model.md leaves out who agreed to it.
- **PR-015, MAJOR, open.** Carried from TR-015. C41 doesn't test overlapping states, the 14-day count, or the last run, and data-model.md's order can hide a hold.
- **PR-016, MAJOR, open.** Carried from TR-016. C46 and C54 aren't required before the code that relies on them, as spec.md says they must be.
- **PR-017, MAJOR, open.** Carried from TR-017. C58 doesn't cover an overdue deletion at the limit, or the warning when wfctl runs out of time before counting.
- **PR-018, MAJOR, open.** Carried from TR-018. Nothing traces AC3's links to workflow, review, and measurement records, or the split between facts and agent reports. Waits on the maintainer.
- **PR-019, MAJOR, open.** Carried from TR-019. The plan doesn't say that AC2's hold on subagent evidence is deferred. Waits on the maintainer.
- **PR-020, MAJOR, open.** Carried from TR-020. C19 doesn't say it covers a worktree removed directly with Git, which AC4 names.
- **PR-021, MAJOR, open.** Carried from TR-021. C42 reads the changed skill but doesn't install and exercise it, as the testing policy requires.
- **PR-022, MAJOR, open.** Carried from TR-022. Nothing checks that wfctl can read a machine ID on macOS, which the design lists as an open assumption.
- **PR-023, MINOR, open.** Carried from TR-023. E1, E3, and E4 still read as open, though the plan records their answers.
- **PR-024, MINOR, open.** Carried from TR-024. The completion criteria don't name the checks that testing-policy.md and spec.md require.
- **PR-025, MINOR, open.** Carried from TR-025. spec.md says a session start names a conversation that's too large, and the contract prints only a count.
- **PR-026, MINOR, open.** Carried from TR-026. No case checks the permission reminder that `list` and `show` must print.
- **PR-027, BLOCKER, open.** Carried from TR-027. No case shows existing copies expiring after copying is turned off, and research.md R2 describes a session start that would skip them.
- **PR-028, MAJOR, open.** Carried from TR-028. O18 and C23 leave out the rule that copying a session doesn't restart its expiry.
- **PR-029, MAJOR, open.** Carried from TR-029. No case checks the message for a complete copy of a session that may still be active, and FR-024 and the record treat that copy differently.
- **PR-030, MAJOR, open.** Carried from TR-030. O58 and C64 expect both reasons at once, and the contract's order of checks rules that out.
- **PR-031, MAJOR, open.** Carried from TR-031. No case checks that the save command exits 1 and names what it couldn't save.
- **PR-032, MAJOR, open.** Carried from TR-032. No case runs wfctl's own save, list, and show on a file that Claude Code wrote.
- **PR-033, MINOR, open.** Carried from TR-033. C21 doesn't name an ordinary repository that contains the private folder and could commit it.
- **PR-034, MINOR, open.** Carried from TR-034. E2 doesn't state the choice that plan.md sends the maintainer there to make.
- **PR-035, BLOCKER, open.** Whether this delivery ships with Bob Shell listed as Unknown has no answer. The plan reserves this decision for the maintainer, and no answer is recorded with who gave it and where. This finding is about the missing answer. PR-034 is about how E2 words the question. Waits on the maintainer.
- **PR-036, BLOCKER, open.** A Bob Shell session can start without wfctl recording it. Neither of the two records is guaranteed. On a branch where a session already started, a Bob Shell start usually adds no event. When `opens_a_new_sitting` does add one, the code copies the previous holder's session ID into it, so the line would pair Bob Shell's name with a Claude Code session's ID. The private record depends on a helper that can be ended early, or that can find the lock held. The plan also doesn't say which of the two records the removal reads.
- **PR-037, MAJOR, open.** The removal policy has no result for expired sessions or sessions wfctl may not copy. The policy reads three facts and an accepted loss. An expired session and one from before the permission both look like "no checked copy", so either one kept inside the worktree stops the removal, although wfctl isn't allowed to save it. For a session that spans the permission, the removal continues and deletes the earlier messages, and nothing says so.
- **PR-038, MAJOR, open.** Nothing says how a conversation without a complete start record is found or matched. A conversation file can exist with no matching record: the session started before copying was on, `WFCTL_AGENT` was unset, or `wfctl start` never ran. The plan doesn't say which configuration folder to search then, whether a file in Claude Code's own folder counts as a session with no CLI recorded, or whether its branch comes from the start record or from the lines in the file.
- **PR-039, MAJOR, open.** The contract limits a removal to its own branch, and the plan says it continues the clone's waiting work. The contract gives the removal hook no function that saves another branch's waiting conversations. It also doesn't say whether a failure on another branch's conversation can affect this removal.
- **PR-040, MAJOR, open.** What a removal, the save command, and the deletion check do while another run holds the lock is undefined. The plan doesn't say whether these three wait, for how long, or what they report. PR-008 covers a stuck helper's lock and the next save. This finding covers the removal, `save`, and `deletion_refusals`.
- **PR-041, MAJOR, open.** Renaming, moving, or deleting a clone leaves its private copies with no expiry. A renamed clone folder changes the project part of the path, and a move to another disk changes the clone ID. Either way, wfctl looks in a new, empty folder. The old folder's copies are never expired, and copying stops with no message. A deleted clone has no later run at all.
- **PR-042, MAJOR, open.** An agent can drop the protections with `off` or `release`, and nobody is asked. An agent whose removal was stopped can run `wfctl conversations off` and try again. The second removal runs no conversation check, so it skips `accept-loss`. In the same way, `release` ends a hold past its normal expiry, and the next run deletes the copy. The plan and the threat model don't mention either route. Waits on the maintainer.
- **PR-043, MAJOR, open.** Three new ask rules stop every session start until the settings file is updated. The plan names only the three new commands. In a repository that already has a Claude Code settings file, adding rows to `PROMPTED` also makes `wfctl start` exit 1 under Claude Code. That lasts until the user runs `install-skills` in their own terminal.
- **PR-044, MAJOR, open.** A helper that fails to run has no output, and isolated mode can make it fail. Isolated mode turns off the user's own package folder and ignores `PYTHONPATH`. We checked that `python3 -I` reports the user package folder as off. If wfctl was installed there, `wfctl start` runs and its helper can't import wfctl. The contract gives no line for that, or for any other early failure of the helper.
- **PR-045, MAJOR, open.** The prompt for `accept-loss` names a branch and not the sessions, and terminal use has no rule. At the prompt, the user sees only the branch name. A session that starts after the stop message and before the yes is covered too, and the user never saw it. The contract also doesn't say how any of the three commands confirms in a terminal, where no prompt appears.
- **PR-046, MINOR, open.** The accepted removal record says the saved state holds the session IDs. The record gives a reason that the plan's storage no longer matches. The testing review notes the same difference under its disagreements, and says it isn't a test gap.
- **PR-047, MINOR, open.** Bob Shell's Unknown entry names no issue. The reader table is a new agent table under that record, and the contract leaves out the issue number the record requires.
- **PR-048, MINOR, open.** The list of changed files leaves out documents that name the person-only commands. Both documents would be out of date once three more commands join the table.

## Review 2026-12-26T17:31Z

- Verdict: unsatisfied
- Reviewed: plan.md f1d00a57ede8511ddeba5b056d01007e089b07bf, spec.md 4a449e32e8ff769f75d311b26cda7a752daaab14, design.md dea5f4d8339f7308b5a7be56088099573255e562, test-plan.md (planned part) af6cf2cce2d28574e5f80ca5136695d5a40962c2, .specify/memory/constitution.md absent, research.md 8135428208b153f47e29693c37361b81b00264f4, data-model.md f1bad6686d4fd794d85b58950264ef455e2fdcf7, quickstart.md aa1b36e53c7b6487f9ce5540263b35fc96d1f7b3, contracts/cli.md 0546c80b4b20a56805dde095e807295e185af21b, contracts/readers-and-policy.md 86339593139bda356b35394b06843f9b417bbd08, agreed-scope.md 527b59b84ca9e172d8941db7efbde6b031a22f42, testing-review.md 15d9f79f7ee67b959b97b836dbb55334f09837ba, docs/architecture/conversation-copies-need-permission.md a03d5e3563fc2b7bd212616691281b16ccbae16f, docs/architecture/removal-keeps-last-evidence.md 597200e25fdfbb02018c425c7665a57c5b7a77e3, docs/architecture/design/1400-copy-keeps-raw-lines.md 79ccf703ea6536e992b17b9101d6c5b002a3335b, docs/architecture/design/1400-one-reader-per-cli.md 25e0f1338964fec27b60389082d739761e68794d, docs/architecture/prompt-approves-person-commands.md 372e5138f9bd82269b54132c62cf613f82a65b49, docs/architecture/agent-facts-stay-per-context.md 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c, docs/architecture/session-identity-from-named-agent.md 723681b9e22e1bdd43eb258938e760d7354d74e8, docs/architecture/contexts-are-packages.md ea2417c58f3a66d5876039016768e3656040a9c4, docs/architecture/review-reports-stay-local.md 3de8225db6d88daed1e80c71efad8320231aa659, docs/architecture/settings-edit-asks-first.md 1e1e3f8593adf808b334bfe4a9ee312e13a5baa9, docs/architecture/domain/wfctl.md 1ed924dd4bc439e37e8917e028cf69462dfd0733, plan-review.plan.md 637c9191617ecf53c52044f4701fcdc8ce199efc (base)
- Review type: re-review
- Open: BLOCKER 3 · MAJOR 15 · MINOR 9 · Fixed since the earlier review: 48
- Detail: plan-review.md
- Reason: correction
- From fixes: 18

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-061, PR-069, PR-070, PR-073) |
| Requirements and traceability | Outstanding (PR-060, PR-061, PR-066, PR-067, PR-069) |
| Architecture and boundaries | Outstanding (PR-064, PR-068, PR-073) |
| Adversarial implementation and verification | Outstanding (PR-061 to PR-068, PR-071, PR-072) |
| Testing adequacy | Outstanding (PR-049 to PR-059, carried from TR-035 to TR-045) |
| Security and reliability | Outstanding (PR-049, PR-060, PR-063 to PR-065, PR-070, PR-074, PR-075) |

### Findings

- **PR-049, BLOCKER, open.** Carried from TR-035. No planning file says that today's removal hook copies untracked files, and C20 can pass with a conversation that was never inside the worktree. Stands because nothing in the planning files settles it yet.
- **PR-050, BLOCKER, open.** Carried from TR-036. No case reaches a conversation through a link. Stands because nothing in the planning files settles it yet.
- **PR-051, MAJOR, open.** Carried from TR-037. No case covers a session named in the event log that has no folder record and no file. Stands because nothing in the planning files settles it yet.
- **PR-052, MAJOR, open.** Carried from TR-038. No case runs `save` or `list` with copying off. Stands because nothing in the planning files settles it yet.
- **PR-053, MAJOR, open.** Carried from TR-039. No removal case checks the warning for these three. Stands because nothing in the planning files settles it yet.
- **PR-054, MAJOR, open.** Carried from TR-040. Two results are missing from the sources, and the maintainer decides them. Stands because nothing in the planning files settles it yet. Waits on the maintainer.
- **PR-055, MAJOR, open.** Carried from TR-041. C77 doesn't run the save command or the state deletion check against a held lock. Stands because nothing in the planning files settles it yet.
- **PR-056, MAJOR, open.** Carried from TR-042. C78 doesn't give the clones different numbers of days or check the message. Stands because nothing in the planning files settles it yet.
- **PR-057, MAJOR, open.** Carried from TR-043. No case checks that the warning names the session, what isn't saved, and the reason. Stands because nothing in the planning files settles it yet.
- **PR-058, MINOR, open.** Carried from TR-044. The reference between O35 and its cases goes one way. Stands because nothing in the planning files settles it yet.
- **PR-059, MINOR, open.** Carried from TR-045. No obligation cites the answer to E2. Stands because nothing in the planning files settles it yet.
- **PR-060, BLOCKER, open.** R5 matches by folder. A different repository cloned inside a worktree or the main checkout has its own Git folder, and a session started there passes R5's check. The reused-path rule doesn't help, since it applies only once Git no longer lists the path. Stands because nothing in the planning files settles it yet.
- **PR-061, MAJOR, open.** If a conversation is saved, then grows, and the CLI deletes it before the next save, the old copy meets all three conditions. The list shows it as saved, although wfctl may have already seen the longer file. Stands because nothing in the planning files settles it yet.
- **PR-062, MAJOR, open.** A user who chose 180 days, turned copying off, and then runs the command from the stop message can end up at 90 days. C10 read literally gives that result, and no source gives the other one. Stands because nothing in the planning files settles it yet.
- **PR-063, MAJOR, open.** If a `save` or a removal is interrupted or killed, or the machine restarts during one, its lock stays. The plan doesn't say how wfctl tells that lock from one held by a long run that's still working. Stands because nothing in the planning files settles it yet.
- **PR-064, MAJOR, open.** R12 was written for a clone that moved or is gone, but it runs against active clones too. The run doesn't take the other clone's lock, so it can delete a copy while a hold is being added or a save is replacing it. It also skips the check for new forks that R13 requires in the clone's own run. Stands because nothing in the planning files settles it yet.
- **PR-065, MAJOR, open.** A new file whose read never returns is different from one that fails. The helper is ended while reading that file's first ID, before it deletes or saves anything, and the next start begins with the same file. Nothing records that this file was the problem. Stands because nothing in the planning files settles it yet.
- **PR-066, MAJOR, open.** This session's start line is older than the permission, and its configuration folder was never saved. Read literally, it isn't recorded while copying was on. After `off`, the removal check would skip it. With copying on, a folder set by `CLAUDE_CONFIG_DIR` inside the worktree would be unknown to wfctl, and the location wouldn't count as Unknown. Stands because nothing in the planning files settles it yet.
- **PR-067, MAJOR, open.** The state deletion check usually runs after the worktree is gone. A conversation outside the worktree that was never saved, or that has a line wfctl can't read, doesn't need a loss at the removal, so none is recorded. Later, the deletion check refuses, and the contract makes `accept-loss` refuse too. Stands because nothing in the planning files settles it yet.
- **PR-068, MAJOR, open.** The plan makes the event log the only source for sessions wfctl can't find by file, and the existing reader hides a failure to read it. The removal would then see no recorded sessions, so a session with an Unknown location gives no stop. The state deletion check has the same gap. Stands because nothing in the planning files settles it yet.
- **PR-069, MINOR, open.** After `off`, a recorded conversation outside the worktree with an incomplete copy only warns. No source says what that warning tells the user to run. Stands because nothing in the planning files settles it yet.
- **PR-070, MINOR, open.** In the order `plan.md` gives, a start after `off`, or in a clone with only a copied marker, still writes a session ID and folder path to the private folder. Stands because nothing in the planning files settles it yet.
- **PR-071, MINOR, open.** This work runs inside the removal hook, before the worktree is deleted. A large backlog can put minutes between the last activity check and the deletion. Stands because nothing in the planning files settles it yet.
- **PR-072, MINOR, open.** If wfctl never found the conversation, there's no last message time to count from, so the session never expires. The files also don't say whether `sessions/<cli>-<session>.json`, with its folder path, is deleted once a session does expire. Stands because nothing in the planning files settles it yet.
- **PR-073, MINOR, open.** The first record's check contradicts FR-031 for a session recorded while copying was on. The second record's rule would include messages written while copying was off. Stands because nothing in the planning files settles it yet.
- **PR-074, MINOR, open.** The contract doesn't say what `off` prints or returns when it can't close the period. Stands because nothing in the planning files settles it yet.
- **PR-075, MINOR, open.** If the removal doesn't finish and the named session is resumed, its new messages are covered by the earlier yes. The same yes also covers its own branch's removal and the state deletion check later. Stands because nothing in the planning files settles it yet.
- **PR-001 to PR-048, fixed.** All 48 findings from the earlier review are fixed. The report names the text that resolves each one.

## Review 2026-12-26T19:40Z

- Verdict: unsatisfied
- Reviewed: plan.md 71ad93dce572a64e39429f2c050c7e25ba176a31, spec.md 448715732cde4f8d6785795b85f45d5a50fc70fa, design.md bd735b427cf9a928cc8b7f0d3bc53bc6469f1c6d, test-plan.md e2b3a742c0472fcde05d7509870104678f7434c3, .specify/memory/constitution.md absent, research.md bad705e775eef165699d1072e067f37301e90917, data-model.md ad372ebaddde1efc0018764637a30e4b0f87fde7, quickstart.md f1ae029f2440277a34f44bf1e2c5dfbc42f19a78, contracts/cli.md 23ea62843157250ffbe66239ddff725ad77f81bc, contracts/readers-and-policy.md 0f457aef927101b23894dc5dc4179122c4607a70, agreed-scope.md 527b59b84ca9e172d8941db7efbde6b031a22f42, testing-review.md 395f94f064aea21bae1a63cbad0e9978f36f6e9c, docs/architecture/conversation-copies-need-permission.md 98b730a90307ea8a299aab8e533d10f72a422ce3, docs/architecture/removal-keeps-last-evidence.md 7e52760e005799fc6e26143408fbe53858dbb38a, docs/architecture/design/1400-copy-keeps-raw-lines.md c8f15270e1288e3557988667b170f5c0238b7f04, docs/architecture/design/1400-one-reader-per-cli.md d30731fac14907e82fc5e8354bab4c07589e14f1, docs/architecture/prompt-approves-person-commands.md 372e5138f9bd82269b54132c62cf613f82a65b49, docs/architecture/agent-facts-stay-per-context.md 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c, docs/architecture/session-identity-from-named-agent.md 723681b9e22e1bdd43eb258938e760d7354d74e8, docs/architecture/contexts-are-packages.md ea2417c58f3a66d5876039016768e3656040a9c4, docs/architecture/review-reports-stay-local.md 3de8225db6d88daed1e80c71efad8320231aa659, docs/architecture/settings-edit-asks-first.md 1e1e3f8593adf808b334bfe4a9ee312e13a5baa9, docs/architecture/domain/wfctl.md 1ed924dd4bc439e37e8917e028cf69462dfd0733, plan-review.plan.md f1d00a57ede8511ddeba5b056d01007e089b07bf (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 6 · MINOR 6 · Fixed since the earlier review: 27
- Detail: plan-review.md
- Reason: correction
- From fixes: 18

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-081, PR-083, PR-088) |
| Requirements and traceability | Outstanding (PR-076 to PR-088, as the report's trace lists them) |
| Architecture and boundaries | Outstanding (PR-082) |
| Adversarial implementation and verification | Outstanding (PR-082 to PR-088) |
| Testing adequacy | Outstanding (PR-076 to PR-081, carried from TR-046 to TR-051) |
| Security and reliability | Outstanding (PR-076, PR-080, PR-082, PR-087) |

### Findings

- **PR-076, BLOCKER, open.** A copy can be deleted before wfctl reads the message that restarts its clock. Stands because the reviewed files don't settle it.
- **PR-077, MAJOR, open.** A resumed or held session past its expiry has no clear protection. Stands because the reviewed files don't settle it.
- **PR-078, MAJOR, open.** After a restore, sessions that already have copies stop meeting the definition. Stands because the reviewed files don't settle it.
- **PR-079, MAJOR, open.** Two rules disagree about a session started after `off` that wfctl can't find. Stands because the reviewed files don't settle it.
- **PR-080, MAJOR, open.** A removal needs `settings.json` and `places.json`, and the table says it goes on as usual. Stands because the reviewed files don't settle it.
- **PR-081, MAJOR, open.** C76 makes a missing event log refuse, and the data model doesn't. Stands because the reviewed files don't settle it.
- **PR-082, MAJOR, open.** A hold, an accepted loss, or `off` can be lost to a run that's already going. Stands because the reviewed files don't settle it.
- **PR-083, MINOR, open.** A session Git can't place has two answers, and the first one is permanent. Stands because the reviewed files don't settle it.
- **PR-084, MINOR, open.** `accept-loss` can't work from inside the session it names. Stands because the reviewed files don't settle it.
- **PR-085, MINOR, open.** A clone that moved warns at every session start, and only turning copying on stops it. Stands because the reviewed files don't settle it.
- **PR-086, MINOR, open.** A fork can match more than one expired session, and the rule names only one. Stands because the reviewed files don't settle it.
- **PR-087, MINOR, open.** Ending the helper can leave a half-written record or a mixed copy. Stands because the reviewed files don't settle it.
- **PR-088, MINOR, open.** `plan.md` says the state deletion check saves, and the contract says it only checks. Stands because the reviewed files don't settle it.
- **PR-049 to PR-075, fixed.** All 27 findings from the earlier review are fixed. The report names the text that resolves each one.

Eleven of these 13 findings came at least partly from the round 2 corrections. PR-077 to PR-080 share one cause: the definition of a covered session also decides whether the session has expired. The maintainer asked for a stop in that case, so no planning file was changed after this review.

## Review 2026-12-26T21:56Z

- Verdict: unsatisfied
- Reviewed: plan.md b8be88fcd0a12c9415977032e1ed00395bcfa055, spec.md b4447cf84552a5461dbddcd21230720a5d8cb28b, design.md 8ee22ada2fa25bad3e8b3bcc2b60efde3ad5d94d, test-plan.md (planned part) 506d88185c208e603fb49a1a6cafcbd4dfcb6142, .specify/memory/constitution.md absent, research.md 68a79909cc3a64b82d27a3e0de19873a6a023514, data-model.md c9dea6ec26370c022f4777f406f6dfb5e6c9e7e9, quickstart.md f957ffe449f3d720d1a44a92b48de128077da25d, contracts/cli.md 272c6824134031b2d891360ade9b62825beb34cd, contracts/readers-and-policy.md c65eaf2214296817cfd7235dbc70f51612c50172, scope-reassessment.md 5c52b00e6e4aac415d6e43bc8d166fc4ac3bce59, agreed-scope.md 527b59b84ca9e172d8941db7efbde6b031a22f42, testing-review.md 8a50e5ea5ff3688396f5c7bf7586dd77e36d2023, docs/architecture/conversation-copies-need-permission.md f2a47ab764fdbd97492e35d42cf6b0fa6eef5dba, docs/architecture/removal-keeps-last-evidence.md beffdc5a4e6b2e262757629d7f71d75af195425a, docs/architecture/design/1400-copy-keeps-raw-lines.md 43c9526e8583d8a56edd03ec75dee1d55b0c12d3, docs/architecture/design/1400-one-reader-per-cli.md ad67ca12034957cd94031fc61b4b46cb3dd57086, docs/architecture/prompt-approves-person-commands.md 372e5138f9bd82269b54132c62cf613f82a65b49, docs/architecture/agent-facts-stay-per-context.md 58d81f68e00a8bc29d8b2edabb4eb9c85a2caf7c, docs/architecture/session-identity-from-named-agent.md 723681b9e22e1bdd43eb258938e760d7354d74e8, docs/architecture/contexts-are-packages.md ea2417c58f3a66d5876039016768e3656040a9c4, docs/architecture/review-reports-stay-local.md 3de8225db6d88daed1e80c71efad8320231aa659, docs/architecture/settings-edit-asks-first.md 1e1e3f8593adf808b334bfe4a9ee312e13a5baa9, docs/architecture/domain/wfctl.md 1ed924dd4bc439e37e8917e028cf69462dfd0733, plan-review.plan.md 71ad93dce572a64e39429f2c050c7e25ba176a31 (base)
- Review type: re-review
- Open: BLOCKER 1 · MAJOR 9 · MINOR 10 · Fixed since the earlier review: 13
- Detail: plan-review.md
- Reason: correction
- From fixes: 11

### Coverage

| Check | Status |
| --- | --- |
| Deterministic checks | Outstanding (PR-099, PR-103) |
| Requirements and traceability | Outstanding (PR-089 to PR-108, as the report's trace lists them) |
| Architecture and boundaries | Outstanding (PR-103, PR-105, PR-108) |
| Adversarial implementation and verification | Outstanding (PR-091, PR-100, PR-101, PR-104, PR-107) |
| Testing adequacy | Outstanding (PR-089 to PR-099, carried from TR-052 to TR-062) |
| Security and reliability | Outstanding (PR-089, PR-100, PR-102, PR-106, PR-108) |

### Findings

- **PR-100, MAJOR, open.** A recorded folder path goes stale when its clone or worktree moves, and the removal ignores it. Stands because the list holds only the old path.
- **PR-101, MAJOR, open.** FR-018 says a new message restarts the clock, and a message wfctl doesn't copy never does. Stands because `data-model.md` counts from the copy's last message.
- **PR-102, MAJOR, open.** Moving the folder out, as the stop says, takes its conversations out of wfctl's view. Stands because nothing records the new path.
- **PR-103, MAJOR, open.** The reassessment for the PR-004 family is under the heading `### PR-083`. Stands because the heading hasn't been renamed.
- **PR-104, MINOR, open.** The rule for which files a save opens leaves out a failed save and a damaged copy. Stands because R2 opens only changed files.
- **PR-105, MINOR, open.** R5 says wfctl opens no other project's folder, and the removal check has to look there. Stands because no source separates the two searches.
- **PR-106, MINOR, open.** A listed folder on a disk that doesn't answer holds up every run and removal. Stands because no message names the folder.
- **PR-107, MINOR, open.** A renamed clone gets the message for a damaged file. Stands because its marker still matches.
- **PR-108, MINOR, open.** Nothing says when the files #1404 keeps are deleted. Stands because #1404 gives no end date.
- **PR-089, BLOCKER, open.** An interrupted save can leave message text that nothing deletes. Stands because only that session's next save removes it.
- **PR-090, MAJOR, open.** After `off`, FR-018 keeps a copy whose original has unsaved changes, and `data-model.md` deletes it. Stands because the maintainer decides which one is right.
- **PR-091, MAJOR, open.** A relative or cut-off line in the folder list lets a removal go ahead. Stands because no source requires a full path.
- **PR-092, MAJOR, open.** `save` and `list` have no settled result when wfctl can't read its files. Stands because the contract gives `list` two exit codes and `save` none.
- **PR-093, MAJOR, open.** No case removes a worktree in a clone that moved. Stands because no source says how a removal reads another clone's marker.
- **PR-094, MAJOR, open.** The reused removal tests don't show that a clone with copying never on is unchanged. Stands because those tests have no conversation and no recorded CLI.
- **PR-095, MINOR, open.** Restoring the number of days after `off` turns copying on again. Stands because no message tells the user.
- **PR-096, MINOR, open.** A stop has no text for the copy's date when the number of days can't be read. Stands because no source gives that text.
- **PR-097, MINOR, open.** C71 gives no result for this clone's session at a path another repository now uses. Stands because the test's author would have to guess.
- **PR-098, MINOR, open.** C93 describes a whole run, and O18 is at the unit level. Stands because a unit test can't show the order of the run.
- **PR-099, MINOR, open.** Two exceptions in the spec folder still name four commands. Stands because there are now two.
- **PR-076 to PR-088, fixed.** All 13 findings from the earlier review are fixed. The report names the text that resolves each one.

The reviewer found no shared cause in the design. Nineteen of the 20 open findings came at least partly from the last round's changes.
