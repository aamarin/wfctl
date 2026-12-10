"""Attach a drawing to an issue or a PR body, and report whether it shows.

The backend uploads the file and rewrites the body's reference to point at the
upload. wfctl decides whether the drawing shows: it checks the file and the
reference before anything is sent, and after the upload it reads the body back
through `content` (`backend-tracker-attaches-drawings`). An `attach` that exits
0 proves only that the backend ran, since a reference it didn't rewrite renders
as a broken image with nothing to say so.

`create` and `edit` keep their own verbs, and the caller runs `attach` as a
separate call once the body is written (`design/1090-attach-after-write.md`).
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import tempfile
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

from . import _tracker

# GitHub's limit for an image in an issue or PR body.
_LIMIT = 10 * 1024 * 1024

# Each suffix and the bytes its format starts with. SVG is text, so it's checked
# by `_looks_like_svg` instead.
_SIGNATURES: dict[str, tuple[bytes, ...]] = {
    ".svg": (),
    ".png": (b"\x89PNG\r\n\x1a\n",),
    ".gif": (b"GIF87a", b"GIF89a"),
    ".jpg": (b"\xff\xd8\xff",),
    ".jpeg": (b"\xff\xd8\xff",),
}

# A Markdown image: `![alt](target)`, with an optional title after the target
# and the target optionally in angle brackets, which is how CommonMark writes a
# path holding a space. A plain link `[alt](target)` doesn't match, since it
# renders as a link rather than an image.
_IMAGE = re.compile(r'!\[([^\]\n]*)\]\(\s*(<[^>\n]*>|[^)\s]+)(?:\s+"[^"\n]*")?\s*\)')

# What may come before the root element of an SVG file, removed one at a time
# from a bounded prefix rather than parsed, since the file is untrusted.
_SVG_PREAMBLE = re.compile(
    r"\A\s*(?:<\?xml.*?\?>|<!--.*?-->|<!DOCTYPE[^>\[]*(?:\[.*?\])?\s*>)",
    re.DOTALL | re.IGNORECASE,
)

# Every placeholder `attach` takes, filled with stand-ins so `preflight` can
# check the template before there's an item or a body to fill it with.
_STAND_INS = {
    "id": "-", "file": "-", "alt": "-", "body_file": "-", "title": "-", "body": "-",
}


@dataclass(frozen=True)
class AttachResult:
    """How one attach ended (data-model.md, Attach outcome).

    `code` is `shown`, `invalid`, `unsupported`, `no-tracker`, `bad-config`,
    `failed`, `timeout`, or `not-shown`. `item` is the issue or PR the drawing
    went to, and is None when nothing reached the tracker. `detail` says what
    went wrong.
    """

    code: str
    item: str | None = None
    detail: str | None = None


@dataclass(frozen=True)
class Drawing:
    """A drawing that passed `check_drawing`.

    `path` is absolute. `reference` is the image reference in the body exactly
    as written, so `attach` can replace that one reference and nothing else.
    """

    path: Path
    alt: str
    reference: str


def _looks_like_svg(head: bytes) -> bool:
    text = head.decode("utf-8", errors="replace").lstrip("﻿")
    while True:
        match = _SVG_PREAMBLE.match(text)
        if match is None:
            break
        text = text[match.end():]
    return text.lstrip().startswith("<svg")


def _is_url(target: str) -> bool:
    return re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", target) is not None


def _safe_name(name: str) -> str:
    """The file name with every character a bare Markdown target can't hold
    turned into a hyphen.

    The copy wfctl uploads and the reference `create` and `edit` send use this
    name, so a target never needs the `<>` form, and a `)` in the name can't
    end the target early.
    """
    return re.sub(r"[^A-Za-z0-9._-]+", "-", name)


def _target(name: str) -> str:
    """A Markdown image target for `name`, in the `<>` form when a bare target
    would end early or not parse."""
    return f"<{name}>" if any(c.isspace() or c in "()<>" for c in name) else name


def _points_at(target: str, base: Path, drawing: Path, by_name: bool = False) -> bool:
    """Does an image target name the drawing on disk?

    A relative target resolves against `base`, the folder the body was written
    in. Comparing resolved paths catches `drawing.svg`, `./drawing.svg`, and
    the absolute path alike (failure family P1), and a URL never matches, even
    one ending in the same file name.

    With `by_name`, any local target whose file name has the drawing's safe
    name matches. A body read back from the tracker was written from another
    folder, or names the private copy an earlier attempt sent, so its folder
    can't be resolved and only the name still identifies the drawing.
    """
    target = target.strip("<>")
    if not target or _is_url(target):
        return False
    if by_name:
        return _safe_name(Path(target).name) == _safe_name(drawing.name)
    path = Path(target).expanduser()
    if not path.is_absolute():
        path = base / path
    return path.resolve() == drawing.resolve()


def _references(
    body: str, base: Path, drawing: Path, by_name: bool = False,
) -> list[re.Match[str]]:
    return [
        m for m in _IMAGE.finditer(body) if _points_at(m.group(2), base, drawing, by_name)
    ]


def check_drawing(
    file: str, alt: str, body: str, body_dir: Path, *, by_name: bool = False,
) -> Drawing | AttachResult:
    """Check a drawing and the body that references it, before any backend call.

    Returns the `Drawing` to attach, or an `invalid` result naming the rule
    that failed (data-model.md, Drawing). `file` resolves against the current
    folder, and a relative reference in `body` against `body_dir`. Every
    attaching command calls this one function, so a file one command refuses
    is refused by all of them (failure family P4). `by_name` is for a body
    read back from the tracker, as `_points_at` says.
    """
    def invalid(rule: str) -> AttachResult:
        return AttachResult("invalid", detail=rule)

    if "#" in file:
        return invalid(f"the file path {file!r} holds '#', which the tracker reads as the "
                       "start of the alt text")
    if not alt.strip():
        return invalid("the alt text is empty")
    if "\n" in alt or "\r" in alt:
        return invalid("the alt text holds a line break")
    if "[" in alt or "]" in alt:
        return invalid("the alt text holds a square bracket, which breaks the Markdown image")
    if "\\" in alt:
        return invalid("the alt text holds a backslash, which can escape the closing ']'")
    if "#" in alt:
        return invalid("the alt text holds '#', which the tracker reads as a separator")

    path = Path(os.path.abspath(os.path.expanduser(file)))
    if not path.is_file():
        return invalid(f"no file at {path}")
    suffix = path.suffix.lower()
    signatures = _SIGNATURES.get(suffix)
    if signatures is None:
        return invalid(f"{path.name} isn't an SVG, PNG, GIF, or JPEG file")
    size = path.stat().st_size
    if size == 0:
        return invalid(f"{path.name} is empty")
    if size > _LIMIT:
        return invalid(f"{path.name} is {size} bytes, over the 10 MB limit")
    with path.open("rb") as handle:
        head = handle.read(4096)
    if suffix == ".svg":
        if not _looks_like_svg(head):
            return invalid(f"{path.name} doesn't start with an <svg> element")
    elif not head.startswith(signatures):
        return invalid(f"{path.name} isn't a {suffix.lstrip('.').upper()} file")

    found = _references(body, body_dir, path, by_name)
    if len(found) != 1:
        return invalid(
            f"the body has {len(found)} image references to {path.name}, and needs exactly one, "
            f"written as ![{alt.strip()}]({_target(path.name)})"
        )
    # After the upload, wfctl finds what's left of the reference by name, so
    # no other local image in the body may share the drawing's safe name.
    named = found if by_name else _references(body, body_dir, path, by_name=True)
    if len(named) != 1:
        return invalid(
            f"the body has {len(named)} local images named like {path.name}, and the drawing "
            "has to be the only one, since wfctl finds it by name after the upload"
        )
    return Drawing(path, alt.strip(), found[0].group(0))


def preflight(
    repo_root: Path, section: str, also: tuple[str, ...] = (),
) -> AttachResult | None:
    """None when the section maps `attach`, `content`, and each verb in
    `also`, else why not.

    Runs before anything is filed or uploaded. Without `content`, wfctl can't
    read the body back, so a backend that maps only `attach` is `unsupported`
    too, as the maintainer decided for E1. `create --attach` passes `create`
    in `also`, so a backend without it is refused before anything runs.
    """
    for verb in ("attach", "content", *also):
        name, argv, code, detail = _tracker.resolve_read(repo_root, section, verb, _STAND_INS)
        if argv is not None:
            continue
        if code == "unsupported":
            detail = f"{name} has no '{verb}' verb in '{section}'"
        elif code == "no-tracker":
            detail = "this repository has no tracker configured"
        elif detail is None:
            detail = f"tracker {name!r} config is missing or invalid; run wfctl tracker-check {name}"
        return AttachResult(code, detail=detail)
    return None


def prepare(
    repo_root: Path, section: str, file: str, alt: str, body: str, body_dir: Path,
) -> Drawing | AttachResult:
    """Both checks a command runs before it writes anything: the drawing, then the tracker.

    The drawing goes first (data-model.md, Order of a `create --attach`), so a
    bad file is reported as `invalid` whatever the tracker's state.
    """
    drawing = check_drawing(file, alt, body, body_dir)
    if isinstance(drawing, AttachResult):
        return drawing
    return preflight(repo_root, section) or drawing


def _body_of(content: str) -> str | None:
    """The body in `content`'s output: everything after the first blank line.

    `content` prints the title, one blank line, and the body (research R8), so
    the title never goes into the body `attach` writes.
    """
    # The newline that ends the last line isn't a blank line after it.
    lines = content.removesuffix("\n").split("\n")
    for index, line in enumerate(lines):
        if not line.strip():
            return "\n".join(lines[index + 1:])
    return None


def read_body(repo_root: Path, section: str, item: str) -> tuple[str | None, AttachResult | None]:
    """The item's current body through `content`, or the result that stops the attach."""
    code, out, detail = _tracker.run_verb(repo_root, section, "content", {"id": item})
    if code == "timeout":
        return None, AttachResult(
            "timeout", item, f"content gave no answer in {_tracker.READ_TIMEOUT} seconds",
        )
    if code != "ok":
        line = detail.splitlines()[0] if detail else "content exited non-zero"
        return None, AttachResult(code, item, line)
    body = _body_of(out or "")
    if body is None:
        return None, AttachResult("failed", item, "content printed no body")
    return body, None


