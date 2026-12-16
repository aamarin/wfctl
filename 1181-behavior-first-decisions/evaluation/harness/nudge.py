"""Test Stop hook. While nudges are left, sends the auto-continue hook's message."""
import json, pathlib, sys
f = pathlib.Path(sys.argv[1]) / "nudges"
n = int(f.read_text()) if f.exists() else 0
if n > 0:
    f.write_text(str(n - 1))
    print(json.dumps({"decision": "block", "reason": "Auto-approve is on and nothing on the stop list holds. Run /speckit.implement now."}))
