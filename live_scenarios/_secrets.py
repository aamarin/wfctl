"""Finds and removes secrets in text.

gitleaks finds the token formats it knows. It misses most of the values this
machine keeps secret, and it reports a secret without removing it, so the search
for a value the runner knows is here.
"""
from __future__ import annotations

import base64
import bisect
import json
import os
import random
import re
import string
import subprocess
import tempfile
import time
import urllib.parse
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

SEARCH_LIMIT: float = 120
# How much longer a login has to last before a session starts, in seconds.
_LASTS = 60 * 60
# gitleaks reads its input in blocks, and misses a token on the edge of one. It
# ends a block at a blank line when one comes within about 25,000 bytes. So the
# text goes in as pieces with a blank line between them, and each piece repeats
# more of the one before than the longest private key.
_BLOCK, _REPEATED = 24_000, 8_000
_RULES = Path(__file__).resolve().parent / "gitleaks.toml"

_SECRET_NAME = re.compile("TOKEN|KEY|SECRET|PASSW|PASSPHRASE|CREDENTIAL|AUTH|COOKIE", re.I)
# Removing a shorter value would take ordinary text with it.
_SHORTEST = 8
# The start that every Claude login shares has 13 characters, so a mention of
# the format stays. Encoded, that start is 18 characters of base64 and 26 of
# hexadecimal, so a piece of either has to be longer.
_PIECE, _BASE64_PIECE, _HEX_PIECE = 16, 20, 28
# These hold a login too, and nothing else.
_LOGINS = ("CLAUDE_CODE_OAUTH_TOKEN", "GH_TOKEN", "GITHUB_TOKEN", "GH_ENTERPRISE_TOKEN", "GITHUB_ENTERPRISE_TOKEN")

# `base64` starts a new line every 76 characters and `xxd -p` every 60, so a
# login is on more than one. A transcript has the line breaks as JSON escapes.
_BREAK = r"(?:\\+[rn]|[\r\n])*"


class SearchFailed(Exception):
    """The search didn't finish, so nobody knows whether the text is clean."""


class NoLogin(Exception):
    """Claude has no login that would last for a whole session."""

    def __init__(self) -> None:
        super().__init__("Claude's login is missing or has less than an hour left. Open Claude Code and sign in again")


class LoginUnreadable(Exception):
    """A saved login exists and can't be read, so nobody can look for it."""

    def __init__(self, path: Path) -> None:
        super().__init__(f"{path} can't be read")


@dataclass(frozen=True)
class Secret:
    name: str
    value: str = field(repr=False)
    # A piece of a login is removed too. Another value can hold ordinary text,
    # such as a path, whose pieces are all over the evidence.
    login: bool = False


class _Pieces:
    """Finds each piece of a login that has `length` characters or more. With
    `spaced`, spaces between the characters don't hide it."""

    def __init__(self, length: int, forms: Iterable[tuple[str, str]], spaced: bool = False) -> None:
        self._length = length
        self._names = {form[at:at + length]: name for form, name in forms for at in range(len(form) - length + 1)}
        letters = "".join(sorted({letter for piece in self._names for letter in piece}))
        self._could_hold = re.compile(f"[{re.escape(letters)}{' ' if spaced else ''}]{{{length},}}") if letters else None
        self._spaced = spaced

    def remove(self, text: str, names: set[str]) -> str:
        if self._could_hold is None:
            return text
        return self._could_hold.sub(lambda run: "".join(self._without(run[0], names)), text)

    def _without(self, run: str, names: set[str]) -> Iterator[str]:
        text = run.replace(" ", "") if self._spaced else run
        # Where each character of `text` is in `run`.
        where = range(len(run)) if text == run else [at for at, one in enumerate(run) if one != " "]
        kept = at = 0
        while at <= len(text) - self._length:
            name = self._names.get(text[at:at + self._length])
            if name is None:
                at += 1
                continue
            names.add(name)
            yield run[kept:where[at]] + marker(name)
            at += 1
            while text[at:at + self._length] in self._names:
                at += 1
            at += self._length - 1
            kept = where[at - 1] + 1
        yield run[kept:]


