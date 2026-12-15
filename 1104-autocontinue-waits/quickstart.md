# Quickstart: check the question hold

```bash
uv run pytest -q tests/test_hook_auto_continue.py tests/test_hook_user_prompt.py tests/test_status_attention.py
```

By hand, in a throwaway repository whose `WFCTL_STATE_DIR` points at an empty
folder, with auto-approve on and `WFCTL` set to this branch's build:

1. Pipe a Stop input whose `last_assistant_message` is "Should I push?" into
   `$WFCTL hook auto-continue`. It prints the question, and `$WFCTL status` shows
   `waiting for a reply`.
2. Pipe a second Stop input that says "Still waiting." Nothing prints.
3. Pipe a prompt of `/start-session` into `$WFCTL hook user-prompt`. Status still
   shows the question.
4. Pipe a prompt of "yes". Status no longer shows it.
5. Pipe a pipeline command as the prompt, and then a Stop input that says "The
   tasks are written." The hook names the next command.

The live check repeats the two #434 sessions with Sonnet in the same kind of
repository.
