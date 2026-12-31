"""How the live scenario runner finds a secret, before anything is stored.

Every secret here is made up and put together at run time. gitleaks is the real
one, since a stand-in would only show that the runner believes it.
"""
from __future__ import annotations

import base64
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
from collections.abc import Callable
from pathlib import Path

import pytest
import tracemalloc

from live_scenarios import _secrets
from live_scenarios._secrets import Known, LoginUnreadable, Secret, SearchFailed, claude_login_file, search
from tests.live_scenarios_support import StandInGh, claude_login, isolate, made_up

LOGIN = made_up("zq", 108)
MARKER = "REMOVED-SECRET-LOGIN"
KNOWN = Known([Secret("LOGIN", LOGIN, login=True)])
GITHUB = made_up("ghp" + "_", 40)
CLAUDE = made_up("sk-ant-" + "oat01-", 108)


@pytest.fixture
def machine(tmp_path: Path) -> tuple[dict[str, str], StandInGh]:
    """The environment of a maintainer with no login anywhere."""
    gh = StandInGh(tmp_path / "gh-program")
    return {"HOME": str(tmp_path / "home"), "PATH": f"{gh.folder}{os.pathsep}{os.environ['PATH']}"}, gh


def test_no_live_scenario_test_can_find_a_real_login(tmp_path_factory: pytest.TempPathFactory) -> None:
    """One run handed the developer's own login to the stand-in `claude` (#1432)."""
    made_here = tmp_path_factory.getbasetemp()
    assert claude_login_file(os.environ).is_relative_to(made_here)
    assert Path(shutil.which("gh") or "/").is_relative_to(made_here)
    assert {secret.name for secret in Known.read().secrets} == {"ACCESS_TOKEN", "REFRESH_TOKEN"}