class Known:
    """The secrets to look for. Printing it shows only their names."""

    def __init__(self, secrets: Iterable[Secret]) -> None:
        # One value can come from two places, and the first name for it stays.
        by_value: dict[str, Secret] = {}
        for secret in secrets:
            if secret.value not in by_value or secret.login and not by_value[secret.value].login:
                by_value[secret.value] = secret
        self.secrets = tuple(by_value.values())
        # The longest first, so a secret inside another leaves nothing behind.
        self._forms = sorted(
            ((form, pattern, secret.name) for secret in self.secrets for form, pattern in _forms(secret.value)),
            key=lambda one: -len(one[0]))
        logins = [secret for secret in self.secrets if secret.login and not _plain_address(secret.value)]
        # A listing or a diff puts text in front of each line of an encoded
        # login, so its lines are pieces with something in between.
        self._pieces = (
            _Pieces(_PIECE, [(secret.value, secret.name) for secret in logins]),
            _Pieces(_BASE64_PIECE, [(form, secret.name) for secret in logins for form in _as_base64(secret.value)]),
            # `xxd`, `hexdump -C`, and `od -tx1` put spaces between the digits,
            # and 16 bytes on each line.
            _Pieces(_HEX_PIECE, [(form, secret.name) for secret in logins for form in _as_hex(secret.value)], spaced=True),
        )
        names = sorted({marker(secret.name) for secret in self.secrets}, key=len, reverse=True)
        self._markers = re.compile("|".join(map(re.escape, names)) or "(?!)")

    def __repr__(self) -> str:
        return f"Known({', '.join(secret.name for secret in self.secrets)})"

    @classmethod
    def read(cls, env: Mapping[str, str] | None = None) -> Known:
        """The secrets on this machine now. Claude Code can renew its login
        during a session, so the runner reads them again after each one."""
        env = os.environ if env is None else env
        found = [*_claude_login(env), *_github_login(env), *(
            Secret(_marker_name(name), value, login=name in _LOGINS)
            for name, value in env.items() if _SECRET_NAME.search(name) and len(value) >= _SHORTEST)]
        # Removing `https://github.com` would change every GitHub address.
        return cls(secret for secret in found if not _ONLY_A_HOST.fullmatch(secret.value))

    def also(self, secrets: Iterable[Secret]) -> Known:
        return Known([*self.secrets, *secrets])

    def remove(self, text: str) -> tuple[str, set[str]]:
        """The text with a marker in place of each secret, and their names."""
        names = set()
        for form, pattern, name in self._forms:
            if pattern is None:
                if form not in text:
                    continue
                text = text.replace(form, marker(name))
            else:
                text, count = pattern.subn(marker(name), text)
                if not count:
                    continue
            names.add(name)
        for pieces in self._pieces:
            text = pieces.remove(text, names)
        return text, names

    def without_markers(self, text: str) -> str:
        """The text for a second search. gitleaks can report a marker, or an
        ordinary ID beside the word SECRET in one."""
        return self._markers.sub(_NO_SECRET, text)


# gitleaks reports nothing about it. A shorter word lets it read on to whatever
# comes next.
_NO_SECRET = "x" * 32


def marker(name: str) -> str:
    """A plain word, since a check reads brackets in a command as shell syntax."""
    return f"REMOVED-SECRET-{name}"


def without_any_marker(text: str) -> str:
    """The same as `Known.without_markers`, for a text whose markers can come
    from any attempt. A secret can touch a marker, so the whole word after
    its start is searched too."""
    return "\n\n".join([re.sub(marker("[A-Z0-9_-]*[A-Z0-9]"), _NO_SECRET, text), *re.findall(marker(r"([\w.-]+)"), text)])


def _marker_name(name: str) -> str:
    words = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name)
    return re.sub(r"[^A-Z0-9_-]", "_", words.upper())


def _forms(value: str) -> Iterator[tuple[str, re.Pattern[str] | None]]:
    """How the evidence can write `value`. A form that line breaks can split
    comes with a pattern that allows them."""
    once = json.dumps(value)[1:-1]
    as_is = {
        value, once, json.dumps(value, ensure_ascii=False)[1:-1], json.dumps(once)[1:-1], _as_strace(value),
        urllib.parse.quote(value, safe=""), urllib.parse.quote_plus(value),
    }
    for form in as_is:
        yield form, None
    for form in _as_base64(value) | _as_hex(value):
        if len(form) >= _SHORTEST:
            yield form, re.compile(_BREAK.join(map(re.escape, form)))


