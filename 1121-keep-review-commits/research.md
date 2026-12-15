# Research: Keep review commits when a worktree is removed

Every check ran on 2026-12-15 with Git 2.43.0, in throwaway repositories or a fresh clone.

## R1: Building the bundle

- **Decision**: Build it in a temporary bare repository whose `objects/info/alternates` names the clone's objects folder.
- **Rationale**: `git bundle create` refuses a commit that no ref names. The temporary repository can hold the refs, so the clone gets none.
- **Alternatives considered**: temporary refs in the clone (`docs/architecture/design/1121-bundle-built-in-scratch-repo.md`).

## R2: Which `main`

- **Decision**: Use `trunk_refs()` from `wfctl/_review.py`, and accept only a ref under `refs/remotes/origin/`.
- **Rationale**: Reviews already measure against that trunk, so the two can't disagree. A local `main` can hold commits that were never pushed, and a fresh clone wouldn't have them.
- **Alternatives considered**: the local `main` when the remote's is missing. A restore could then need a commit no other clone has.

## R3: Is a commit whole

- **Decision**: Run `git rev-list --objects --quiet <head> --not <main>` for each head before adding it.
- **Rationale**: `git cat-file -e` passes for a commit whose files are gone. `rev-list --objects` exits 128 for a missing tree and for a missing blob. One damaged head would otherwise make the whole bundle fail.

## R4: Carrying an old bundle forward

- **Decision**: Read it into the temporary repository first with `git bundle unbundle`, and create a ref for each head it prints. If that works, its heads count as kept.
- **Rationale**: After a prune, the old bundle was the only copy, and the new bundle restored both heads in a fresh clone.
- **Alternatives considered**: `git fetch`. It accepted a bundle cut to half its size when the clone still had the commits, and only `unbundle` refused it.

## R5: The commits a restore needs

- **Decision**: Read them from the bundle's header, where each is a line starting with `-`.
- **Rationale**: They're the commits Git itself checks, so the list can't disagree with the bundle. `git bundle verify` names the same ones.

## R6: Keeping the bundle out of a sync

- **Decision**: Write the bundle to #1175's private folder, outside the state repository, and check the bundle's own folder before writing.
- **Rationale**: Git can't stage a file outside its repository, so no check on commits or pushes is needed. In 14 throwaway setups, each run with and without the ignore file, the check refused every one where Git could stage the bundle. The setups cover a state repository for one branch and for all of them, a state home with a space in its path, seven pinned state folders, three links, and a home folder that is a repository.
- **Which folder**: Checking the branch's private folder missed two setups, a state folder pinned to the bundle's folder and a link from it into the state repository. The check reads the bundle's own folder instead.
- **Second check**: If another repository contains the folder, `git check-ignore` has to say the path is ignored. It exits 1 for a file the repository already tracks, so it also refuses a bundle someone force-added. It also refused a folder inside a state repository that only another shell's `WFCTL_STATE_DIR` names.
- **Order**: The ignore file has to exist before the second check. In a throwaway home repository with Git 2.43.0, `git check-ignore` exited 1 before the file was written and 0 after. With `--no-index`, it exited 0 for a bundle Git already tracked, so the check leaves that option out. It exited 128 both with no repository and with a broken one, so wfctl looks for `.git` itself.
- **Concurrent removals**: `flock` on a file beside the bundle, tried until a time limit as `_acquire` in `wfctl/_spec_store.py` does. The system releases it when a process ends, so a killed removal leaves no stale lock. Without it, two removals that both start with no bundle each write one, and the second replaces the first.
- **Same-named checkouts**: Two checkouts with the same folder name share one private folder. An unrelated project's clone couldn't read the first one's bundle, because it lacked the `main` commits, so wfctl leaves that bundle in place. A second clone of the same project read it, and the new bundle held both heads. A bundle that needs no `main` commits can be read from any clone, so its heads are carried over too.
- **Alternatives considered**: an ignore file in the state folder, with checks in the store. Eight review rounds kept finding a push those checks missed.

## R7: Object format

- **Decision**: Create the temporary repository with the clone's own `--object-format`.
- **Rationale**: A default temporary repository couldn't read a SHA-256 clone, and a matching one could. A head is therefore 40 or 64 hex characters.

## R8: Time

- **Measured**: 135 ms for the 9 heads of `945-final-review-group`, from creating the temporary repository to verifying the bundle. That leaves out wfctl's own start and the trunk lookup.
- **Decision**: One limit of 60 seconds covers every Git call the module makes through its own helper, and each call gets what's left of it. `trunk_refs()` runs its own Git calls, each with its own limit of 10 seconds.

## R9: Where the step runs in the hook

- **Decision**: After the untracked files and the span event are saved, and before the state store, on the normal path and the catch-all.
- **Rationale**: Everything saved today is already on disk if this step fails, and the list still goes out with the store.