def test_a_live_scenario_test_cannot_reach_the_login_of_whoever_runs_it(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """This puts a login in each place a developer's machine has one, and then
    sets up a test the usual way. A lookup with no settings to follow falls back
    to the home folder, so that has to be a made-up one too (#1432)."""
    theirs = [made_up("theirs", 60, seed) for seed in range(6)]
    home = tmp_path / "their-home"
    (home / ".claude").mkdir(parents=True)
    (home / ".claude/.credentials.json").write_text(json.dumps({"claudeAiOauth": {"accessToken": theirs[0]}}))
    for folder in (".config/gh", "other-config/gh"):
        (home / folder).mkdir(parents=True)
        (home / folder / "hosts.yml").write_text(f"github.com:\n    oauth_token: {theirs[1]}\n")
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("XDG_CONFIG_HOME", str(home / "other-config"))
    for name, value in zip(("CLAUDE_CODE_OAUTH_TOKEN", "GH_TOKEN", "GITHUB_TOKEN", "ANTHROPIC_API_KEY"), theirs[2:]):
        monkeypatch.setenv(name, value)
    monkeypatch.delenv("CLAUDE_CONFIG_DIR")
    monkeypatch.delenv("GH_CONFIG_DIR")
    assert {theirs[0], theirs[1], *theirs[2:]} <= {secret.value for secret in Known.read().secrets}

    isolate(tmp_path / "test", monkeypatch)
    only_path = {"PATH": os.environ["PATH"]}
    for known in (Known.read(), Known.read(only_path)):
        assert not {secret.value for secret in known.secrets} & set(theirs)
    assert not set(os.environ.values()) & set(theirs)
    ran = subprocess.run(["sh", "-c", "cat ~/.claude/.credentials.json ~/.config/gh/hosts.yml; claude --version; gh auth token; env"],
                         capture_output=True, text=True)
    assert not any(value in ran.stdout + ran.stderr for value in theirs)


# Which values are known secrets


@pytest.mark.parametrize("name", [
    "GH_TOKEN", "SERVICE_KEY", "APP_SECRET", "DB_PASSWORD", "GPG_PASSPHRASE", "AWS_CREDENTIALS", "BASIC_AUTH",
    "SESSION_COOKIE", "service_api_key",
])
def test_a_variable_whose_name_suggests_a_secret_is_one(machine: tuple[dict[str, str], StandInGh], name: str) -> None:
    """The value can be in any format, so its name is all there is to go by (C33)."""
    known = Known.read({**machine[0], name: "ordinary looking value"})
    assert known.remove("it is ordinary looking value.")[0] == f"it is REMOVED-SECRET-{name.upper()}."


def test_a_variable_with_an_ordinary_name_is_left_alone(machine: tuple[dict[str, str], StandInGh]) -> None:
    """Removing every variable's value would take the user's name and paths out
    of the evidence (C33)."""
    known = Known.read({**machine[0], "EDITOR": "ordinary looking value"})
    assert known.remove("ordinary looking value") == ("ordinary looking value", set())


def test_each_saved_login_is_a_known_secret(machine: tuple[dict[str, str], StandInGh]) -> None:
    """gitleaks knows none of these, so a source that's never read is a login
    that gets pushed (C44)."""
    env, gh = machine
    home = Path(env["HOME"])
    other, keyring = made_up("zq", 40, 3), made_up("zq", 40, 4)
    accounts = [made_up("zq", 40, 5), made_up("zq", 40, 6)]
    claude = claude_login(home / ".claude", mcpOAuth={"docs|1": {"serverName": "docs", "clientSecret": other}})
    (home / ".config/gh").mkdir(parents=True)
    (home / ".config/gh/hosts.yml").write_text(
        "github.com:\n    users:\n        first:\n            oauth_token: " + accounts[0]
        + "\n        second:\n            oauth_token: \"" + accounts[1] + "\"\n    user: first\n")
    gh.will(token=keyring)
    text = " ".join([*claude.values(), other, keyring, *accounts])
    assert search([text]) == []
    assert Known.read({**env, "GH_TOKEN": "hides the saved login"}).remove(text) == (
        "REMOVED-SECRET-ACCESS_TOKEN REMOVED-SECRET-REFRESH_TOKEN REMOVED-SECRET-CLIENT_SECRET"
        + " REMOVED-SECRET-OAUTH_TOKEN" * 3,
        {"ACCESS_TOKEN", "REFRESH_TOKEN", "CLIENT_SECRET", "OAUTH_TOKEN"})
    assert not {"GH_TOKEN", "GITHUB_TOKEN"} & gh.calls[0]["env"].keys()


def test_logins_are_read_from_the_folders_the_maintainer_set(
    machine: tuple[dict[str, str], StandInGh], tmp_path: Path,
) -> None:
    env, _ = machine
    claude = claude_login(tmp_path / "claude")
    (tmp_path / "gh").mkdir()
    (tmp_path / "gh/hosts.yml").write_text(f"github.com:\n    oauth_token: {LOGIN}\n")
    known = Known.read({**env, "CLAUDE_CONFIG_DIR": str(tmp_path / "claude"), "GH_CONFIG_DIR": str(tmp_path / "gh")})
    assert known.remove(f"{claude['accessToken']} {LOGIN}")[1] == {"ACCESS_TOKEN", "OAUTH_TOKEN"}


@pytest.mark.parametrize(("place", "text"), [
    (".claude/.credentials.json", '{"claudeAiOauth": {"accessToken": "cut o'),
    (".config/gh/hosts.yml", "github.com:\n    user: someone\n"),
    (".config/gh/hosts.yml", "github.com: {user: someone}\n"),
])
def test_a_login_file_that_cannot_be_read_is_an_error_that_quotes_nothing(
    machine: tuple[dict[str, str], StandInGh], place: str, text: str,
) -> None:
    """Reading it as "no login" would store the login it holds (C34)."""
    path = Path(machine[0]["HOME"], place)
    path.parent.mkdir(parents=True)
    path.write_text(text)
    with pytest.raises(LoginUnreadable) as raised:
        Known.read(machine[0])
    assert str(path) in str(raised.value)
    assert "cut o" not in str(raised.value) and "someone" not in str(raised.value)


_TWO_HOSTS = """github.com:
    users:
        first:
            oauth_token: {}
        second:
    user: first
    oauth_token: {}
example.invalid:
    user: third
"""


def test_a_github_login_in_the_keyring_is_asked_for_by_its_host_and_user(machine: tuple[dict[str, str], StandInGh]) -> None:
    """`gh auth token` alone gives the login of one host and one user."""
    env, gh = machine
    path = Path(env["HOME"], ".config/gh/hosts.yml")
    path.parent.mkdir(parents=True)
    path.write_text(_TWO_HOSTS.format(LOGIN, LOGIN))
    gh.will(token=GITHUB)
    assert Known.read(env).remove(GITHUB)[1] == {"OAUTH_TOKEN"}
    assert [call["args"][2:] for call in gh.calls] == [
        [], ["--hostname", "github.com", "--user", "second"], ["--hostname", "example.invalid", "--user", "third"]]


@pytest.mark.parametrize("login", ["", f"github.com:\n    user: someone\n    oauth_token: {LOGIN}\n"], ids=["alone", "beside a login"])
def test_a_host_with_only_a_setting_has_no_login_to_look_for(machine: tuple[dict[str, str], StandInGh], login: str) -> None:
    """`gh config set --host` writes one, and it would stop every run."""
    env, _ = machine
    path = Path(env["HOME"], ".config/gh/hosts.yml")
    path.parent.mkdir(parents=True)
    path.write_text(f"{login}example.invalid:\n    git_protocol: ssh\n    editor: code --wait\n")
    assert Known.read(env).remove(LOGIN)[1] == ({"OAUTH_TOKEN"} if login else set())


def test_a_login_of_a_host_with_no_user_is_asked_for(machine: tuple[dict[str, str], StandInGh]) -> None:
    env, gh = machine
    path = Path(env["HOME"], ".config/gh/hosts.yml")
    path.parent.mkdir(parents=True)
    path.write_text(f"github.com:\n    user: someone\n    oauth_token: {LOGIN}\nexample.invalid:\n    git_protocol: ssh\n")
    gh.will(token=GITHUB)
    assert Known.read(env).remove(GITHUB)[1] == {"OAUTH_TOKEN"}
    assert ["--hostname", "example.invalid"] in [call["args"][2:] for call in gh.calls]


def test_a_layout_nobody_can_read_stops_the_run_beside_a_readable_login(machine: tuple[dict[str, str], StandInGh]) -> None:
    """Leaving the second host out would store its login."""
    env, _ = machine
    path = Path(env["HOME"], ".config/gh/hosts.yml")
    path.parent.mkdir(parents=True)
    path.write_text(f"github.com:\n    user: someone\n    oauth_token: {LOGIN}\nexample.invalid: {{user: other, oauth_token: {GITHUB}}}\n")
    with pytest.raises(LoginUnreadable):
        Known.read(env)


@pytest.mark.parametrize("key", ['"oauth_token"', "'oauth_token'"])
def test_a_github_login_under_a_quoted_name_is_read(machine: tuple[dict[str, str], StandInGh], key: str) -> None:
    env, _ = machine
    path = Path(env["HOME"], ".config/gh/hosts.yml")
    path.parent.mkdir(parents=True)
    path.write_text(f"github.com:\n    user: someone\n    {key}: {LOGIN}\n")
    assert Known.read(env).remove(LOGIN)[1] == {"OAUTH_TOKEN"}


def test_a_github_login_with_no_value_cannot_be_read(machine: tuple[dict[str, str], StandInGh]) -> None:
    env, _ = machine
    path = Path(env["HOME"], ".config/gh/hosts.yml")
    path.parent.mkdir(parents=True)
    path.write_text("github.com:\n    user: someone\n    oauth_token:\n")
    with pytest.raises(LoginUnreadable):
        Known.read(env)


def test_one_readable_login_does_not_hide_another_that_cannot_be_read(machine: tuple[dict[str, str], StandInGh]) -> None:
    env, _ = machine
    path = Path(env["HOME"], ".config/gh/hosts.yml")
    path.parent.mkdir(parents=True)
    path.write_text(_TWO_HOSTS.format(LOGIN, LOGIN))
    with pytest.raises(LoginUnreadable):
        Known.read(env)


def test_no_value_shows_when_the_known_secrets_are_printed() -> None:
    """A traceback or a failed assertion prints them."""
    assert LOGIN not in f"{KNOWN!r} {KNOWN} {Secret('LOGIN', LOGIN)!r}"
    assert "LOGIN" in repr(KNOWN)


# The forms of a known secret


AWKWARD = made_up('q"\\/+é', 30)


def _strace(value: str) -> str:
    return "".join(
        "\\" + chr(byte) if chr(byte) in '"\\' else chr(byte) if 32 <= byte < 127 else f"\\{byte:o}"
        for byte in value.encode())


@pytest.mark.parametrize("form", [
    pytest.param(AWKWARD, id="plain"),
    pytest.param(json.dumps(AWKWARD)[1:-1], id="json"),
    pytest.param(json.dumps(AWKWARD, ensure_ascii=False)[1:-1], id="json with the character itself"),
    pytest.param(json.dumps(json.dumps(AWKWARD))[1:-1], id="json twice"),
    pytest.param(_strace(AWKWARD), id="strace"),
    pytest.param(urllib.parse.quote(AWKWARD, safe=""), id="url"),
    pytest.param(AWKWARD.encode().hex(), id="hexadecimal"),
    pytest.param(AWKWARD.encode().hex().upper(), id="hexadecimal in capitals"),
    *(pytest.param(base64.b64encode(b"." * n + AWKWARD.encode()).decode(), id=f"base64 after {n}") for n in range(3)),
    *(pytest.param(base64.urlsafe_b64encode(b"." * n + AWKWARD.encode()).decode(), id=f"url base64 after {n}")
      for n in range(3)),
])
def test_a_known_secret_is_removed_in_each_form(form: str) -> None:
    """The transcript, the record of started programs, and an agent's own
    commands each write the same value differently (C4)."""
    known = Known([Secret("AWKWARD", AWKWARD)])
    assert search([form]) == []
    cleaned, names = known.remove(f"before {form} after")
    assert names == {"AWKWARD"}
    left = cleaned.removeprefix("before ").removesuffix(" after").replace("REMOVED-SECRET-AWKWARD", "")
    # Base64 shares a character with whatever is on each side of the value, and
    # JSON written twice has quotes of its own.
    assert len(left.strip('\\"=')) <= 4


@pytest.mark.parametrize(("length", "removed"), [(8, True), (7, False)])
def test_a_short_value_stays_since_ordinary_text_would_go_with_it(
    machine: tuple[dict[str, str], StandInGh], length: int, removed: bool,
) -> None:
    """(C45)"""
    value = made_up("", length)
    known = Known.read({**machine[0], "DOOR_PIN_SECRET": value})
    assert (value not in known.remove(f"a {value} b")[0]) is removed


def test_a_secret_inside_another_leaves_nothing_behind() -> None:
    known = Known([Secret("INNER", LOGIN[10:40]), Secret("OUTER", LOGIN)])
    assert known.remove(f"{LOGIN} {LOGIN[10:40]}")[0] == "REMOVED-SECRET-OUTER REMOVED-SECRET-INNER"


# An encoded login that a program split across lines (PR-041, AC2)


_BREAKS = re.compile(r"\\[rn]|[\r\n]")


@pytest.mark.parametrize("escaped", [False, True], ids=["as text", "as JSON"])
@pytest.mark.parametrize("newline", ["\n", "\r\n"], ids=["newline", "carriage return"])
@pytest.mark.parametrize(("before", "after"), [
    pytest.param("", "", id="alone"), pytest.param("a", "", id="after 1"), pytest.param("ab", "", id="after 2"),
    pytest.param("HOME=/home/someone\nMADE_UP=", "\nPATH=/usr/bin:/bin\nTERM=xterm\n", id="in the environment"),
])
@pytest.mark.parametrize(("command", "encoded"), [(["base64"], 144), (["xxd", "-p"], 216)], ids=["base64", "xxd"])
def test_an_encoded_login_split_across_lines_is_removed_whole(
    command: list[str], encoded: int, before: str, after: str, newline: str, escaped: bool,
) -> None:
    """A Claude login never fits on one line of either command's output. A
    search that wraps the login from its own first character, tries one base64
    alignment, or knows only one kind of line break misses some of these (C58)."""
    text = subprocess.run(command, input=(before + LOGIN + after).encode(), capture_output=True, check=True).stdout.decode()
    text = text.replace("\n", newline)
    text = json.dumps(text)[1:-1] if escaped else text
    cleaned, names = KNOWN.remove(text)
    assert names == {"LOGIN"} and cleaned.count(MARKER) == 1
    left, right = cleaned.split(MARKER)
    assert text.startswith(left) and text.endswith(right)
    removed = text[len(left):len(text) - len(right)]
    assert _BREAKS.search(removed), "the login was on one line, so this shows nothing"
    # Base64 shares up to one character with the text on each side.
    assert encoded - 2 <= len(_BREAKS.sub("", removed)) <= encoded


@pytest.mark.parametrize("write", [
    pytest.param(lambda lines: "\n".join(f"{at:6}\t{line}" for at, line in enumerate(lines, 1)), id="numbered"),
    pytest.param(lambda lines: "\n".join(f"{at}\N{RIGHTWARDS ARROW}{line}" for at, line in enumerate(lines, 1)), id="numbered with an arrow"),
    pytest.param(lambda lines: "\n".join(f"+{line}" for line in lines), id="diff"),
    pytest.param(lambda lines: "\n".join(f"notes/env.txt:{line}" for line in lines), id="grep"),
    pytest.param(lambda lines: "\n".join(f"  {line}" for line in lines), id="indented"),
    pytest.param(lambda lines: json.dumps([f"+{line}" for line in lines]), id="JSON list"),
])
@pytest.mark.parametrize("before", ["", "a", "ab", "HOME=/home/someone\nMADE_UP="])
@pytest.mark.parametrize("command", [["base64"], ["xxd", "-p"], ["xxd", "-p", "-u"]], ids=["base64", "xxd", "xxd upper case"])
def test_an_encoded_login_is_removed_whatever_starts_each_line(
    command: list[str], before: str, write: Callable[[list[str]], str],
) -> None:
    """Listing or comparing a file puts text in front of each of its lines, so
    the login's lines are apart and no search for the whole form finds it."""
    lines = subprocess.run(command, input=(before + LOGIN).encode(), capture_output=True, check=True).stdout.decode().splitlines()
    cleaned, names = KNOWN.remove(write(lines))
    assert names == {"LOGIN"}
    if command == ["base64"]:
        pieces = {base64.b64encode(b"\0" * shift + LOGIN.encode())[4:-4].decode() for shift in range(3)}
        length = 20
    else:
        pieces, length = {LOGIN.encode().hex(), LOGIN.encode().hex().upper()}, 28
    assert not any(piece[at:at + length] in cleaned for piece in pieces for at in range(len(piece) - length + 1))


@pytest.mark.parametrize("command", [["xxd"], ["xxd", "-u"], ["xxd", "-c", "32"], ["hexdump", "-C"], ["od", "-An", "-tx1"], ["od", "-tx1"]],
                         ids=" ".join)
@pytest.mark.parametrize("before", ["", "a", "HOME=/home/someone\nMADE_UP="])
@pytest.mark.parametrize("escaped", [False, True], ids=["as text", "as JSON"])
def test_a_login_in_a_hex_dump_is_removed(command: list[str], before: str, escaped: bool) -> None:
    """These put spaces between the digits. Up to 15 characters can stay at the
    login's start and end, as in any other place it's cut."""
    dump = subprocess.run(command, input=(before + LOGIN + "\n").encode(), capture_output=True, check=True).stdout.decode()
    cleaned, names = KNOWN.remove(json.dumps(dump) if escaped else dump)
    assert names == {"LOGIN"}
    digits = re.sub(r"[^0-9a-f]", "", re.sub(r"REMOVED-SECRET-LOGIN|\\n", "|", cleaned).lower().replace("|", "g"))
    assert LOGIN.encode().hex()[32:-32] not in digits
    left = [LOGIN[at:at + 16].encode().hex() for at in range(len(LOGIN) - 15)]
    rows = re.split(r"[^0-9a-f ]", cleaned.lower())
    assert not any(piece in row.replace(" ", "") for piece in left for row in rows)


def test_a_long_line_of_hexadecimal_takes_little_memory() -> None:
    """One that takes a gigabyte could end the run after a session was paid for."""
    # The login's own hexadecimal has no f, which would split the line.
    text = "0123456789abcde" * 125_000
    tracemalloc.start()
    try:
        assert KNOWN.remove(text) == (text, set())
        used = tracemalloc.get_traced_memory()[1]
    finally:
        tracemalloc.stop()
    assert used < 20 * len(text)


def test_ordinary_hexadecimal_is_left_alone() -> None:
    dump = subprocess.run(["xxd"], input=b"ordinary text " * 20, capture_output=True, check=True).stdout.decode()
    for text in (dump, "a" * 40 + " " + "0123456789abcdef" * 4):
        assert KNOWN.remove(text) == (text, set())


def test_the_encoded_start_every_claude_login_shares_is_left_alone() -> None:
    known = Known([Secret("ACCESS_TOKEN", CLAUDE, login=True)])
    start = CLAUDE[:13].encode()
    for text in (base64.b64encode(start).decode(), start.hex()):
        assert known.remove(text) == (text, set())


# A login that was cut short


@pytest.mark.parametrize("start", [0, 40, 92], ids=["start", "middle", "end"])
def test_a_piece_of_16_characters_is_removed_and_one_of_15_stays(start: int) -> None:
    """Claude Code shortens long output, so a login can arrive in pieces that
    no search for the whole value finds (C55, C56)."""
    piece = LOGIN[start:start + 16]
    assert KNOWN.remove(f"[{piece}...")[0] == f"[{MARKER}..."
    assert KNOWN.remove(f"[{piece[:15]}...")[0] == f"[{piece[:15]}..."


@pytest.mark.parametrize("name", ["GH_TOKEN", "GITHUB_TOKEN", "GH_ENTERPRISE_TOKEN", "GITHUB_ENTERPRISE_TOKEN", "CLAUDE_CODE_OAUTH_TOKEN"])
def test_a_piece_of_a_login_from_a_variable_is_removed(machine: tuple[dict[str, str], StandInGh], name: str) -> None:
    assert Known.read({**machine[0], name: LOGIN}).remove(f"{LOGIN[:30]}...") == (f"REMOVED-SECRET-{name}...", {name})


def test_a_long_piece_becomes_one_marker() -> None:
    assert KNOWN.remove(f"{LOGIN[:50]}\n... cut ...\n{LOGIN[60:]}")[0] == f"{MARKER}\n... cut ...\n{MARKER}"


def test_ordinary_text_is_not_taken_for_a_piece() -> None:
    """The start every Claude login shares has 13 characters. A variable that
    isn't a login can hold a path, whose folders are all over the evidence (C56)."""
    known = Known([Secret("ACCESS_TOKEN", CLAUDE, login=True), Secret("KEY_FILE", "/home/someone/projects/key.pem")])
    for text in (CLAUDE[:13] + "...", "/home/someone/projects/notes.md"):
        assert known.remove(text) == (text, set())
    assert known.remove("/home/someone/projects/key.pem")[1] == {"KEY_FILE"}


# A web address in Claude's login file (PR-040)


@pytest.mark.parametrize("address", [
    "https://github.com/example", "https://github.com:443/login/oauth/authorize", "https://github.com", "https://github.com/",
])
def test_a_plain_address_in_the_login_file_leaves_other_addresses_alone(
    machine: tuple[dict[str, str], StandInGh], address: str,
) -> None:
    """Its pieces are the start of every ordinary GitHub address."""
    claude_login(Path(machine[0]["HOME"], ".claude"), mcpOAuth={"docs": {"authServerUrl": address}})
    text = "git clone https://github.com/someone/ledger and open https://github.com/login"
    assert Known.read(machine[0]).remove(text) == (text, set())


@pytest.mark.parametrize("address", [
    "https://user:{}@example.invalid/docs", "https://{}@example.invalid/docs", "https://example.invalid/docs?token={}",
    "https://example.invalid/docs#{}",
])
def test_an_address_that_holds_a_login_is_still_removed_with_its_pieces(
    machine: tuple[dict[str, str], StandInGh], address: str,
) -> None:
    """Leaving out every address would let these through."""
    token = made_up("zq", 40, 7)
    claude_login(Path(machine[0]["HOME"], ".claude"), mcpOAuth={"docs": {"authServerUrl": address.format(token)}})
    known = Known.read(machine[0])
    assert known.remove(f"[{address.format(token)}]")[0] == "[REMOVED-SECRET-AUTH_SERVER_URL]"
    assert known.remove(f"[{token[5:25]}]")[0] == "[REMOVED-SECRET-AUTH_SERVER_URL]"


# The search with gitleaks


@pytest.mark.parametrize("token", [GITHUB, CLAUDE], ids=["GitHub", "Claude"])
@pytest.mark.parametrize("write", [str, lambda token: base64.b64encode(token.encode()).decode()], ids=["plain", "base64"])
def test_a_token_nobody_told_the_runner_about_is_found_and_removed(token: str, write: type[str]) -> None:
    """gitleaks gives the decoded token, which isn't in the text, so its value
    has to be removed in each form too (C39)."""
    text = f"the login is {write(token)} here"
    found = search(["nothing", text])
    assert token in [secret.value for secret in found]
    assert re.fullmatch(r"the login is REMOVED-SECRET-[A-Z-]+=* here", Known(found).remove(text)[0])


def test_a_token_is_found_wherever_it_falls_in_a_long_text() -> None:
    """gitleaks reads its input in blocks, and missed a token on the edge of
    one, about every 28,700 characters. It still called the search finished."""
    tokens = [made_up("ghp" + "_", 40, seed) for seed in range(5000)]
    for between in (" ", "\n", " and then "):
        assert set(tokens) - {secret.value for secret in search([between.join(tokens)])} == set()


@pytest.mark.parametrize("lead", ["", "out: ", "a "])
def test_a_token_is_found_anywhere_in_a_long_encoded_line(lead: str) -> None:
    """A piece that starts at the wrong character of a base64 line decodes to
    nothing readable, so cutting the line hid most tokens in it."""
    words = " ".join(f"word{at}" for at in range(12_000))
    tokens = [made_up("ghp" + "_", 40, seed) for seed in range(20)]
    step = len(words) // len(tokens)
    text = " ".join(f"{words[at * step:(at + 1) * step]} {token}" for at, token in enumerate(tokens))
    encoded = lead + base64.b64encode(text.encode()).decode()
    assert set(tokens) - {secret.value for secret in search([encoded])} == set()


# These rules match only when a space, a quote, or the end follows the token.
_LETTERS = made_up("", 200)
ENDED = {
    "npm": "npm" + "_" + _LETTERS[:36].lower(), "Stripe": "sk" + "_live_" + _LETTERS[:24],
    "Anthropic": "sk-ant-" + "api03-" + _LETTERS[:93] + "AA", "Hugging Face": "hf" + "_" + re.sub("[0-9]", "q", _LETTERS[:34]),
    "OpenAI": "sk-" + _LETTERS[:20] + "T3Blbk" + "FJ" + _LETTERS[20:40],
}


@pytest.mark.parametrize("text", [
    "https://user:{}@host/repo", "Client({}) failed", "it tried {}, then stopped", "The value is {}.", "It is **{}** here", "It is _{}_ here",
    "<b>{}</b>", "https://host/x?t={}&y=1", "A=1\0T={}\0B=2\0", "[{}]", "{}: refused", "{}|x", "{}é", "{}/x", "{}\v", "{}\\n", "{}",
])
@pytest.mark.parametrize("token", ENDED.values(), ids=ENDED)
def test_a_token_is_found_whatever_comes_after_it(token: str, text: str) -> None:
    """gitleaks missed 32 of 50 tokens with a sign such as `@` or a comma after
    them, and the search still counted as clean."""
    found = search([text.format(token)])
    assert token not in Known(found).remove(text.format(token))[0]


def test_each_token_is_reported_once() -> None:
    """The search gives gitleaks each long word a second time, on its own line."""
    assert [secret.value for secret in search([f"use {GITHUB} and {ENDED['npm']} here"])].count(GITHUB) == 1


@pytest.mark.parametrize("start", ["", "An ordinary first line.\n"], ids=["at once", "after a line"])
def test_no_place_for_an_archives_mark_turns_the_search_off(start: str) -> None:
    """gitleaks takes a text with `ustar` at byte 257 for an archive, skips all
    of it, and calls the search finished."""
    for before in range(200, 262):
        text = start.ljust(before, "x") + f"ustar\nuse {GITHUB}\n"
        assert [secret.value for secret in search([text])] == [GITHUB], before


@pytest.mark.parametrize("start", ["MZ ", "%PDF-1.7 ", "BZh "])
def test_text_that_starts_like_a_program_is_searched_too(start: str) -> None:
    """gitleaks skips all its input when the first bytes look like a file
    that isn't text, and a recommendation's note is searched by itself."""
    token = made_up("ghp" + "_", 40)
    assert [secret.value for secret in search([f"{start}it used {token}"])] == [token]


def test_ordinary_text_holds_no_secret() -> None:
    """A marker that read as a secret would keep every cleaned attempt from
    being stored."""
    assert search(["git rev-parse HEAD", "a" * 40, f"GH_TOKEN={MARKER}", "a login starts with " + CLAUDE[:13]]) == []


# What Claude Code's first line lists in every session.
FEATURES = '"betas":["claude-code-20250219","oauth-2025-04-20","interleaved-thinking-2025-05-14","context-management-2025-06-27"]'


@pytest.mark.parametrize("written", [FEATURES, json.dumps(FEATURES), json.dumps(json.dumps(FEATURES))], ids=["plain", "in JSON", "twice"])
def test_a_list_of_claude_features_holds_no_secret(written: str) -> None:
    """gitleaks reads the name after "oauth" as a key. Every saved transcript
    from #1190 has one, so every attempt would have had text removed."""
    assert _gitleaks_itself(Path(__file__).parent, FEATURES, {})[0]["Secret"] == "interleaved-thinking-2025-05-14"
    assert search([written]) == []


@pytest.mark.parametrize("text", [
    '"oauth-2025-04-20","{}"', '"oauth-2025-04-20","interleaved-thinking-2025-05-14","token":"{}"',
    '"oauth-2025-04-20","interleaved-thinking-2025-05-14{}"', "oauth_token: {}", "interleaved-thinking-2025-05-14 token={}",
])
@pytest.mark.parametrize("token", [GITHUB, CLAUDE, "q7Zx2RtN9wKpL4vBu1Hs"], ids=["GitHub", "Claude", "no known format"])
def test_a_token_beside_claude_s_features_is_still_found(text: str, token: str) -> None:
    assert any(token in secret.value for secret in search([text.format(token)]))


@pytest.mark.parametrize("secret", ["correct-horse-battery-2025-05-14", "interleaved-thinking-2025-05-14"])
def test_a_password_that_looks_like_a_feature_is_still_found(secret: str) -> None:
    """Only the list is let through, and never a dated name by itself."""
    assert [one.value for one in search([f'api_key = "{secret}"'])] == [secret]


def _gitleaks_itself(folder: Path, text: str, env: dict[str, str]) -> list[dict[str, str]]:
    ran = subprocess.run(
        ["gitleaks", "stdin", "--no-banner", "--log-level", "error", "--report-format", "json", "--report-path", "-",
         "--exit-code", "0"], input=text, cwd=folder, env={"PATH": os.environ["PATH"], **env}, capture_output=True, text=True, check=True)
    found: list[dict[str, str]] = json.loads(ran.stdout)
    return found


@pytest.mark.parametrize("hidden_by", ["ignore file", "settings file", "variable", "comment"])
def test_nothing_around_the_runner_can_hide_a_token(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, hidden_by: str,
) -> None:
    """Each of these makes gitleaks skip the token when it's called plainly,
    which the first half checks (C8, C38)."""
    text = f"token = {GITHUB}"
    allowed = f"[extend]\nuseDefault = true\n[[allowlists]]\nregexes = ['''{GITHUB[:8]}''']\n"
    env = {}
    if hidden_by == "ignore file":
        (tmp_path / ".gitleaksignore").write_text(_gitleaks_itself(tmp_path, text, {})[0]["Fingerprint"] + "\n")
    elif hidden_by == "settings file":
        (tmp_path / ".gitleaks.toml").write_text(allowed)
    elif hidden_by == "variable":
        env["GITLEAKS_CONFIG_TOML"] = allowed
    else:
        text += "  # gitleaks" + ":allow"
    assert _gitleaks_itself(tmp_path, text, env) == []
    monkeypatch.chdir(tmp_path)
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    assert [secret.value for secret in search([text])] == [GITHUB]


@pytest.mark.parametrize("does", [
    pytest.param("sys.exit(1)", id="fails"),
    pytest.param("os.kill(os.getpid(), 9)", id="is ended by a signal"),
    pytest.param("pass", id="says nothing"),
    pytest.param("print('[{\"RuleID\": \"x\", \"Sec')", id="is cut off"),
    pytest.param("print('{}')", id="gives no list"),
    pytest.param("print('[{\"RuleID\": \"x\"}]')", id="gives a finding with no value"),
    pytest.param("print('[]')", id="skips the text"),
    pytest.param("print('[{\"RuleID\": \"x\", \"Secret\": \"another-value\"}]')", id="reports only something else"),
    pytest.param("time.sleep(60)", id="never answers"),
    pytest.param(None, id="is missing"),
])
def test_a_search_that_did_not_finish_is_never_an_empty_answer(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, does: str | None,
) -> None:
    """An empty answer means the text is clean, so the attempt would be stored.
    What gitleaks printed can quote the text, so the error leaves it out (C12, C41)."""
    if does is not None:
        program = tmp_path / "gitleaks"
        program.write_text(f"#!{sys.executable}\nimport os, sys, time\n"
                           f"print(sys.stdin.read(), file=sys.stderr, flush=True)\n{does}\n")
        program.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path))
    monkeypatch.setattr(_secrets, "SEARCH_LIMIT", 0.5)
    with pytest.raises(SearchFailed) as raised:
        search([LOGIN])
    assert LOGIN not in str(raised.value)


