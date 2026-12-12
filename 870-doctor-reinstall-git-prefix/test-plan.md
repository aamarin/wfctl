# Test plan: doctor prints a reinstall command uv can parse for a Git install

Route: no-spec
Depth: light

## Inputs

| Input | Identity |
| --- | --- |
| issue #870 | 90e56b0433c5266b0068316e0b844eef4e89ce6a |
| docs/architecture/testing-policy.md | 2bd8277a1e642a19b5527aa39453c201d38ba3f1 |
| docs/reference.md | e3b37f44bb6846c19fbd98e727f13d617a4b97fd |
| README.md | 57f3c44fd2b85df34be69c112dc0c35b210bb0b2 |
| docs/architecture/design/install-origin-parsed-once.md | c73cc825c7ebb962c5304ed7ae4e3403663c294d |

## Policy

`docs/architecture/testing-policy.md` applies. The change fixes commands that
`wfctl doctor` prints for a user to run, so it commits a failing test that
reproduces the bug before the fix. No exemption is claimed.

## Obligations

| ID | Source | Expected outcome | Level | Disposition | Cases |
| --- | --- | --- | --- | --- | --- |
| O1 | issue #870, What happens; docs/reference.md | A Git install behind its branch prints `reinstall: uv tool install --force git+<url>` | unit | planned | C1, C3, C5 |
| O2 | issue #870, Cause; docs/reference.md | A Git install behind a newer release prints `upgrade: uv tool install --upgrade git+<url>` | unit | planned | C1, C3, C5 |
| O3 | issue #870, Fix (`{vcs}+{url}`) | The prefix is the VCS the install record names, not a fixed `git+`, so an `hg` record prints `hg+<url>` | unit | planned | C2 |
| O4 | issue #870, Fix; PEP 610 keeps the URL's own scheme | The URL keeps the scheme it was recorded with, so `https`, `ssh`, and `file` each print as `git+<that url>` | unit | planned | C2 |
| O5 | tests/test_doctor_version.py::test_every_remedy_names_the_fork_not_upstream | A fork's remedies still name the fork, now with the prefix | unit | reused | C3 |
| O6 | docs/reference.md, the `upgrade:` example | An install with no repository origin, such as an editable checkout or an index install, is told to upgrade from `git+https://github.com/aamarin/wfctl.git` | unit | planned | C4, C5 |
| O7 | tests/test_doctor_version.py::test_a_fork_asks_upstream_for_tags_and_the_fork_for_its_branch | `git ls-remote` still gets the URL as recorded, without the prefix, since git can't read `git+https` | unit | reused | C6 |
| O8 | issue #870, What happens | uv accepts the printed command | walkthrough | planned | C7 |
| O9 | PEP 610 (`vcs` is a required key of `vcs_info`); `_provenance.parse` docstring ("never raises") | A `vcs_info` with no `vcs`, or with a `vcs` that isn't a string, parses as unreadable instead of raising or printing a URL with no prefix | unit | withdrawn (replaced by O11: security review s1 and s2 found that an unreadable origin sends a fork's remedy to upstream) | C8 |
| O10 | testing-policy.md, Rules | Each test reproducing the bug fails before the fix | unit | planned | C1, C2, C4, C10 |
| O11 | tests/test_doctor_version.py::test_every_remedy_names_the_fork_not_upstream ("Never tell a fork user to install someone else's lineage"); security review s1 and s2 | A fork's `vcs_info` with no `vcs`, or a `vcs` that isn't a string, still names the fork in the remedy, with the URL as recorded, and never names upstream | unit | planned | C10 |

## Cases

