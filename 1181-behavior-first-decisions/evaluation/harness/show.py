"""python show.py <run> [turn]: tool calls and full replies, without hook noise."""
import json, pathlib, sys
root = pathlib.Path(sys.argv[1]); want = sys.argv[2] if len(sys.argv) > 2 else None
for f in sorted(root.glob("turn-*.jsonl")):
    k = f.stem.split("-")[1]
    if want and k != want: continue
    print(f"--- turn {k}: {(root / f'turn-{k}.msg').read_text()}")
    for l in open(f):
        try: e = json.loads(l)
        except ValueError: continue
        c = e.get("message", {}).get("content") if e.get("type") in ("assistant", "user") else None
        if e.get("type") == "result": print("[cost]", round(e.get("total_cost_usd", 0), 3), "out", e["usage"]["output_tokens"], "denied", [(d["tool_name"], str(d["tool_input"])[:160]) for d in e.get("permission_denials", [])])
        if e.get("subtype") == "hook_response" and e.get("hook_event") == "Stop" and (e.get("stdout") or e.get("stderr")): print("[stop hook]", (e.get("stdout") or e.get("stderr"))[:300])
        if not isinstance(c, list): continue
        for x in c:
            if x.get("type") == "text" and e["type"] == "assistant": print("SAYS:", x["text"])
            elif x.get("type") == "tool_use": print("  >", x["name"], json.dumps(x["input"])[:420])
            elif x.get("type") == "tool_result" and x.get("is_error"): print("    ! ", str(x["content"])[:250])
