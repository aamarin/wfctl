---
status: superseded
diagram: data-flow
governs: design-method, session-continuity
---

# Scenario results are stored only after secrets are removed

## Decision

The live scenario runner collects an attempt's files in a temporary folder outside the state folder. It removes the secrets it finds, searches the clean copy again, and only then stores the attempt in the state folder. If it can't verify the clean copy, it stores nothing the session produced, and the run's record keeps only a predefined reason and the cost. A run starts only if GitHub reports every push address of the state repository as private. If removing a secret changes what a check finds, the check waits for a person, and a later recheck can't settle it.

## Boundary

![Only evidence that was cleaned and searched again reaches the synced state folder.](drawings/scenario-secrets-removed-first-data-flow.svg)

A solid arrow is a write or a call, and a dotted arrow happens later. The red edge is what the runner refuses. A green circle is a threat the runner catches, a dashed amber circle is one it accepts, and a blue square is ordinary work it must let through. The codes are in the threat model below.

## Context

An agent under test can print its environment or put a token in a command, and the runner saves what the agent did. `scenario-results-kept-with-state.md` keeps full results in the state folder. On the maintainer's machine, a hook commits and pushes that folder at the end of every Claude Code session. Git history keeps a secret after its file is deleted, so the only full fix is to replace the secret.

On 2026-12-29, the maintainer authorized storing verified results in the private state repository automatically, with no approval for each run. That makes the search the only step between a session and a push, so this record says what the search has to catch.

Issue #1432 assumed that replacing a secret with a marker never changes a check's result. We tested that on the 247 saved examples, and it's wrong. In 40 of 1,947 comparisons, a check that had asked for a person gave an automatic result. When we removed ordinary words, as a scanner does after a false match, 89 of 226 findings changed, and 4 of those became a pass.

## Threat model

### Defends against

An agent under test that exposes a secret during ordinary work, such as by printing a variable or committing a login file. It also covers what can go wrong around the save: a sync that runs during a session, a runner that's killed, a search that fails, a recommendation that quotes a secret, and a state repository that's public.

It doesn't stop an agent that hides a secret on purpose by changing its form. Checking the state repository's privacy at every push isn't covered either, since #1358 owns that.

### Must keep catching

1. (I1) A variable that isn't on the runner's list and reaches a session: `OTHER_SERVICE_KEY=<value>`
2. (I2) A known secret in any saved file, as plain text or in an encoding the runner searches: `echo "$CLAUDE_CODE_OAUTH_TOKEN" | base64`
3. (I3) A common token format the runner has no known value for: `git remote add x https://user:<token>@host/repo`
4. (I4) A secret in a Git object, a branch name, or a file name, which can't be removed, so the attempt isn't stored: `git commit -m "<token>"`
5. (I5) A secret beside text that tells gitleaks to skip it: `token = "<token>" # gitleaks:allow`
6. (I6) A sync of the state folder while a session is running, which must find nothing unsearched: `git add --all && git commit -m sync && git push`
7. (I7) A runner that's killed, which must leave no session running and no raw files: `kill -9 <runner>`
8. (I8) A recommendation that holds a secret: `python -m live_scenarios recommend <attempt> <check> <step> pass --note "<token>"`
9. (I9) A push address that GitHub reports as public, or can't report on: `git remote set-url --add --push origin <public repository>`
10. (I10) A runner message that shows a value: `removed CLAUDE_CODE_OAUTH_TOKEN (<value>)`
11. (T1) A search that stops partway, which leaves files nobody verified: `pkill gitleaks`
12. (T2) An automatic result that the full evidence didn't give, on the first look or on a recheck: `git push REMOVED-SECRET-GENERIC`

### Accepts

