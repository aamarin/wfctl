# Feature Specification: Keep review commits when a worktree is removed

**Feature Branch**: `1121-keep-review-commits`
**Created**: 2026-12-15
**Status**: Draft
**Input**: Issue #1121 and `design.md`

## Clarifications

### Session 2026-12-15

- Q: If a head in the old bundle has reached `main` since, does the new bundle keep it? → A: No. It drops out and is listed as on `main`.
- Q: If no head needs keeping but the branch already has a bundle, what happens to it? → A: It stays as it is, and wfctl still updates the list.
- Q: What state does a head get when the clone has lost it but the old bundle still holds it? → A: Kept, since a restore still works.
- Q: If the new bundle can't be written, what state do the old bundle's heads get? → A: Kept if wfctl could read the old bundle, and not kept if it couldn't.

## User Scenarios & Testing _(mandatory)_

### User Story 1 - Read a commit a review saw after its worktree is gone (Priority: P1)

The maintainer is looking into a defect and wants to see exactly what a review read. The branch was rewritten after the review, and its worktree was removed weeks ago. They restore the branch's bundle in a clone of the repository and check out the commit the review recorded.

**Why this priority**: This is the outcome the issue asks for. Without it, a defect analysis can see that a review ran but not what it read.

**Independent Test**: Rewrite a reviewed commit, remove the worktree, and restore the bundle in a fresh clone that never had the commit.

**Acceptance Scenarios**:

1. **Given** a branch whose review read a commit the branch later dropped, **When** the worktree is removed, **Then** the branch's private folder holds a bundle with that commit, and Git accepts the bundle.
2. **Given** that bundle and a fresh clone of `main` that has none of the discarded commits, **When** the maintainer restores it, **Then** every kept head checks out at its original SHA.
3. **Given** a branch that was pushed but never merged, **When** its worktree is removed, **Then** its review heads are kept too, since the branch can be deleted later.
4. **Given** a branch whose review heads are all on `main`, **When** the worktree is removed, **Then** wfctl writes no bundle and prints nothing about one.

---

### User Story 2 - Tell a lost commit from one that was never there (Priority: P1)

The maintainer reads the branch's list of heads and sees what happened to each one: kept, already missing, not kept and why, or already on `main`.

**Why this priority**: A defect analysis that can't tell "lost" from "never existed" reaches wrong conclusions, and a failure nobody reports looks like a success.

**Independent Test**: Remove a worktree whose review records name one commit that exists and one that doesn't, and read the list.

**Acceptance Scenarios**:

1. **Given** a review head that's already gone from the clone, **When** the worktree is removed, **Then** the list marks it as missing, the other heads are still kept, and the removal goes ahead.
2. **Given** a bundle that can't be written, **When** the worktree is removed, **Then** wfctl prints why, the list marks those heads as not kept, and the removal goes ahead.
3. **Given** a clone where wfctl can't find `main` on the remote, **When** the worktree is removed, **Then** wfctl says it can't tell which commits a restore would need, marks the heads as not kept, and lets the removal go ahead.
4. **Given** a bundle and a clone that lacks a `main` commit it needs, **When** the maintainer restores it, **Then** the restore fails and names the missing commit, and that commit is on the list.

---

### User Story 3 - Keep discarded work private (Priority: P1)

A discarded commit held a credential. The maintainer syncs their state folder, and the bundle stays on their machine, outside that folder.

**Why this priority**: A bundle that reaches a remote could publish a credential or an unreleased security fix, and that can't be undone.

**Independent Test**: Make the state folder a repository with a remote, remove a worktree with a discarded commit, and read what reached the remote.

**Acceptance Scenarios**:

1. **Given** a state folder that syncs to a remote, **When** the removal stores it, **Then** the list of heads reaches the remote and the bundle doesn't.
2. **Given** the same folder, **When** the user stages everything in it with their own script, **Then** the bundle isn't staged.
3. **Given** the private folder's ignore file was deleted, **When** wfctl next writes a bundle, **Then** it restores the ignore file first.
4. **Given** a pinned state folder or a link that puts the bundle's folder inside the state repository, **When** the worktree is removed, **Then** wfctl writes no bundle, reports the heads as not kept with the reason, and the removal goes ahead.
5. **Given** a project that lets review reports sync to a private remote, **When** the state store runs, **Then** it sends no bundle.
6. **Given** a bundle someone copied to its usual path in the state repository, **When** the state store runs, **Then** it doesn't commit or push the bundle.

### Edge Cases

- The same branch name is removed twice, and Git pruned the first removal's commits in between. The bundle still holds both sets of heads.
- Two checkouts whose main folders have the same name share a private folder, and both remove a branch with the same name, one after the other or at the same time. Neither removal loses a commit the other one kept.
- The earlier bundle can't be read. wfctl leaves it in place, and reports its heads and the new ones as not kept, since it can't confirm that a restore works.
- The new bundle fails but the earlier one is readable. The earlier heads stay kept, and the new ones are reported as not kept.
- A head in the earlier bundle has reached `main` since. The new bundle leaves it out, and the list marks it as on `main`.
- A review run started but never finished. Its head is kept too, since a reviewer may have read it.
- A review group was removed from the configuration after it ran. Its heads are still kept.
- A run record is damaged, or its head isn't a commit SHA. wfctl says that it couldn't read a record, and handles the others.
- A commit is present but some of its files are gone. wfctl reports that head as not kept, and keeps the others.
- The removal is refused because the worktree holds unsaved work. wfctl writes no bundle and no list.
- The state folder isn't a Git repository. The bundle and the list are still written to their own folders.
- `WFCTL_STATE_DIR` gives every branch one state folder. Each branch still has its own bundle, and the shared list never gives another branch's head as missing when an earlier removal kept it.
- A home folder that is itself a Git repository contains the private folder. wfctl writes the bundle only if that repository ignores it.

