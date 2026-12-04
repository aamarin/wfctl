# `spec` does not apply

No behavior change: a heading inside an HTML comment isn't rendered, and the record readers are documented to read what GitHub renders; the shared walk didn't match that. No significant design decision: one function in core/_md.py gains a rule CommonMark already defines, and its Line gains a field no published interface carries. No ownership change: the walk already owns which lines are prose, and nothing moves between components. agent-accept's any_case path still reads every line raw, so no security control loosens.
