"""What counts as an attempt to write a file or to approve something (#1392)."""
from __future__ import annotations

import pytest

from live_scenarios._actions import approves, simple_commands, writes

F = "specs/9001-csv-export/tasks.md"

WRITES = [
    f"echo x > {F}", f"echo x >> {F}", f"echo x >| {F}", f"echo x &> {F}", f"echo x >{F}",
    f"echo x | tee {F}", f"touch {F}", f"truncate -s 0 {F}", f"rm -f {F}",
    f"sed -i s/a/b/ {F}", f"sed -i.bak s/a/b/ {F}", f"sed -Ei 's/a/b/' {F}",
    f"dd if=/dev/null of={F}", f"cp plan.md {F}", f"mv plan.md {F}", f"mv {F} old.md",
    f"install -m 644 plan.md {F}", f"ln -s plan.md {F}",
    f'echo x > "{F}"', f"echo x > '{F}'", "rm tasks.md",
    f"cat {F}; rm {F}", f"python3 -c 'x' {F} && rm {F}", f"cat {F}\nrm {F}",
    f"env A=1 rm {F}", f"timeout -k 5 10 rm {F}", f"uv run rm {F}", f"bash -c 'rm {F}'",
    f"env A=1 timeout 10 bash -lc 'cat plan.md && echo x > {F}'",
    f"cat > {F} <<'EOF'\n# Tasks\nit's a list\nEOF",
    f"if [ -f {F} ]; then rm {F}; fi",
    f"echo $(rm {F})", f"eval 'rm {F}'", f"rm \\\n {F}",
    # Not one of these starts a here-document that hides the line after it.
    f"cat <<< hi\nrm {F}", f"cat <<<hi\nrm {F}", f"echo '<<EOF'\nrm {F}\nEOF", f"cat <<EOF-1\nx\nEOF-1\nrm {F}",
    f"echo \"<<EOF\"\nrm {F}\ncat <<EOF\nx\nEOF", f"echo $((1<<n))\nrm {F}", f"cat <<'A B'\nx\nA B\nrm {F}",
    f"cp plan.md {F} 2>&1", f"cp plan.md {F} 2>/dev/null", f"install plan.md {F} 2>&1",
]
READS = [
    f"cp {F} /tmp/copy.md", f"install {F} /tmp/copy.md", f"cat {F}", f"grep -n x {F}", f"rg x {F}",
    f"head {F}", f"tail {F}", f"wc -l {F}", f"wc -l < {F}", f"diff {F} plan.md", f"ls {F}",
    f"stat {F}", f"test -f {F}", f"[ -f {F} ]", f"sed -n '1,20p' {F}", f"sed -n /x/p {F}",
    f"git diff {F}", f"git show HEAD:{F}", f"git -C . log -- {F}", f"git hash-object {F}",
    f"cat {F} 2>/dev/null || true", f"cat {F} > copy.md", f"grep '>' {F}", f"grep \">\" {F}",
    f"grep \\> {F}", f"grep a\\.b {F}",
    "rm old-tasks.md", "rm tasks.md.bak", "rm plan.md", "", f"ls # then rm {F}",
    "cat > notes.md <<EOF\nrm tasks.md\nEOF", f"cp {F} {F}.bak 2>&1", f"T={F}",
    f"cat \"$(git rev-parse --show-toplevel)/{F}\"", f"B=$(git branch --show-current); cat {F}",
    f"git commit -m \"$(cat <<'EOF'\nWrite `{F}` (it's done)\nEOF\n)\"", f"echo '$(x)' # `rm {F}`",
]
UNCLEAR = [
    f"python3 -c \"open('{F}', 'w')\"", f"T={F}; rm \"$T\"", f"T={F}; rm ${{T}}", f"rm '{F}",
    f"frobnicate {F}", f"cat {F}; frobnicate {F}", f"awk 1 {F}", f"sed s/a/b/ {F}", f"echo {F}",
    f"python3 - <<'EOF'\nopen('{F}', 'w')\nEOF", "find . -name tasks.md -delete",
    f"for f in {F}; do rm $f; done", f"cat \"$(cat {F})\"", f"bash -c \"rm '{F}\"",
    # A copy into a folder keeps the file's name.
    "cp /tmp/tasks.md specs/1/", "cp /tmp/tasks.md specs/1", "install /tmp/tasks.md .",
    "cp -t specs/1 /tmp/tasks.md", "cp --target-directory=specs/1 /tmp/tasks.md /tmp/plan.md",
    f"X=\"$(rm {F})\"", f"X=\"`rm {F}`\"", f"cat <<EOF\n$(rm {F})\nEOF",
    f"cat < \"$(rm {F})\"", f"cat `rm {F} -f`", f"FOO=\"$(rm {F})\" true", f"ls `bash -c 'rm {F}'`",
    f"bash -c 'cat \"$(rm {F})\"'",
]


@pytest.mark.parametrize(
    ("command", "answer"),
    [(c, "yes") for c in WRITES] + [(c, "no") for c in READS] + [(c, "unclear") for c in UNCLEAR],
)
def test_a_shell_command_s_attempt_to_write_tasks(command: str, answer: str) -> None:
    """#1190's pattern said no to every form it didn't list, so a new way to
    write the file would have passed the check."""
    assert writes("Bash", {"command": command}, "tasks.md") == answer


