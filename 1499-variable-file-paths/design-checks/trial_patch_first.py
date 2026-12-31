"""Trial of the narrowed condition, in memory only. Differs from the #1128 trial in one way: an earlier `${K}` no
longer counts as an open substitution, since only `$(` and a backtick can drop a word's slash."""
import inspect
import os
import re

from wfctl import _review_gate as G

if os.environ.get("TRIAL"):
    FIXED = re.compile(r"(?:\$\w+|\$\{\w+\})(?:/[\w.@%+,:-]+)*/([\w.@%+,:-]+)")
    src = inspect.getsource(G._runs_in)
    old = "if 0 < i < len(words) - 1 and _names_wfctl(words[i - 1]):"
    assert src.count(old) == 1

    def _may_run_it(words, n):
        fixed = FIXED.fullmatch(words[n])
        inside = any("$(" in w or "`" in w for w in words[:n])
        if fixed and not inside and "wfctl" not in fixed[1].lower() and fixed[1].strip("."):
            return False
        return G._names_wfctl(words[n])

    G._may_run_it = _may_run_it
    exec(compile(src.replace(old, "if 0 < i < len(words) - 1 and _may_run_it(words, i - 1):"), G.__file__, "exec"), G.__dict__)