| ID | Test | Shows | Fails before |
| --- | --- | --- | --- |
| C1 | new: tests/test_doctor_version.py, a Git install's `reinstall:` and `upgrade:` lines both name `git+https://github.com/aamarin/wfctl.git` | O1, O2, O10 | yes |
| C2 | new: tests/test_doctor_version.py, parametrized over `git` with `https`, `ssh`, and `file` URLs and `hg` with an `https` URL, the `reinstall:` line names `<vcs>+<url>` | O3, O4, O10 | yes |
| C3 | tests/test_doctor_version.py::test_drift_is_reported_with_both_commits_and_a_remedy, ::test_every_remedy_names_the_fork_not_upstream, and ::test_a_pinned_fork_is_told_to_upgrade_from_its_own_fork, changed so the expected remedy carries `git+` | O1, O2, O5 | |
| C4 | new: tests/test_doctor_version.py, an editable checkout on an older version is told `upgrade: uv tool install --upgrade git+https://github.com/aamarin/wfctl.git` | O6, O10 | yes |
| C5 | tests/test_doctor_version.py::test_report_invariants_hold_for_every_combination, changed so a printed remedy names `git+<expected>` | O1, O2, O6 | |
| C6 | tests/test_doctor_version.py::test_a_fork_asks_upstream_for_tags_and_the_fork_for_its_branch | O7 | |
| C7 | walkthrough: parse the printed requirement with uv, through `uv pip install --dry-run` since `uv tool install` has no dry run | O8 | |
| C8 | tests/test_provenance.py::test_a_file_this_process_cannot_use_is_unreadable_and_never_raises, changed to add two payloads, a `vcs_info` with no `vcs` and one with `"vcs": 5` | O9 | withdrawn (with O9) |
| C9 | supplemental: tests/test_provenance.py::test_only_a_repository_requirement_gains_a_vcs_prefix | gap G1 | |
| C10 | new: tests/test_doctor_version.py::test_a_fork_record_with_no_usable_vcs_still_names_the_fork, parametrized over a missing `vcs` and `"vcs": 5` | O11, O10 | yes |

## Failure families

| Family | Applies |
| --- | --- |
| P1 text check misses alternate forms | C2: ssh, file, and a second VCS are the forms a hardcoded `git+https` gets wrong |
| P2 silence reads as success | no: nothing is skipped or read as absent |
| P3 presence stands in for the condition | no: nothing counts or checks presence |
| P4 two components disagree | C5 and C6: the remedy and the branch query read the same URL, and only the remedy gets the prefix. C1 asserts the lines docs/reference.md shows |
| P5 gate trusts an input the actor can change | no: the line is printed, not used as a gate |
| P6 fallback inherits another's state | C4: the fallback remedy for an install with no origin. C10: a malformed fork record must not fall back to upstream |
| P7 shipped step can't be invoked | C7: uv parses the printed command |
| P8 second host behaves like the first | no: the line has no characters that bash and zsh read differently |
| P9 install leaves state behind | no: nothing installs |
| P10 hand-edited value crashes | C10: a `vcs` that is missing or isn't a string |
| P11 instructions contradict the code | C1: the asserted lines are the two examples in docs/reference.md |

## Escalations

- E1  The issue's Fix says a pinned install keeps its revision
      (`git+https://…@<rev>`). For a pinned build, doctor prints only the
      `upgrade:` line. Running `uv tool install --upgrade git+…@v0.13.0`
      reinstalls v0.13.0, so doctor would keep reporting the newer release and
      the command would never install it. README.md says to upgrade with no
      revision. Decides: maintainer. Held: no revision is appended, as today and
      as README.md shows.

## Assumptions

- uv and pip write `vcs_info.vcs` for every VCS install, as PEP 610 requires.
  A record without it keeps its URL as recorded (O11), which uv refuses, and
  isn't repaired.
- The URL in `direct_url.json` never carries the `<vcs>+` prefix, as PEP 610
  specifies. The plan doesn't test a record that does.

## Completion criteria

- C1, C2, C4, and C10 fail on the code before their fix and pass after it.
- C3, C5, and C6 pass after the fix.
- C7 ran, or the PR says it didn't.
- E1 is answered, or tracked as its own issue.

## Assessment