# Where the private copy goes. A tracker can publish the body with the
# copy's path in it, and TMPDIR can sit in the user's home or name their
# session, so the copy goes under /tmp, which names neither, wherever it
# exists.
_PRIVATE_ROOT = "/tmp"

# How long an upload may take. Longer than a read, since `attach` sends a file
# of up to 10 MB, and still bounded for the same reason.
_ATTACH_TIMEOUT = 120


def _verdict(item: str, drawing: Drawing, body: str, body_dir: Path) -> AttachResult:
    """Does the body read back show the drawing?

    Not when any local reference still has the drawing's safe name, which the
    copy wfctl sent shares, and not when it lost the alt text.
    """
    left = _references(body, body_dir, drawing.path, by_name=True)
    if left:
        return AttachResult(
            "not-shown", item, f"the body still references {left[0].group(2).strip('<>')}",
        )
    if str(drawing.path) in body:
        return AttachResult("not-shown", item, f"the body still references {drawing.path}")
    if not any(m.group(1) == drawing.alt for m in _IMAGE.finditer(body)):
        return AttachResult("not-shown", item, f"the body lost the alt text {drawing.alt!r}")
    return AttachResult("shown", item)


def attach(
    repo_root: Path,
    section: str,
    item: str,
    drawing: Drawing,
    body: str,
    body_dir: Path,
    *,
    wrote: Callable[[str], None],
) -> AttachResult:
    """Upload the drawing to `item`, then read the body back and say whether it shows.

    The upload goes from a private temporary folder holding a copy of the
    drawing, under its own name, and the body with the reference rewritten
    to that copy's absolute path and the alt text the agent gave (research
    R2). A tracker such as GitHub can write the body even when the upload
    fails, and a path into the user's own folders would then publish their
    username. The folder is private to the user and removed whatever happens
    (research R11). Once the backend has run, `wrote` is called with
    `attach` when the drawing shows and `attach-unconfirmed` otherwise. Any
    run can have rewritten the body, so each one is logged, but only a shown
    drawing counts as the attach done, since that entry can lift a hold on
    the step. An upload that never started logs nothing. Spaces in
    the copy's name become hyphens, so its reference needs no `<>` form.
    """
    try:
        root = _PRIVATE_ROOT if os.path.isdir(_PRIVATE_ROOT) else None
        folder = Path(tempfile.mkdtemp(prefix="wfctl-attach-", dir=root))
    except OSError as error:
        return AttachResult("failed", item, f"can't make a private copy: {error}")
    try:
        copy = folder / _safe_name(drawing.path.name)
        if "#" in str(copy):
            return AttachResult(
                "failed", item, f"the temporary folder {folder} holds '#', which the tracker "
                "reads as the start of the alt text",
            )
        sent = retarget(drawing, body, str(copy))
        body_file = folder / "body.md"
        try:
            shutil.copyfile(drawing.path, copy)
            handle = os.open(body_file, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
            with os.fdopen(handle, "w", encoding="utf-8") as out:
                out.write(sent)
        except OSError as error:
            return AttachResult("failed", item, f"can't make a private copy: {error}")
        _name, argv, code, detail = _tracker.resolve_read(
            repo_root, section, "attach",
            {"id": item, "file": str(copy), "alt": drawing.alt, "body_file": str(body_file)},
        )
        if argv is None:
            return AttachResult(code, item, detail)
        timeout = _ATTACH_TIMEOUT
        try:
            result = subprocess.run(
                argv, capture_output=True, text=True, encoding="utf-8", errors="replace",
                cwd=repo_root, timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            wrote("attach-unconfirmed")
            return AttachResult("timeout", item, f"attach gave no answer in {timeout} seconds")
        except OSError as error:
            return AttachResult("failed", item, str(error))
        if result.returncode != 0:
            message = (result.stderr or result.stdout or "").strip()
            line = message.splitlines()[0] if message else f"attach exited {result.returncode}"
            wrote("attach-unconfirmed")
            return AttachResult("failed", item, line)
    finally:
        shutil.rmtree(folder, ignore_errors=True)

    shown_body, stopped = read_body(repo_root, section, item)
    if stopped is not None:
        wrote("attach-unconfirmed")
        return stopped
    assert shown_body is not None
    outcome = _verdict(item, drawing, shown_body, body_dir)
    wrote("attach" if outcome.code == "shown" else "attach-unconfirmed")
    return outcome


def placeholder(drawing: Drawing, body: str) -> str:
    """The body with the drawing's reference reduced to its safe file name.

    `create` and `edit` write the body before the upload, and a tracker keeps
    every version of it, so the body they send names no folder of the
    user's. A retry with no body file still finds the reference by name.
    """
    return retarget(drawing, body, _safe_name(drawing.path.name))


def retarget(drawing: Drawing, body: str, target: str) -> str:
    """The body with the drawing's reference pointed at `target`, keeping the
    alt text the agent gave."""
    return body.replace(drawing.reference, f"![{drawing.alt}]({_target(target)})", 1)


def attach_to(
    repo_root: Path,
    section: str,
    item: str,
    file: str,
    alt: str,
    body: str | None,
    body_dir: Path,
    *,
    wrote: Callable[[str], None],
) -> AttachResult:
    """Attach a drawing to an item that exists, writing nothing before the upload.

    With a body, the drawing is checked first. Without one, the order is the
    tracker check, then the current body through `content`, then the drawing
    check, so a drawing is checked against the body it's attached to (PR-031).
    """
    if body is not None:
        drawing = prepare(repo_root, section, file, alt, body, body_dir)
        if isinstance(drawing, AttachResult):
            return drawing
        return attach(repo_root, section, item, drawing, body, body_dir, wrote=wrote)

    stopped = preflight(repo_root, section)
    if stopped is not None:
        return stopped
    current, stopped = read_body(repo_root, section, item)
    if stopped is not None:
        return stopped
    assert current is not None
    drawing = check_drawing(file, alt, current, body_dir, by_name=True)
    if isinstance(drawing, AttachResult):
        return drawing
    return attach(repo_root, section, item, drawing, current, body_dir, wrote=wrote)