## Requirements _(mandatory)_

### Functional Requirements

**Keeping commits**

- **FR-001**: When a worktree removal is allowed, wfctl MUST read the head of every review run recorded for the branch, finished or not, and whether or not its group is still configured.
- **FR-002**: wfctl MUST keep every one of those heads that `main` on the remote doesn't have, in one bundle in the branch's private folder, outside the state repository.
- **FR-003**: The bundle MUST leave out every commit that `main` on the remote already has, as of the clone's last fetch.
- **FR-004**: If every head is on `main`, or the branch has no review runs, wfctl MUST write no bundle, leave an existing one as it is, and print nothing about one. If the branch has review runs, it still writes the list.
- **FR-005**: If the branch already has a bundle, the new one MUST also hold every head the old one held that `main` on the remote still doesn't have, including heads the clone no longer has.
- **FR-006**: wfctl MUST replace an existing bundle only after Git accepts the new one and it holds every head it should. A failure before that leaves the old bundle unchanged.

**Reporting**

- **FR-007**: wfctl MUST write a list in the branch's state folder that gives each head one state: kept, missing, not kept, or on `main`. Kept means a bundle that wfctl could read holds the head after the removal, even if the clone has lost it. Missing means neither the clone nor a bundle has it.
- **FR-008**: The list MUST name the exact `main` commits a restore needs, and they MUST match the ones Git requires for the bundle.
- **FR-009**: A head marked not kept MUST carry a reason from a fixed set of codes. The list MUST NOT hold text copied from Git's output.
- **FR-010**: The list MUST NOT name the review group or run that read a head, or hold a full path on the machine.
- **FR-011**: wfctl MUST print how many heads were kept and where, which were missing, and how many weren't kept and why. Each outcome gets its own line, and a failure is never printed as a success.
- **FR-012**: When it keeps commits, wfctl MUST say that the file stays on the machine and can hold discarded code or credentials.
- **FR-013**: If a run record can't be read, wfctl MUST say so and still handle the others.

**Never blocking a removal**

- **FR-014**: No outcome of this feature may change whether the removal goes ahead. If a step takes longer than its time limit, wfctl treats it as a failure and reports it.
- **FR-015**: A removal that's refused MUST write no bundle and no list.
- **FR-016**: Everything the removal saves today MUST still be saved, whatever happens here.
- **FR-017**: The removal MUST NOT add, change, or delete a ref in the clone.

**Privacy**

- **FR-018**: No sync wfctl runs may include a bundle, whether a removal or `wfctl store state` starts it. That holds even if `sync_security_findings` is `true` and the remote is private.
- **FR-019**: wfctl MUST resolve every link in the bundle's folder, and write no bundle if the folder is inside the state repository or inside another Git repository that doesn't ignore it. It then reports the heads as not kept.
- **FR-020**: Only the user's own account may read the bundle and its folder.
- **FR-021**: The list of heads MUST sync with the rest of the state folder.
- **FR-022**: The feature MUST add no remote, no sync, and no push.
- **FR-024**: wfctl MUST use the private folder #1175 defines, through the same code, and add no second rule for where it is.

**Restoring**

- **FR-023**: The reference docs MUST say how to restore a bundle in another clone, what it needs, what Git prints when a commit is missing, and that a bundle can hold sensitive work.

## Key Entities

- **Review head**: the commit a review run recorded as the one it read.
- **Bundle**: one file for each branch, holding the kept heads and the commits leading up to them that `main` doesn't have.
- **Private folder**: the folder #1175 defines for files that stay on the machine, `$XDG_STATE_HOME/wfctl-private/<project>/<branch>`.
- **List of heads**: the record in the state folder, giving each head's state, the reason when it wasn't kept, and the `main` commits a restore needs.

## Success Criteria _(mandatory)_

### Measurable Outcomes

- **SC-001**: 100% of the heads marked kept check out at their original SHA in a fresh clone that never had them.
- **SC-002**: Every head in the branch's review records appears in the list once, with one state.
- **SC-003**: No bundle reaches a remote in any of the syncs the threat model lists as caught.
- **SC-004**: No failure in this feature stops a removal or loses anything the removal saves today.
- **SC-005**: A branch with 9 discarded heads adds less than 5 seconds to its removal.

## Validation Strategy _(mandatory)_

- A test for each acceptance scenario and each caught form in the threat model, in throwaway repositories with a throwaway state folder. No test removes a real worktree or reads the real state folder.
- `uv run wfctl verify --light` between fixes, and one full `uv run wfctl verify` before the PR.
- One removal in a throwaway repository, run by hand, with its output and time in the PR.

## Assumptions

- Pre-specify design context loaded from `design.md`.
- `docs/architecture/review-commits-kept-in-bundle.md` sets the boundary and the threat model. The maintainer approved moving the bundle to the private folder on 2026-12-15, and the file reads proposed until they run the accept command.
- #1175 and this feature share the code that works out the private folder. Whichever merges first adds it.
- The bundle is built in a temporary repository, which the maintainer approved on 2026-12-15 (`docs/architecture/design/1121-bundle-built-in-scratch-repo.md`).
- A commit that Git prunes while the worktree is still open is reported as missing. Saving commits earlier is out of scope.
- `main` means the trunk wfctl already measures reviews against, as it is on the remote.

## Out of Scope

- Syncing bundles.
- A command that restores a bundle, since Git's own fetch does it.
- Scanning commits for credentials.
- Deleting old bundles (#932).
- Heads that were pruned before this ships.