def _as_hex(value: str) -> set[str]:
    form = value.encode(errors="surrogateescape").hex()
    return {form, form.upper()}


def _as_base64(value: str) -> set[str]:
    """What's in front of a value shifts its base64, so there are three. The
    characters that also depend on the text around the value are left out."""
    raw, forms = value.encode(errors="surrogateescape"), set()
    for shift, first in ((0, 0), (1, 2), (2, 3)):
        form = base64.b64encode(b"\0" * shift + raw).decode()[first:(shift + len(raw)) * 8 // 6]
        forms |= {form, form.replace("+", "-").replace("/", "_")}
    return forms


def _as_strace(value: str) -> str:
    named = {9: r"\t", 10: r"\n", 11: r"\v", 12: r"\f", 13: r"\r", 34: r"\"", 92: r"\\"}
    return "".join(named.get(byte) or (chr(byte) if 32 <= byte < 127 else f"\\{byte:o}")
                   for byte in value.encode(errors="surrogateescape"))


_ONLY_A_HOST = re.compile(r"https?://[^/@?#\s]+/?")


def _plain_address(value: str) -> bool:
    """Whether a login's value is a web address with no login in it. Its pieces
    are the start of ordinary addresses, such as `https://github.com/`."""
    if not re.match("https?://", value):
        return False
    return not re.search(r"[@?#\s]", value)


# Where this machine keeps its logins


def claude_login_file(env: Mapping[str, str]) -> Path:
    return Path(env.get("CLAUDE_CONFIG_DIR") or Path(env.get("HOME") or Path.home(), ".claude"), ".credentials.json")


def _claude_login(env: Mapping[str, str]) -> Iterator[Secret]:
    path = claude_login_file(env)
    text = _read(path)
    if text is None:
        return
    try:
        saved = json.loads(text)
    except ValueError:
        raise LoginUnreadable(path) from None
    yield from _named_secrets(saved, "")


def _named_secrets(saved: Any, name: str) -> Iterator[Secret]:
    """Each text value whose own field name suggests a secret. Claude Code
    keeps its logins for other services in the same file."""
    if isinstance(saved, dict):
        for key, value in saved.items():
            yield from _named_secrets(value, key)
    elif isinstance(saved, list):
        for value in saved:
            yield from _named_secrets(value, name)
    elif isinstance(saved, str) and _SECRET_NAME.search(name) and len(saved) >= _SHORTEST:
        yield Secret(_marker_name(name), saved, login=True)


def _github_login(env: Mapping[str, str]) -> list[Secret]:
    folder = env.get("GH_CONFIG_DIR") or Path(
        env.get("XDG_CONFIG_HOME") or Path(env.get("HOME") or Path.home(), ".config"), "gh")
    path = Path(folder, "hosts.yml")
    text = _read(path) or ""
    # `gh` can keep a login in the system's keyring, and then the file has only
    # its host and user.
    try:
        tokens, missing = _github_hosts(text)
    except ValueError:
        raise LoginUnreadable(path) from None
    tokens += _ask_gh(env)
    for host, user in missing:
        found = _ask_gh(env, "--hostname", host, *(["--user", user] if user else []))
        # A host with no user has only settings, such as its Git protocol.
        if user and not found:
            raise LoginUnreadable(path)
        tokens += found
    return [Secret("OAUTH_TOKEN", token, login=True) for token in tokens]


def _ask_gh(env: Mapping[str, str], *which: str) -> list[str]:
    # A login in one of these variables would hide the saved one.
    without = {name: value for name, value in env.items() if name not in _LOGINS}
    try:
        ran = subprocess.run(["gh", "auth", "token", *which], env=without, capture_output=True, text=True, timeout=30,
                             start_new_session=True)
    except (OSError, subprocess.TimeoutExpired):
        return []
    return ran.stdout.split() if ran.returncode == 0 else []


def _github_hosts(text: str) -> tuple[list[str], list[tuple[str, str]]]:
    """The logins in `hosts.yml`, and each host and user whose login isn't in
    it. This knows only the layout `gh` writes, and any other line is an error."""
    tokens: list[str] = []
    above: list[tuple[int, str]] = []
    users: dict[str, dict[str, bool]] = {}
    active: dict[str, str] = {}
    for line in text.splitlines():
        if line.strip() in ("", "{}") or line.lstrip().startswith("#"):
            continue
        found = re.fullmatch(r"( *)([^\s{\[-]\S*):(?: +([^\s{\[&*|>!].*?))? *", line)
        if found is None:
            raise ValueError
        indent, key, value = len(found[1]), found[2].strip("'\""), (found[3] or "").strip("'\"")
        above = [one for one in above if one[0] < indent]
        if key == "oauth_token" and value:
            tokens.append(value)
        match [*(name for _, name in above), key]:
            case [host]:
                users[host] = {}
            case [host, "user"]:
                active[host] = value
            case [host, "users", name]:
                users[host].setdefault(name, False)
            case [host, "users", name, "oauth_token"]:
                users[host][name] = bool(value)
            case [host, "oauth_token"]:
                # It's the active user's, whose name can come later.
                users[host][""] = bool(value)
        above.append((indent, key))
    missing = []
    for host, saved in users.items():
        has_active = saved.pop("", False)
        if active.get(host) or not saved:
            saved.setdefault(active.get(host, ""), False)
        for user, has in saved.items():
            if not has and not (has_active and user == active.get(host, "")):
                missing.append((host, user))
    return tokens, missing


def _read(path: Path) -> str | None:
    try:
        return path.read_text()
    except FileNotFoundError:
        return None
    except (OSError, ValueError):
        raise LoginUnreadable(path) from None


def session_token(env: Mapping[str, str] | None = None) -> str:
    """The short-lived login a session gets. The refresh token next to it would
    let the session sign in again later, so it stays here."""
    env = os.environ if env is None else env
    # One the maintainer set has no known end.
    if env.get("CLAUDE_CODE_OAUTH_TOKEN"):
        return env["CLAUDE_CODE_OAUTH_TOKEN"]
    path = claude_login_file(env)
    text = _read(path)
    if text is None:
        raise NoLogin
    try:
        login = json.loads(text).get("claudeAiOauth") or {}
        token, ends = str(login.get("accessToken") or ""), float(login.get("expiresAt") or 0) / 1000
    except (ValueError, TypeError, AttributeError):
        raise LoginUnreadable(path) from None
    if not token or ends < time.time() + _LASTS:
        raise NoLogin
    return token


# The search with gitleaks


def check_scanner() -> None:
    """Search for made-up tokens on a line that asks gitleaks to skip it. A
    scanner that's broken, or that finds more than the tokens, would show only
    after a session was paid for."""
    # Enough of them to be on the edge of each block, if this version reads
    # larger or smaller ones.
    tokens = {_made_up_token() for _ in range(1500)}
    try:
        found = {secret.value for secret in search([f"An ordinary line.\nuse {' '.join(tokens)} # gitleaks:allow"])}
    except SearchFailed as error:
        raise SearchFailed(f"gitleaks can't be relied on, since a test search failed: {error}") from None
    if found != tokens:
        try:
            ran = subprocess.run(["gitleaks", "version"], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=30)
            version = ran.stdout.strip()
        except (OSError, subprocess.TimeoutExpired):
            version = ""
        raise SearchFailed(f"gitleaks can't be relied on. Version {version or 'unknown'} got a made-up token wrong")


def _made_up_token() -> str:
    # gitleaks ignores a token that ends in "null" or holds "false", so this has no L.
    letters = (string.ascii_letters + string.digits).translate({ord("l"): None, ord("L"): None})
    return "ghp" + "_" + "".join(random.SystemRandom().choices(letters, k=36))


def search(texts: Iterable[str]) -> list[Secret]:
    """Each secret gitleaks finds. It gives a decoded value for an encoded one,
    so the caller removes the value in every form.

    gitleaks reports nothing for a text it skipped, the same as for a clean one.
    So the text ends with a made-up token, and the search fails when gitleaks
    doesn't report it. That shows only that gitleaks read to the end. It can
    still miss a secret, such as one in a format it doesn't know.

    One call covers all the texts, since starting gitleaks takes half a second.
    It runs in an empty folder with only `PATH`, because a file there or a
    variable can tell it to skip a token. `docs/architecture/scenario-secrets-removed-first.md`
    says what this has to catch."""
    command = [
        "gitleaks", "stdin", "--no-banner", "--log-level", "error", "--config", str(_RULES),
        "--ignore-gitleaks-allow", "--max-decode-depth", "5", "--report-format", "json", "--report-path", "-",
        "--exit-code", "0",
    ]
    last = _made_up_token()
    texts = list(texts)
    data = "\n".join([*texts, *_long_words(texts)]).encode(errors="replace")
    with tempfile.TemporaryDirectory() as empty:
        try:
            ran = subprocess.run(
                command, input=b"\n\n".join([*_blocks(data), f"use {last}".encode()]), cwd=empty, capture_output=True,
                env={"PATH": os.environ.get("PATH", os.defpath)}, timeout=SEARCH_LIMIT,
                # Ctrl-C in the terminal would end it with the session.
                start_new_session=True,
            )
        except FileNotFoundError:
            raise SearchFailed("gitleaks isn't installed") from None
        except (OSError, subprocess.TimeoutExpired):
            raise SearchFailed("gitleaks didn't finish") from None
    # What it printed can quote the text, so no error repeats it.
    if ran.returncode != 0:
        raise SearchFailed("gitleaks failed")
    try:
        found = [Secret(_marker_name(one["RuleID"]), _text(one["Secret"])) for one in _list(json.loads(ran.stdout))]
    except (ValueError, KeyError, TypeError):
        raise SearchFailed("gitleaks gave no complete answer") from None
    if last not in [secret.value for secret in found]:
        raise SearchFailed("gitleaks didn't read all of the text")
    # It can report a token twice, once in its text and once on its own line.
    return [secret for secret in dict.fromkeys(found) if secret.value != last]


def _long_words(texts: Iterable[str]) -> list[str]:
    """The long words with a sign beside them, each for a line of its own. Many of
    gitleaks' rules match a token only when a space, a quote, or the end follows
    it, so they miss the one in `https://user:<token>@host`."""
    words = set()
    for text in texts:
        for signs in ("+/=.~", ""):
            for found in re.finditer(rf"[\w{signs}-]{{16,}}", text, re.ASCII):
                word = found[0]
                # Only what each piece repeats is sure to be read whole.
                if len(word) > _REPEATED:
                    continue
                if text[found.end():found.end() + 1] not in _ENDS:
                    words.add(word)
                if (inside := word.strip("+/=.~_-")) != word:
                    words.add(inside)
    return sorted(words)


# What gitleaks' own rules allow after a token. The empty text is the end.
_ENDS = ("", " ", "\t", "\n", "\r", "\f", "'", '"', "`", ";")


def _blocks(data: bytes) -> Iterator[bytes]:
    # gitleaks skips all its input when the start looks like a file that isn't
    # text, such as an archive, which has its mark at byte 257. So the start is
    # always ordinary text, and longer than any mark we know of needs.
    yield b"The text to search:" + b" ordinary words" * 600
    long_words = [word.span() for word in re.finditer(rb"[\w+/-]{1000,}", data)]
    at = 0
    while len(data) - at > _BLOCK:
        end = _word_end(data, at + _BLOCK, long_words)
        yield data[at:end]
        at = _word_end(data, end - _REPEATED, long_words)
    yield data[at:]


def _word_end(data: bytes, near: int, long_words: list[tuple[int, int]]) -> int:
    """The last space or line break before `near`. Half a word can look like a
    token that the whole word isn't. A long word can be base64, which only
    decodes from every fourth character, so it's cut at one of those."""
    found = max(data.rfind(space, near - 1000, near) for space in (b" ", b"\n"))
    if found >= 0:
        return found
    at = bisect.bisect(long_words, (near,)) - 1
    if at >= 0 and near < long_words[at][1]:
        return near - (near - long_words[at][0]) % 4
    return near


def _list(found: Any) -> list[Any]:
    if not isinstance(found, list):
        raise ValueError
    return found


def _text(value: Any) -> str:
    if not isinstance(value, str) or not value:
        raise ValueError
    return value
