"""Wider and narrower versions of #1499's condition, in memory only. TRIAL is a comma list:

  name    #1499's proposed rule: a path that starts with a variable and ends in a fixed file name isn't the word that
          runs wfctl (first word of the three)
  args    the same test applied to the second and third words: such a path isn't `arch` or `accept`
  folder  the literal name followed by a slash is a folder, so an expansion later in the same path doesn't count,
          which is the test the guard already applies to the next word
  tools   the three-word condition skips programs the guard already treats as only reading text, such as `ls` and
          `cat`, unless the text pipes into a shell
  store   the spec and state folders count as this session's own, except for git, `cd`, and `.git` (step 2 estimate)
"""
import inspect
import os
import posixpath
import re

from wfctl import _review_gate as G
from wfctl.guard import _guard as W

ON = set(filter(None, os.environ.get("TRIAL", "").split(",")))
FIXED = re.compile(r"(?:\$\w+|\$\{\w+\})(?:/[\w.@%+,:-]+)*/([\w.@%+,:-]+)")


_LAST = (None, 0)


def _first_opener(words):
    """The position of the first word that opens a substitution. Kept for the last list read, so it stays linear."""
    global _LAST
    if _LAST[0] is not words:
        _LAST = (words, next((k for k, w in enumerate(words) if "$(" in w or "`" in w), len(words)))
    return _LAST[1]


def _fixed_path(words, n):
    fixed = FIXED.fullmatch(words[n])
    return fixed if fixed and _first_opener(words) >= n and fixed[1].strip(".") else None


def _may_run_it(words, n):
    fixed = _fixed_path(words, n) if "name" in ON else None
    if fixed and "wfctl" not in fixed[1].lower():
        return False
    return G._names_wfctl(words[n])


def _may_be_word(words, view, n):
    if "args" in ON and view[n] == words[n] and _fixed_path(words, n):
        return False
    return G._expands(view[n])


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old)
    return text.replace(old, new)


if ON & {"name", "args", "folder", "tools"}:
    src = inspect.getsource(G._runs_in)
    src = swap(src, "if 0 < i < len(words) - 1 and _names_wfctl(words[i - 1]):",
               "if 0 < i < len(words) - 1 and _may_run_it(words, i - 1):")
    src = swap(src, "(placed and _expands(view[i])))", "(placed and _may_be_word(words, view, i)))")
    src = swap(src, "(placed and _expands(view[i + 1])))", "(placed and _may_be_word(words, view, i + 1)))")
    if "folder" in ON:
        src = swap(src, "if literal and tail and not _restarts_path(same):", "if literal and not _restarts_path(same) and (tail or '/' in same):")
        src = swap(src, "                same = head\n", "                same = head if '/' not in head else head.split('/')[0]\n")
    if "tools" in ON:
        src = swap(src, "placed = not nested or i - 1 in starts", "placed = (not nested and (piped or program not in _TEXT_TOOLS)) or i - 1 in starts")
    G._may_run_it, G._may_be_word = _may_run_it, _may_be_word
    exec(compile(src, G.__file__, "exec"), G.__dict__)

if "store" in ON:
    _before = W.refusal

    def store_refusal(command, here, worktrees, shared=(), committable=()):
        roots = list(worktrees)
        message = _before(command, here, roots, shared, committable)
        stores = {s for s in (W._shareable(c, roots) for c in shared) if s}
        if not message or not stores or re.search(r"\bgit\b|\.git|\b(?:cd|pushd)\b|\.\.", command):
            return message
        return _before(command, here, [r for r in roots if posixpath.realpath(r) not in stores], shared, committable)

    W.refusal = store_refusal
