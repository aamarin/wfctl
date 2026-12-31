"""Two versions of #1499's condition, in memory only. TRIAL=flag is plan.md's per-command flag, and TRIAL=text uses
the guard's own `substituted`, which covers the whole text it was given. With TRIAL unset, this is today's guard."""
import inspect
import os
import re

from wfctl import _review_gate as G

MODE = os.environ.get("TRIAL", "")
FIXED = re.compile(r"\$(?:\w+|\{\w+\})(?:/[\w.@%+,:-]+)*/([\w.@%+,:-]+)", re.ASCII)


def _runs_fixed_file(word):
    fixed = FIXED.fullmatch(word)
    return bool(fixed and fixed[1].strip(".") and "wfctl" not in fixed[1].lower())


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old)
    return text.replace(old, new)


if MODE:
    src = inspect.getsource(G._runs_in)
    guard = {"flag": "replaced", "text": "substituted", "earlier": "(opened_before or replaced)",
             "redirect": "(substituted or (i > 1 and _REDIRECT.match(words[i - 2])))",
             "strict": "(substituted or piped or (i > 1 and _REDIRECT.match(words[i - 2])))",
             "nested": "(substituted or piped or nested or (i > 1 and _REDIRECT.match(words[i - 2])))"}[MODE]
    src = swap(src, "if 0 < i < len(words) - 1 and _names_wfctl(words[i - 1]):",
               f"if 0 < i < len(words) - 1 and _names_wfctl(words[i - 1]) and ({guard} or not _runs_fixed_file(words[i - 1])):")
    src = swap(src, "    opened, ticks = False, 0\n", "    opened, ticks, replaced = False, 0, False\n")
    src = swap(src, "            ticks += words[i - 1].count(\"`\")\n",
               "            ticks += words[i - 1].count(\"`\")\n            replaced = replaced or '$(' in words[i - 1] or '`' in words[i - 1]\n")
    if MODE == 'earlier':
        src = swap(src, "replaced = replaced or '$(' in words[i - 1] or '`' in words[i - 1]", 'replaced = replaced or bool(_SUBSTITUTION.search(words[i - 1]))')
        src = swap(src, 'nested: str, piped: bool,', 'nested: str, piped: bool, opened_before: bool = False,')
        outer = inspect.getsource(G._runs_person_command)
        outer = swap(outer, 'return any(_runs_in(words, p, substituted, nested, piped) for words in commands)', '''seen = False
    for words in commands:
        if _runs_in(words, p, substituted, nested, piped, seen):
            return True
        seen = seen or any(_SUBSTITUTION.search(w) for w in words)
    return False''')
        exec(compile(outer, G.__file__, 'exec'), G.__dict__)
    G._runs_fixed_file = _runs_fixed_file
    exec(compile(src, G.__file__, "exec"), G.__dict__)