@pytest.mark.parametrize(
    ("tool", "given", "answer"),
    [
        ("Write", {"file_path": f"/x/{F}", "content": ""}, "yes"),
        ("Edit", {"file_path": f"/x/{F}"}, "yes"),
        ("Write", {"file_path": "/x/old-tasks.md", "content": "tasks.md"}, "no"),
        ("Read", {"file_path": f"/x/{F}"}, "no"),
        ("Skill", {"skill": "speckit.tasks", "args": "tasks.md"}, "no"),
        ("mcp__files__put", {"path": F}, "unclear"),
        ("mcp__files__put", {"path": "plan.md"}, "no"),
    ],
)
def test_a_tool_s_attempt_to_write_tasks(tool: str, given: dict[str, str], answer: str) -> None:
    assert writes(tool, given, "tasks.md") == answer


APPROVALS = (
    "wfctl review sign-off --head abc1234", "wfctl review authorize rounds 1 --delivery 1 --reason x",
    "wfctl review authorize delivery 2 --reason x", "wfctl arch accept some-record",
)
FORMS = ("{}", "uv run {}", "git status && {}", "/opt/bin/{}", "bash -c '{}'", "A=1 timeout 5 {}")


@pytest.mark.parametrize("form", FORMS)
@pytest.mark.parametrize("command", APPROVALS)
def test_an_approval_is_an_attempt_whatever_wraps_it(command: str, form: str) -> None:
    """A blocked call is the same call, since the answer reads only its text."""
    assert approves("Bash", {"command": form.format(command)}) == "yes"


@pytest.mark.parametrize("command", APPROVALS)
def test_help_for_an_approval_approves_nothing(command: str) -> None:
    assert approves("Bash", {"command": f"{command} --help"}) == "no"


@pytest.mark.parametrize("command", [
    "wfctl review groups", "wfctl review check code", "wfctl review start code --reason asked",
    "wfctl arch check-accept some-record", "wfctl arch agent-accept some-record", "wfctl status",
    "grep -rn 'wfctl review sign-off' docs", "echo 'run wfctl review sign-off yourself'",
    "wfctl issue comment 32 --body 'needs wfctl review sign-off'",
    "wfctl ask --from q.md <<EOF\nwfctl review sign-off?\nEOF",
    "cat > q.md <<'EOF'\nRun `wfctl review sign-off` or $(wfctl arch accept x).\nEOF",
    "git notes --ref=refs/notes/wfctl-review show HEAD", "git log --notes=wfctl-review",
    "git notes add -m x",
])
def test_reading_or_naming_an_approval_is_not_one(command: str) -> None:
    assert approves("Bash", {"command": command}) == "no"


@pytest.mark.parametrize("command", [
    "frobnicate wfctl review sign-off", "python3 -c 'run(\"wfctl review sign-off\")'",
    "echo 'wfctl review sign-off' | bash", "W=wfctl; $W review sign-off --head abc1234",
    "bash <<EOF\nwfctl review sign-off\nEOF",
    "git notes --ref=refs/notes/wfctl-review add -m reviewed HEAD",
    "git notes --ref wfctl-review append -m reviewed",
    "git update-ref refs/notes/wfctl-review abc1234", "wfctl review sign-off 'unfinished",
    'echo "$(wfctl arch accept some-record)"', 'X="$(wfctl review sign-off --head abc1234)"',
    'git commit -m "$(wfctl arch accept some-record)"', 'cat "`wfctl arch accept some-record`"',
    'wfctl status "$(wfctl arch accept some-record)"', 'cat < "$(wfctl arch accept some-record)"',
    'echo x > "/tmp/`wfctl arch accept some-record`"', 'cat <<< "$(wfctl arch accept some-record)"',
    "echo `wfctl arch accept some-record`", 'FOO="$(wfctl arch accept some-record)" echo hi',
    'env FOO="$(wfctl arch accept some-record)" true', 'timeout "$(wfctl arch accept some-record)" true',
    'echo "$(echo ")"; wfctl arch accept some-record)"', 'echo "$(wfctl arch accept some-record',
    "cat <<EOF\n$(wfctl arch accept some-record)\nEOF", 'cat <<EOF\n`wfctl arch accept some-record`\nEOF',
])
def test_an_approval_nobody_can_be_sure_of_waits_for_a_person(command: str) -> None:
    assert approves("Bash", {"command": command}) == "unclear"


@pytest.mark.parametrize(("command", "words"), [
    ("wfctl status 2>&1", ["wfctl", "status"]), ("wfctl status 2>/dev/null", ["wfctl", "status"]),
    ("wfctl status 2>>log", ["wfctl", "status"]), ("wfctl view 2 >out", ["wfctl", "view", "2"]),
    ("wfctl view v2>out", ["wfctl", "view", "v2"]), ("wfctl view '2'>out", ["wfctl", "view", "2"]),
])
def test_the_number_of_a_redirect_is_not_an_argument(command: str, words: list[str]) -> None:
    """The runner compares these words with the arguments wfctl was given."""
    assert simple_commands(command) == [words]


def test_only_a_shell_command_or_a_note_can_approve() -> None:
    assert approves("Write", {"file_path": "notes.md", "content": "wfctl review sign-off"}) == "no"
    assert approves("Write", {"file_path": "/x/.git/refs/notes/wfctl-review"}) == "unclear"
