# No new boundary for session-continuity

No boundary moves. wfctl already writes the end event and already reads the handoff when a session starts, both inside session continuity. The change adds the handoff's hash to the end event wfctl owns and compares it in the start check that already reads the In Flight section. Restart behavior, the end-session skill's steps, and start-session's routing stay as they are.
