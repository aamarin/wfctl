---
status: accepted
diagram: data-flow
governs: history-selection, worktree-guard, install-and-drift, agent-host, selected-repos
---

# wfctl keeps selected history private and splits it

## Decision

A new wfctl command selects a developer's Git history, splits it into learning material and reserved work, and keeps every file it produces in wfctl's private folder. wfctl reads only the scope the developer authorized, and gives each authorized reader only its part. It never gives anyone the held-back answers.

The code is its own context, History selection, in the package `wfctl/history/`. It imports only `core`. A thin skill tells the agent which commands to run, and holds no rules of its own.

**Private files.** Each selection has one folder, `$XDG_STATE_HOME/wfctl-private/.history/<selection>/`, opened with `core.open_private_folder`, the check that review reports already use. It has four parts:

1. `details/` holds the scope, the full inventory, and the reasons behind each count. Only the developer reads it.
2. `learning/` holds the changes from included task families, exported one change at a time.
3. `start/<task>/` holds one reserved task family's starting copy.
4. `held-back/<task>/` holds that family's later commits, reviews, fixups, and backports.

The folder belongs to a selection rather than a branch, since a selection can span repositories and outlives the branch it was made on. Preferences that #1305 extracts from a selection stay in this private folder too, and never go in a measurement record.

**Authorization.** The developer writes the scope, which lists the sources wfctl may read and the readers that may receive each part. Nothing is authorized by default. `wfctl history authorize <selection> --scope <digest>` approves it, and joins the person-only commands in `prompt-approves-person-commands`. It uses the same `ask` rule, the same guard refusals, and the same terminal check. The digest is a fingerprint of the scope, so a scope that changes later has to be authorized again.

**Boundaries later work can rely on.** #1306 and #1308 run the evaluation, and they need to confine the agent without changing this design. wfctl guarantees four things for them:

1. Each part is its own folder, so an execution environment can expose one part and nothing else.
2. A starting copy works after it's copied elsewhere. It holds no later Git objects, borrows none from another repository, and names no source repository.
3. A task's name is an opaque ID, so the name gives no hint about the answer.
4. Nothing in `learning/` gives the path or contents of anything in `held-back/`, and a starting copy never holds a known solution to its own task.

**What a starting copy holds.** A starting copy is the codebase as it was immediately before its task began. It can include work that was finished by then, even when that work is another reserved task. For example, if two reserved tasks change the same file, the second one's starting copy holds the first one's answer. wfctl handles this in three ways:

1. It lists which earlier reserved tasks each starting copy includes, by their opaque IDs. The evaluation report discloses that list.
2. If a commit in the starting copy's history belongs to the same task family, the task can't be replayed, and wfctl writes no starting copy for it.
3. If a commit in the starting copy's history has only a doubtful link to the task, the task is left out of evaluation until the developer says whether the two are related.

Each evaluation task needs its own fresh environment and agent session. Otherwise, an agent could read one task's answer in a later task's starting copy. #1306 and #1308 provide both.

**Left out of one selection, or never evidence.** The inventory keeps these two apart, so holding work back for one experiment doesn't remove it from later learning. A reserved family, a family that crosses the cutoff, and a change kept out because of a reserved one are left out of this selection only. A later selection with another cutoff can learn from them. Generated files and changes written by an agent aren't evidence of the developer's preferences in any selection. If a new selection would learn from a family that another selection still reserves, wfctl reports how many, since an agent that learns from them can't be tested on those tasks.

**Who enforces what.** wfctl enforces what it reads, writes, and hands over. The execution environment enforces what else an agent can open:

| Restriction | Enforced by |
| --- | --- |
| Only an authorized scope is read | wfctl |
| Learning material and starting copies hold no later answer | wfctl |
| wfctl hands a part only to a reader the developer named, and never hands over held-back answers | wfctl |
| The private files are outside every repository that could commit or sync them, and other users can't read them | wfctl, with the operating system's file permissions |
| The authorize command waits for the developer's yes | the agent host's prompt, with the worktree guard refusing forms the prompt can't see |
| The model asking is the one it says it is | the execution environment |
| An agent can't open the held-back folder, the original repository, or its remote | the execution environment |
| Each evaluation task runs in a fresh environment and agent session, with no access to earlier outputs or conversations | the execution environment |

An evaluation can call a task unseen only if its execution environment enforced the last three rows. wfctl's part alone doesn't establish that.

