"""Finds and removes secrets in text.

gitleaks finds the token formats it knows. It misses most of the values this
machine keeps secret, and it reports a secret without removing it, so the search
for a value the runner knows is here.
"""
from __future__ import annotations

import base64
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
# the format stays.
_PIECE = 16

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
        self._pieces = {
            secret.value[at:at + _PIECE]: secret.name
            for secret in logins for at in range(len(secret.value) - _PIECE + 1)}
        letters = "".join(sorted({letter for piece in self._pieces for letter in piece}))
        self._could_hold_pieces = re.compile(f"[{re.escape(letters)}]{{{_PIECE},}}") if letters else None

    def __repr__(self) -> str:
        return f"Known({', '.join(secret.name for secret in self.secrets)})"

    @classmethod
    def read(cls, env: Mapping[str, str] | None = None) -> Known:
        """The secrets on this machine now. Claude Code can renew its login
        during a session, so the runner reads them again after each one."""
        env = os.environ if env is None else env
        return cls([*_claude_login(env), *_github_login(env), *(
            Secret(_marker_name(name), value, login=name == "CLAUDE_CODE_OAUTH_TOKEN")
            for name, value in env.items() if _SECRET_NAME.search(name) and len(value) >= _SHORTEST)])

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
        if self._could_hold_pieces is not None:
            def cut(run: re.Match[str]) -> str:
                return "".join(self._without_pieces(run[0], names))
            text = self._could_hold_pieces.sub(cut, text)
        return text, names

    def _without_pieces(self, text: str, names: set[str]) -> Iterator[str]:
        kept = at = 0
        while at <= len(text) - _PIECE:
            name = self._pieces.get(text[at:at + _PIECE])
            if name is None:
                at += 1
                continue
            names.add(name)
            yield text[kept:at] + marker(name)
            at += 1
            while text[at:at + _PIECE] in self._pieces:
                at += 1
            kept = at = at + _PIECE - 1
        yield text[kept:]


def marker(name: str) -> str:
    """A plain word, since a check reads brackets in a command as shell syntax."""
    return f"REMOVED-SECRET-{name}"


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
    raw = value.encode(errors="surrogateescape")
    encoded = {raw.hex(), raw.hex().upper()}
    # What's in front of a value shifts its base64, so there are three. The
    # characters that also depend on the text around the value are left out.
    for shift, first in ((0, 0), (1, 2), (2, 3)):
        text = base64.b64encode(b"\0" * shift + raw).decode()[first:(shift + len(raw)) * 8 // 6]
        encoded |= {text, text.replace("+", "-").replace("/", "_")}
    for form in encoded:
        if len(form) >= _SHORTEST:
            yield form, re.compile(_BREAK.join(map(re.escape, form)))


def _as_strace(value: str) -> str:
    named = {9: r"\t", 10: r"\n", 11: r"\v", 12: r"\f", 13: r"\r", 34: r"\"", 92: r"\\"}
    return "".join(named.get(byte) or (chr(byte) if 32 <= byte < 127 else f"\\{byte:o}")
                   for byte in value.encode(errors="surrogateescape"))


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
    tokens = [token.strip("'\"") for token in re.findall(r"^\s*oauth_token:\s*(\S+)", text, re.M)]
    # `gh` can keep the login in the system's keyring. These two would hide it.
    without = {name: value for name, value in env.items() if name not in ("GH_TOKEN", "GITHUB_TOKEN")}
    try:
        ran = subprocess.run(["gh", "auth", "token"], env=without, capture_output=True, text=True, timeout=30,
                             start_new_session=True)
        tokens += ran.stdout.split() if ran.returncode == 0 else []
    except (OSError, subprocess.TimeoutExpired):
        pass
    if not tokens and text.strip() not in ("", "{}"):
        raise LoginUnreadable(path)
    return [Secret("OAUTH_TOKEN", token, login=True) for token in tokens]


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
    # larger or smaller ones. gitleaks ignores a token that ends in "null" or
    # holds "false", so none has an L.
    letters = (string.ascii_letters + string.digits).translate({ord("l"): None, ord("L"): None})
    tokens = {"ghp" + "_" + "".join(random.SystemRandom().choices(letters, k=36)) for _ in range(1500)}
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


def search(texts: Iterable[str]) -> list[Secret]:
    """Each secret gitleaks finds. It gives a decoded value for an encoded one,
    so the caller removes the value in every form.

    One call covers all the texts, since starting gitleaks takes half a second.
    It runs in an empty folder with only `PATH`, because a file there or a
    variable can tell it to skip a token. `docs/architecture/scenario-secrets-removed-first.md`
    says what this has to catch."""
    command = [
        "gitleaks", "stdin", "--no-banner", "--log-level", "error", "--config", str(_RULES),
        "--ignore-gitleaks-allow", "--max-decode-depth", "5", "--report-format", "json", "--report-path", "-",
        "--exit-code", "0",
    ]
    with tempfile.TemporaryDirectory() as empty:
        try:
            ran = subprocess.run(
                command, input=b"\n\n".join(_blocks("\n".join(texts).encode(errors="replace"))), cwd=empty, capture_output=True,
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
        return [Secret(_marker_name(one["RuleID"]), _text(one["Secret"])) for one in _list(json.loads(ran.stdout))]
    except (ValueError, KeyError, TypeError):
        raise SearchFailed("gitleaks gave no complete answer") from None


def _blocks(data: bytes) -> Iterator[bytes]:
    # It skips all its input when the first bytes look like a program or a PDF.
    yield b"The text to search:"
    at = 0
    while len(data) - at > _BLOCK:
        end = _word_end(data, at + _BLOCK)
        yield data[at:end]
        at = _word_end(data, end - _REPEATED)
    yield data[at:]


def _word_end(data: bytes, near: int) -> int:
    """The last space or line break before `near`. Half a word can look like a
    token that the whole word isn't."""
    found = max(data.rfind(space, near - 1000, near) for space in (b" ", b"\n"))
    return near if found < 0 else found


def _list(found: Any) -> list[Any]:
    if not isinstance(found, list):
        raise ValueError
    return found


def _text(value: Any) -> str:
    if not isinstance(value, str) or not value:
        raise ValueError
    return value