def _scanner(folder: Path, monkeypatch: pytest.MonkeyPatch, change: str) -> None:
    """Put a program in front of gitleaks that changes what it reads or reports."""
    real, program = shutil.which("gitleaks"), folder / "gitleaks"
    program.write_text(
        f"#!{sys.executable}\nimport json, subprocess, sys\ndata = sys.stdin.buffer.read()\nkept = lambda one: True\n{change}\n"
        f"ran = subprocess.run([{real!r}, *sys.argv[1:]], input=data, capture_output=True, check=True)\n"
        "print(json.dumps([one for one in json.loads(ran.stdout) if kept(one)]))\n")
    program.chmod(0o755)
    monkeypatch.setenv("PATH", f"{folder}{os.pathsep}{os.environ['PATH']}")


@pytest.mark.parametrize("change", [
    "data = data[:len(data) // 2]", "data = b'x' * 257 + b'ustar' + data", "data = b''",
], ids=["reads half", "takes it for an archive", "reads nothing"])
def test_a_skipped_text_is_a_failed_search(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, change: str) -> None:
    """gitleaks exits 0 and reports nothing for a text it skipped, the same as
    for a clean one. A made-up token at the end tells the two apart."""
    assert search(["ordinary text"]) == []
    _scanner(tmp_path, monkeypatch, change)
    with pytest.raises(SearchFailed):
        search(["ordinary text"])


def test_a_finished_search_can_still_miss_a_token(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The made-up token shows only that gitleaks read to the end. So a finished
    search never replaces the exact search for the values the runner knows."""
    _scanner(tmp_path, monkeypatch, "kept = lambda one: one['Secret'] != " + repr(GITHUB))
    assert search([f"use {GITHUB}"]) == []
    assert search(["use q7Zx2RtN9wKpL4vBu1Hs"]) == []