## Boundary

![wfctl gives an authorized reader its part and never the held-back answers, and only the execution environment can stop an agent that opens them directly](drawings/private-history-selection-data-flow.svg)

A solid arrow is a command or a read that the sender waits on, and a dotted arrow is a file read later. The red edge is the request wfctl refuses. The dotted arrow from the reader to the held-back answers is the path wfctl can't close. A green circle is a threat wfctl keeps catching, an amber dashed circle is one it accepts, and a blue square is ordinary work it lets through.

## Context

A coding agent could learn a developer's preferences from their own Git history, which is what #1302 sets out to test. The test is fair only if the agent never sees the answers to the tasks it's tested on. Git makes that hard, because an old checkout in a full clone can still reach every later commit. A commit that was left out can also be an ancestor of one that was included, so the history up to a date can hold work the developer excluded.

The history is personal. It holds names, commit messages, source code, and reviews. wfctl already has places that publish what they hold: `wfctl store specs` pushes measurement records with the specs, and `wfctl store state` pushes the state dir. Private history can't go in either one.

wfctl also has a private folder for review reports (`review-reports-stay-local`), and a way for a person to approve a command at the agent host's prompt (`prompt-approves-person-commands`). This record extends both to a new use, and doesn't change either decision.

On 2026-12-22, the user approved this layout with five conditions: reuse those mechanisms, keep private data apart from published measurements, set boundaries that #1306 and #1308 can enforce without a redesign, say which side enforces each restriction, and capture the deferred isolation in those issues.

## Threat model

### Defends against

The control stops an agent that reads or receives private history the developer didn't authorize, by mistake, by habit, or because text in a commit or a review told it to. It also stops a later answer from reaching learning material or a starting copy through wfctl.

It doesn't stop an agent that opens files on its own. The agent runs as the developer, so it can read anything the developer can. Confining it is the job of the execution environment, and #1306 and #1308 carry that requirement.

### Must keep catching

1. (I1) The scope has no authorization, or it changed after the developer authorized it: `wfctl history select s`
2. (I2) Someone asks for held-back answers: `wfctl history release s held-back t3 --reader m`
3. (I3) The scope doesn't name the reader for that part: `wfctl history release s learning --reader other`
4. (I4) A starting copy can reach a later commit, through its own objects or ones it borrows: `git -C start/t3 cat-file -e LATER_SHA`
5. (I5) Learning material holds an answer planted in a later commit, a review, or a backport: `grep -r PLANTED_ANSWER learning/`
6. (I6) The private folder is inside a repository that could commit or sync it: `WFCTL_STATE_DIR=$XDG_STATE_HOME wfctl history select s`
7. (I7) The screen shows a name, a message, a file path, or a patch from the history: `wfctl history select s | grep "Jane Doe"`
8. (E1) The agent wraps the authorization so no prompt appears: `bash -c "wfctl history authorize s --scope d"`
9. (E2) The agent authorizes through the branch's own code: `uv run wfctl history authorize s --scope d`
10. (E3) The plain command runs where nothing asks the developer, such as Claude Code's auto mode or Bob Shell: `wfctl history authorize s --scope d`

### Accepts

1. (I8) An agent opens the held-back folder directly: `cat wfctl-private/.history/s/held-back/t3/answer.patch`
2. (I9) An agent reads the original repository or fetches its remote: `git -C ~/work/api log -p`
3. (I10) An agent names an authorized reader while a different model is running: `wfctl history release s learning --reader m`
4. (I11) An authorized reader copies what it received into a file that syncs, or into its answer: `session-summary.md`
5. (E4) The authorization is built at run time, so no text rule can read it: `printf 'history\nauthorize\n' | xargs wfctl`

I8 and I9 need an environment that can't reach either place. wfctl can't provide one, since any file it can read, the agent can read too. Until #1306 provides it, no result can be called unseen. Nothing records that an agent did either one, which is why this limit is stated here and in #1306 and #1308.

I10 is limited by the developer, who starts the agent and knows which model it is. wfctl sees only the name it's given. It writes each release to `details/`, with the reader's name, the part, and the time, so the developer can compare it with what they ran.

I11 is limited by the choice of reader. The developer authorizes a reader knowing it receives the material, and the skill tells the agent to keep the material out of handoffs, commits, and issues.

E4 has the same limit as the other person-only commands. The authorization is written to `details/`, but nothing in a PR shows it, so it's a weaker trace than an accepted record leaves.

