"""The short-lived login a session gets."""
from __future__ import annotations

import json
import os
import time
from collections.abc import Mapping
from pathlib import Path

# How much longer a login has to last before a session starts, in seconds.
_LASTS = 60 * 60


class NoLogin(Exception):
    """Claude has no login that would last for a whole session."""

    def __init__(self) -> None:
        super().__init__("Claude's login is missing or has less than an hour left. Open Claude Code and sign in again")


class LoginUnreadable(Exception):
    """Claude's login file exists and can't be read. The message leaves out what
    the file says."""

    def __init__(self, path: Path) -> None:
        super().__init__(f"{path} can't be read")


def claude_login_file(env: Mapping[str, str]) -> Path:
    return Path(env.get("CLAUDE_CONFIG_DIR") or Path(env.get("HOME") or Path.home(), ".claude"), ".credentials.json")


def session_token(env: Mapping[str, str] | None = None) -> str:
    """The short-lived login a session gets. The refresh token next to it would
    let the session sign in again later, so it stays here."""
    env = os.environ if env is None else env
    # One the maintainer set has no known end.
    if env.get("CLAUDE_CODE_OAUTH_TOKEN"):
        return env["CLAUDE_CODE_OAUTH_TOKEN"]
    path = claude_login_file(env)
    try:
        text = path.read_text()
    except FileNotFoundError:
        raise NoLogin from None
    except (OSError, ValueError):
        raise LoginUnreadable(path) from None
    try:
        login = json.loads(text).get("claudeAiOauth") or {}
        token, ends = str(login.get("accessToken") or ""), float(login.get("expiresAt") or 0) / 1000
    except (ValueError, TypeError, AttributeError):
        raise LoginUnreadable(path) from None
    if not token or ends < time.time() + _LASTS:
        raise NoLogin
    return token