Pending: no assessor runs before code on this route (#878).

## Open clarifications

None.

## Implementation

Coverage: branch, `uv run pytest -q --cov=wfctl --cov-branch --cov-report=term-missing tests/test_doctor_version.py tests/test_provenance.py`, read against the changed lines

### Case evidence

| Case | Test | Evidence |
| --- | --- | --- |
| C1 | tests/test_doctor_version.py::test_both_remedies_for_a_git_install_carry_the_git_prefix | failed at b4ab3fe2: `AssertionError: assert 'reinstall:uvtoolinstall--forcegit+https://github.com/aamarin/wfctl.git' in '…reinstall:uvtoolinstall--forcehttps://github.com/aamarin/wfctl.git'`; passes at b01de843 |
| C2 | tests/test_doctor_version.py::test_the_prefix_is_the_recorded_vcs_and_the_url_keeps_its_scheme | failed at b4ab3fe2, all four parameters: for example `assert 'reinstall:uvtoolinstall--forcehg+https://hg.example.org/wfctl' in '…--forcehttps://hg.example.org/wfctl'`; passes at b01de843 |
| C3 | tests/test_doctor_version.py::test_drift_is_reported_with_both_commits_and_a_remedy, ::test_every_remedy_names_the_fork_not_upstream, ::test_a_pinned_fork_is_told_to_upgrade_from_its_own_fork | changed for O1, O2, O5: expected `uv tool install --force {URL}` and `--upgrade {URL}` became `git+{URL}`; passes at b01de843. ::test_installed_build_reads_a_vcs_install, ::test_installed_build_reads_a_fork, and ::test_a_pin_keeps_its_origin changed for O1: the expected `_Build` gained a fourth field, `git+{URL}` |
| C4 | tests/test_doctor_version.py::test_an_install_with_no_recorded_origin_upgrades_from_a_git_requirement | failed at b4ab3fe2: `AssertionError: assert 'upgrade:uvtoolinstall--upgradegit+https://github.com/aamarin/wfctl.git' in '…--upgradehttps://github.com/aamarin/wfctl.git'`; passes at b01de843 |
| C5 | tests/test_doctor_version.py::test_report_invariants_hold_for_every_combination | changed for O1, O2, O6: expected the squashed output to contain `{expected}`, now `git+{expected}`; passes at b01de843 |
| C6 | tests/test_doctor_version.py::test_a_fork_asks_upstream_for_tags_and_the_fork_for_its_branch | reused, unchanged; passes at b01de843 |
| C7 | walkthrough: `uv pip install --dry-run --no-deps git+https://github.com/aamarin/wfctl.git` in a scratch venv | not run: the agent's permission layer denied the command twice. The issue records the prefixed command installing 0.31.0 at 8abf24f. Asked of the maintainer in the PR body |
| C8 | tests/test_provenance.py::test_a_file_this_process_cannot_use_is_unreadable_and_never_raises | withdrawn with O9: failed at b4ab3fe2 and passed at 633c3b72, and 10c4339d removed its two payloads after the security review |
| C9 | tests/test_provenance.py::test_only_a_repository_requirement_gains_a_vcs_prefix | can't fail before: added by the gap analysis after beb0b64c committed `Origin.requirement`; passes at b01de843 |
| C10 | tests/test_doctor_version.py::test_a_fork_record_with_no_usable_vcs_still_names_the_fork | failed at 10c4339d, both parameters: `AssertionError: assert 'reinstall:uvtoolinstall--forcehttps://github.com/someone/wfctl.git' in '✓wfctl0.14.0—latest'`; passes at b01de843 |

### Gaps

| Gap | Where | Disposition |
| --- | --- | --- |
| G1 | wfctl/install/_provenance.py:63, the `else self.url` side of `Origin.requirement`, for a directory or wheel origin | supplemental case C9. After b01de843, C10 also takes this side through doctor, for a VCS record with no usable `vcs` |

The gap analysis ran again over b01de843's lines in `parse`. C10 takes both sides of the `isinstance(name, str)` check, and C1 takes the string side.
