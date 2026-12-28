## Goal

The maintainer sets once, during project configuration, where wfctl may store and send security findings. wfctl stores every sensitive artifact by that policy, whichever reviewer or workflow produced it, and reports when it can't verify or satisfy the policy. The agent never picks a destination or decides that one is private.

## Context

Currently, three different rules decide where a security finding goes, and only one of them is set by the maintainer:

1. `file_security_findings` in the trunk's `wfctl.json` decides whether the tracker may receive a finding (`security-findings-filing-opt-in.md`). wfctl reads it from the trunk and refuses when it can't, so the agent can't turn it on from its branch.
2. Nothing decides what syncs from the state dir. `wfctl store state` stages everything with `git add -A` and pushes it to the state repository's upstream, and `state-commit-needs-own-repo.md` says wfctl has no setting for that upstream.
3. On #1167, the agent decides per finding whether it goes to the tracker or to a private folder outside the state dir (`private-findings-stay-local.md`, still proposed).

This means the reviewer reports themselves are outside every rule, and this exposure predates #1167. On `main`, each security group report is written to `reviews/security/runs/<run>/<id>.md` in the state dir, and a code group report can hold security findings too, as can a report `wfctl relay` saves for a reviewer that couldn't write its own. `wfctl store state` pushes all of them, and the worktree removal hook runs the same store with no command typed. A user whose state repository has a public upstream publishes every security finding a review raises, fixed or not. Reports already pushed stay in that repository's history, so a policy that changes future writes doesn't remove them. PR #1174 doesn't change or fix this exposure.

#1167 introduced two regressions of its own, and neither reached `main`:

1. Earlier commits on the branch had the `resolving-engineering-findings` skill write an unfixed security finding's details into the handoff, which syncs with the state dir. At `1b99cc87` the handoff carries only a pointer with no details.
2. The branch then added a private folder outside the state dir for those details. It drew 8 review findings in two rounds, most of them about links and paths that point the agent's write back into the state repository, because the agent wrote the file itself and wfctl could check the location only afterward, at store time. The branch removed the folder in `b9e1b961`.

At `1b99cc87`, the skill files an unfixed security finding only where the trunk allows it, and otherwise gives the details to the maintainer in the conversation. Only the skill's text enforces that rule, so PR #1174 doesn't resolve security storage confidentiality. This issue does.

## Visualization

No drawing yet: the destinations and the checks between them are the design question, and the design pass draws them.

## Scope

Covers:

1. One trunk setting that extends `file_security_findings` and authorizes each destination separately: local only (the default), sync to one private push address, and filing in the tracker. The current `"file_security_findings": true` keeps working and means the tracker may receive findings.
2. wfctl, not the agent, writes every sensitive artifact to the local store, and decides what's sensitive by which command produced it: security group reports, relayed reports, findings a reviewer marks as security, and findings held for later.
3. Private sync that wfctl verifies before it sends anything. Sensitive reports go only to a state repository with one push address that GitHub confirms is private. If there's more than one address, or GitHub doesn't confirm it, wfctl keeps the reports local and says why.
4. A check on every push of the rest of the state. wfctl pushes it only when it can establish that no sensitive report goes with it, including one committed earlier, and otherwise refuses the push. #1121 will use the same check for its discarded review commits.
5. Replacing the interim rule from #1174, which holds an unfiled security finding for the maintainer, and the rejected private folder from `private-findings-stay-local.md`.

Doesn't cover:

1. Telling a security finding from an ordinary one by reading its text.
2. The disposition records in #1159, beyond storing them by this policy once they exist.
3. Syncing reports to more than one push address. We can reconsider it once someone shows a need that justifies the extra work.

Depends on nothing. #1174 removed the private folder and holds unfiled security findings for the maintainer until this issue lands.

## Decisions and constraints