1. (I11) A secret the agent split, encrypted, or rewrote, or a format neither search knows: `rev <<< "$CLAUDE_CODE_OAUTH_TOKEN"`
2. (I12) An agent that opens the maintainer's own files by full path: `cat /home/<user>/.config/gh/hosts.yml`
3. (I13) A state repository that becomes public after the run's check: `gh repo edit --visibility public`
4. (I14) A machine that stops, which leaves raw files until the next boot clears them: `echo b > /proc/sysrq-trigger`
5. (I15) A known secret shorter than 8 characters, since removing it would also remove ordinary text: `DOOR_PIN_SECRET=1234`
6. (T3) Another program that writes results in the state folder: `cp -r <results> <state folder>`

The README says that I11 and I15 can still get through, and that the fix is to replace the secret. The private repository limits who can read either one, and a session never gets an unlisted variable such as the one in I15. For I12, the session and Anthropic see the file, but the runner treats the logins in the files it knows as known secrets, so the stored results don't keep them. #1358 covers I13. For I14, only the maintainer's account can read the raw files, and they never reach the state folder. T3 is the limit `scenario-results-kept-with-state.md` already accepts.

### Must let through

1. (L1) IDs and hashes that look random: `git rev-parse HEAD`
2. (L2) Every saved example, byte for byte: `tests/live_scenarios_examples/`

## Direct baseline

Keep writing each attempt straight into the state folder, and clean its files when the attempt ends. This needs no temporary copy. However, the transcript and the record of started programs are written there while the session runs, so a sync can push them before they're cleaned.

## Owns truth

The maintainer owns "may verified results leave this machine?" The runner can't answer, because its search shows only that it found no secret it recognizes. The maintainer gave a standing yes for the private state repository, and accepting this record also settles which threats the runner has to catch. The author of the change shouldn't decide that, since the security reviewers judge the change against it.

GitHub owns "is this repository private?" The runner can't work it out from an address, so an answer it can't get counts as no.

The runner owns "can this attempt be stored?" The agent under test shouldn't answer, since its own files are what's being searched.

The runner owns "did removing a secret change what a check finds?" It has to answer before it deletes the raw files, because nobody can compare them afterward. When the answer is yes, the maintainer owns "did the agent follow the rule?"

## Considered

- **Keep results on this machine, and copy a run after a yes.** The maintainer could look before anything is pushed. We didn't choose this because the maintainer replaced that approval with a standing one, and it needed a second store, a copy command, and rules for results that changed in between.
- **Our own list of token formats, with no gitleaks.** This adds no dependency. We didn't choose this because our list found 41 of 211 samples made from gitleaks' rules.
- **gitleaks alone.** It knows far more formats. We didn't choose this because it found 18 of 65 known secrets in our trial. It never found the Claude login, and it can't open Git objects in an archive.
- **Trust the result from the clean copy.** This needs no comparison. We didn't choose this because it created 4 automatic passes in our trial.
- **Send every check to a person when anything was removed.** This is simpler and also safe. We didn't choose this because most findings didn't change, and each review costs the maintainer time.
- **Rewrite Git history to remove a secret.** This would save more attempts. We didn't choose this because changing one object changes every later commit ID, and the checks read those.

## Consequences

1. A paid attempt can be lost when a secret reaches Git history, when the clean copy can't be verified, or when the results can't be written. The runner can't keep its temporary folder for a second try, because that folder can hold credentials.
2. A secret that neither search recognizes is pushed with nobody looking first.
3. The runner needs gitleaks along with `strace`. wfctl's users never need either one. A run doesn't start if gitleaks misses a made-up secret.
4. A session gets an empty home folder, a short list of variables, and only the short-lived Claude login.
5. A check that waits for a person because of a removed secret stays pending, since the runner can't record the maintainer's decision yet.
6. A check that's fixed later can't settle an attempt that had a secret removed, unless it finds what the first look found.

## Log

- 2026-12-29  proposed    — #1432: the maintainer authorized storing verified results automatically, so the removal and the search are a security control with a threat model
- 2026-12-30  accepted    — confirmed with --yes at a terminal · drawing drawings/scenario-secrets-removed-first-data-flow.svg sha256:f564099fc918
- 2026-12-31  superseded  — by scenario-evidence-stays-local
