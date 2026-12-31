"""Fix two unbacked claims in the record, then write its drawing from the skill's skeleton."""
import re

ROOT = "/home/pfms/wfctl/wt/1499-variable-file-paths"
REC = f"{ROOT}/docs/architecture/guard-reads-fixed-file-names.md"
text = open(REC).read()
for old, new in [
    (" In E9, the attached file name\nbecomes part of the last argument, which `arch accept` rejects as a record name\nbut `review sign-off --branch` can take as a branch name.",
     " In E9, the attached file name\nbecomes part of the last argument, and `review sign-off --branch` can take that\nas a branch name."),
    ("names the wrong command. It accounts for 26 of the 68 harmless refusals on\n#1128's branch, more than any other cause we found there.",
     "names the wrong command. This one condition accounts for 26 of the 68 harmless\nrefusals on #1128's branch."),
    ("It clears 29 of the 68 rather than\n  26.", "It clears 29 of the 70 refusals\n  rather than 26."),
]:
    assert text.count(old) == 1, old
    text = text.replace(old, new)
open(REC, "w").write(text)

style = open(f"{ROOT}/.agents/skills/design-levels/references/drawing-style.md").read()
style = re.search(r"  <style>.*?</style>\n  <defs>.*?</defs>\n", style, re.S)[0]
W, H = 880, 400
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Helvetica, Arial, sans-serif" font-size="13">\n', style,
       f'  <rect x="0" y="0" width="{W}" height="{H}" rx="8" class="bg"/>\n\n']


def box(x, y, w, h, *lines):
    out.append(f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" class="box"/>\n')
    top = y + h / 2 + 5 - 9 * (len(lines) - 1)
    spans = "".join(f'<tspan x="{x + w / 2:g}" dy="{"0" if i == 0 else "1.3em"}">{t}</tspan>' for i, t in enumerate(lines))
    out.append(f'  <text x="{x + w / 2:g}" y="{top:g}" text-anchor="middle" class="name">{spans}</text>\n')


def label(x, y, t, cls="label"):
    out.append(f'  <text x="{x}" y="{y}" text-anchor="middle" class="{cls}">{t}</text>\n')


def codes(y, names, kind):
    step = 32
    x = 290 - step * (len(names) - 1) / 2
    for n in names:
        if kind == "threat-let-through":
            out.append(f'  <rect x="{x - 12:g}" y="{y - 11}" width="24" height="22" class="{kind}"/>\n')
        else:
            out.append(f'  <circle cx="{x:g}" cy="{y}" r="12" class="{kind}"/>\n')
        out.append(f'  <text x="{x:g}" y="{y + 4}" text-anchor="middle" class="threat-code">{n}</text>\n')
        x += step


box(20, 50, 110, 290, "agent")
box(450, 50, 150, 290, "worktree", "guard")
box(740, 65, 120, 60, "reads files")
box(740, 265, 120, 60, "person-only", "command")
out.append('\n')
out.append('  <line x1="130" y1="95" x2="448" y2="95" class="edge" marker-end="url(#arrow)"/>\n')
label(290, 72, "file name is fixed")
codes(95, [f"L{i}" for i in range(1, 6)], "threat-let-through")
out.append('  <line x1="600" y1="95" x2="738" y2="95" class="edge" marker-end="url(#arrow)"/>\n')
label(669, 84, "runs")
out.append('\n  <line x1="130" y1="195" x2="440" y2="195" class="refused-edge"/>\n')
out.append('  <text x="445" y="201" text-anchor="middle" class="refused-label">✗</text>\n')
label(290, 172, "a word could be wfctl", "refused-label")
codes(195, [f"E{i}" for i in range(1, 9)], "threat-caught")
out.append('\n  <line x1="130" y1="295" x2="448" y2="295" class="edge" marker-end="url(#arrow)"/>\n')
label(290, 272, "wfctl hidden on purpose")
codes(295, [f"E{i}" for i in range(9, 15)], "threat-accepted")
out.append('  <line x1="600" y1="295" x2="738" y2="295" class="edge" marker-end="url(#arrow)"/>\n')
label(669, 284, "runs with no prompt")
out.append(f'\n  <text x="20" y="{H - 20}" class="caption">The guard lets a fixed file name through and still refuses a word that could be wfctl.</text>\n</svg>\n')
open(f"{ROOT}/docs/architecture/drawings/guard-reads-fixed-file-names-data-flow.svg", "w").write("".join(out))