Decided by the maintainer (2026-12-14, on #1174):

1. Local-only storage is the default, and any other destination needs the maintainer's explicit authorization.
2. Private remote sync stays available as an option.
3. Public disclosure, such as filing in a public tracker, is authorized separately from sync.
4. wfctl enforces the policy and reports when it can't verify or satisfy it. The agent doesn't assume a destination is private and doesn't authorize disclosure.

Decided by the maintainer (2026-12-15):

1. A remote counts as private only when GitHub confirms it. wfctl takes no declaration from the user, since an agent with a shell could write one and it goes stale if the repository becomes public.
2. Reports sync to one push address only. With more than one, an address can take the reports while another refuses them.
3. If wfctl can't establish that a push leaves sensitive reports out, it refuses the push.
4. wfctl pushes only to the exact address it verified, and never lets Git look the push addresses up again. If they changed since the check, it refuses the push, keeps the reports local, and says why.

Constraints:

1. Every layout: the main checkout and a worktree, attended and auto-approve, `WFCTL_STATE_DIR` pinned or not, and `XDG_STATE_HOME` inside a checkout.
2. The agent can edit the branch's `wfctl.json` and any file on the machine. The policy is read from the trunk, as the opt-in already is. A local declaration can't be fully protected from an agent with a shell, so the record states that gap the way `security-findings-filing-opt-in.md` states E3.
3. If the policy can't be read, or the remote can't be checked, no sensitive artifact leaves the machine, and the failure is not reported as success.
4. Review storage, `wfctl relay`, and the measurement capability read reports from the state dir today, so moving reports changes all three.

Verified: `store state` stages with `git add -A` and has no filter (`wfctl/session/_state_store.py`, 2026-12-14).
Verified: reviewer reports are written under the state dir, which this repository's state store tracks (`wfctl state-dir`, 2026-12-14).
Verified: `file_security_findings` is read only from the trunk (`trunk_security_findings` in `wfctl/_review.py`, 2026-12-14).
Assumed: GitHub's API reports a repository's visibility to `gh repo view --json visibility` for any remote the user can read. Not checked for a remote in an organization the user can't list.

## Acceptance criteria

- [ ] With no policy on the trunk, no security group report, relayed report, or held finding is staged by `wfctl store state` or pushed. Verified by a test that runs a store against a state repository with an upstream.
- [ ] With private sync authorized and one push address that GitHub confirms is private, `wfctl store state` sends this project's reports. Verified by a test.
- [ ] With private sync authorized but a remote wfctl can't verify, or more than one push address, `wfctl store state` keeps sensitive artifacts local and prints why. Verified by a test.
- [ ] If a push address lacks commits that hold old reports, including when it's the only push address, or wfctl can't tell, nothing is pushed, whatever the setting. Verified by a test.
- [ ] If the push addresses or Git's address rules change after wfctl's check, no report reaches an address wfctl didn't verify. Verified by a test that changes them while the push runs.
- [ ] A branch that turns on sync or filing in its own `wfctl.json` changes nothing. Verified by a test.
- [ ] `"file_security_findings": true` on the trunk still allows `wfctl issue create --security`. Verified by the existing opt-in tests.
- [ ] `wfctl check config` reports an invalid policy. Verified by a test.
- [ ] The resolving and review skills hand findings to wfctl and name no destination. Verified by `install-skills` and one exercised review run.
- [ ] `security-findings-filing-opt-in.md` and `state-commit-needs-own-repo.md` are amended, and the maintainer accepts them. A new record replaces `private-findings-stay-local.md`.

## References

- #1174: the review that found reports syncing, and the private folder this replaces.
- `docs/architecture/security-findings-filing-opt-in.md`: the opt-in this extends.
- `docs/architecture/state-commit-needs-own-repo.md`: the store rule that changes for sensitive artifacts.

## Changes since filing

2026-12-14: Context separates the reviewer report exposure that predates #1167 from the two regressions #1167 introduced, and says PR #1174 doesn't resolve confidentiality; Scope item 4 and the dependency line name the interim rule (https://github.com/aamarin/wfctl/issues/1175#issuecomment-7692237213).
2026-12-15: Report sync is limited to one push address that GitHub confirms is private, and syncing to several is out of scope. wfctl refuses a push when it can't establish that sensitive reports stay out of it. The open question about which remote counts as private is closed, and the acceptance criteria cover both the permitted and the refused pushes (https://github.com/aamarin/wfctl/issues/1175#issuecomment-7743929062).
2026-12-15: wfctl pushes only to the exact address it verified, with an acceptance criterion for addresses that change during a push (https://github.com/aamarin/wfctl/issues/1175#issuecomment-7744512527).