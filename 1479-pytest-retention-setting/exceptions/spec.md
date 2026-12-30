# `spec` does not apply

No behavior change: wfctl's commands, output, and stored state stay the same, and only the test suite's own temp files change. No significant design decision: it's one pytest setting, and deleting the line undoes it. No ownership change: pytest already owns its temp folders and still does.
