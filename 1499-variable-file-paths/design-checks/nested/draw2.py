"""Draw the replacement record's data-flow drawing from the skill's skeleton styles."""
import re

ROOT = "/home/pfms/wfctl/wt/1499-variable-file-paths"
style = open(f"{ROOT}/.agents/skills/design-levels/references/drawing-style.md").read()
style = re.search(r"  <style>.*?</style>\n  <defs>.*?</defs>\n", style, re.S)[0]
W, H = 1060, 400
MID = 375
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
    x = MID - step * (len(names) - 1) / 2
    for n in names:
        if kind == "threat-let-through":
            out.append(f'  <rect x="{x - 12:g}" y="{y - 11}" width="24" height="22" class="{kind}"/>\n')
        else:
            out.append(f'  <circle cx="{x:g}" cy="{y}" r="12" class="{kind}"/>\n')
        out.append(f'  <text x="{x:g}" y="{y + 4}" text-anchor="middle" class="threat-code">{n}</text>\n')
        x += step


def arrow(x1, x2, y):
    out.append(f'  <line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" class="edge" marker-end="url(#arrow)"/>\n')


box(20, 50, 110, 290, "agent")
box(620, 50, 150, 290, "worktree", "guard")
box(920, 65, 120, 60, "reads files")
box(920, 265, 120, 60, "person-only", "command")
arrow(130, 618, 95)
label(MID, 72, "file name is fixed")
codes(95, [f"L{i}" for i in range(1, 7)], "threat-let-through")
arrow(770, 918, 95)
label(844, 84, "runs")
out.append('  <line x1="130" y1="195" x2="610" y2="195" class="refused-edge"/>\n')
out.append('  <text x="615" y="201" text-anchor="middle" class="refused-label">✗</text>\n')
label(MID, 172, "a word could be wfctl", "refused-label")
codes(195, [f"E{i}" for i in range(1, 15)], "threat-caught")
arrow(130, 618, 295)
label(MID, 272, "a form the guard gives up")
codes(295, [f"E{i}" for i in range(15, 23)], "threat-accepted")
arrow(770, 918, 295)
label(844, 284, "runs with no prompt")
out.append(f'  <text x="20" y="{H - 20}" class="caption">The guard skips a fixed file path and still refuses a word that could be wfctl.</text>\n</svg>\n')
open(f"{ROOT}/docs/architecture/drawings/guard-skips-fixed-file-paths-data-flow.svg", "w").write("".join(out))