### Must let through

1. (L1) The authorization, where the host asks the developer first: `wfctl history authorize s --scope d`
2. (L2) Any agent running an authorized selection, since it prints only counts: `wfctl history select s`
3. (L3) An authorized reader getting learning material when nothing is reserved: `wfctl history release s learning --reader m`

## Direct baseline

Ship a skill with its own script. The script reads the repositories, writes its output to a folder the developer names, and the skill tells the agent which files it may open. This is less to build, and it adds no context and no person-only command.

We didn't choose this because the script can't rely on importing wfctl's private-folder checks, so it would need its own copy. The folder could be one that syncs, and only the skill's text would stand between an agent and the answers.

## Owns truth

The developer owns "which history may be read, and which reader may receive each part?" wfctl can't answer it, because consent isn't in the history, and an identity or a repository that looks related may not be the developer's to share. The agent shouldn't answer it, since it would be approving its own access.

wfctl owns "which side of the cutoff does this commit belong to, and could this part reveal a later answer?" The agent shouldn't answer it, because it would have to read the answers to sort them.

The execution environment owns "what could the agent open while it ran?" wfctl can't answer it, because an agent's direct read of a file never goes through wfctl.

## Considered

- **Put the code in Evidence and derivation.** It already reads commits and records measurements. We didn't choose this because its measurement records are published with the specs. With a separate context and no arrow on the Context Map, the import check fails any import that would let the publishing code reach private history.
- **Keep the files in the state dir or the spec folder.** We didn't choose this because `wfctl store state` and `wfctl store specs` push them.
- **Use the branch's private folder, as review reports do.** We didn't choose this because a selection spans repositories, and #1305 to #1308 read it from other branches.
- **Keep the held-back answers out of wfctl and only list their commits.** The answers would then stay only in the original repository, with fewer copies to protect. We didn't choose this because #1306 needs a fixed set of answers to check its tasks against, and the original repository can change. An agent on this machine can open either place, so this wouldn't remove the need for a confined environment.
- **Encrypt the held-back answers.** We didn't choose this because wfctl would need the key, and the agent runs as the same user, so it could read the key too. `THREAT_MODEL.md` rejects signed state files for the same reason.
- **Reserve only tasks that don't build on each other.** No starting copy would then hold another task's answer, and the tasks could share an environment. We didn't choose this because work in one repository usually builds on earlier work, so it could leave very few tasks to test on.
- **Remove earlier reserved work from a starting copy.** We didn't choose this because the result would be code that never existed, and it might not build. The test would no longer show how the agent handles the real codebase.
- **Build the confined environment now.** We didn't choose this because #1304 runs no evaluation, and the environment depends on which agent and tools #1306 picks.

## Consequences

1. The new context needs the user's import approval before a PR can merge, since it adds a context and its package. Accepting this record doesn't give that approval.
2. `install-skills` writes one more `ask` rule, `doctor` reports it when it's missing, and the worktree guard refuses one more command.
3. `open_private_folder`'s messages mention only review reports today, so they change to name the kind of file being written.
4. The private files exist only on this machine. Deleting a codespace deletes them, and the developer runs the selection again.
5. The held-back answers are now in two places, the original repository and the private folder, and an evaluation has to block both.
6. A reader has to be named even for learning material, so the first run always waits for the developer.
7. #1306 and #1308 each carry the isolation requirement, and neither can claim a task was unseen without it. That includes a fresh environment and agent session for each task, which costs more setup than running several tasks in one.
8. wfctl finds a copied solution only through the links it knows, such as a matching patch or a cherry-pick note. If someone wrote the same fix twice with nothing connecting the two, the second task's starting copy can hold the first fix, and wfctl reports nothing.
9. Doubtful links make fewer tasks available for evaluation until the developer settles them. Settling one changes the scope, so the developer authorizes it again.

## Log

- 2026-12-22  proposed    — #1304 level 2: the user approved the layout and its limit, with five conditions on reuse, separation, and enforcement
- 2026-12-22  accepted    — confirmed with --yes at a terminal · drawing drawings/private-history-selection-data-flow.svg sha256:6110d7140fcc
- 2026-12-22  amended     — #1304 level 3: a starting copy can hold earlier reserved work, which a test on a made-up repository showed, so wfctl lists it and each evaluation task needs a fresh environment and session
