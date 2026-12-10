"""Check a model of wfctl's contexts against its own rules and against the code.

Usage: check_model.py <model.json> <code-facts.json> [likec4|structurizr]

The model side is read from the tool's own JSON export, so the check never
parses the DSL. Each finding is one line; the exit code is the finding count.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict

model_path, facts_path = sys.argv[1], sys.argv[2]
flavor = sys.argv[3] if len(sys.argv) > 3 else "likec4"
facts = json.load(open(facts_path))


def load_likec4(d: dict) -> tuple[dict, list]:
    elements = {}
    for e in d["elements"].values():
        elements[e["id"]] = {
            "kind": e["kind"], "tags": set(e.get("tags") or []),
            "package": (e.get("metadata") or {}).get("package"), "title": e["title"],
        }
    rels = [{"src": r["source"]["model"], "dst": r["target"]["model"],
             "kind": r.get("kind"), "label": r.get("title") or ""}
            for r in d["relations"].values()]
    return elements, rels


def load_structurizr(d: dict) -> tuple[dict, list]:
    elements, rels = {}, []
    by_id = {}
    for s in d["model"].get("softwareSystems", []):
        props = s.get("properties") or {}
        tags = {t.strip().lower() for t in (s.get("tags") or "").split(",")}
        key = props.get("key", s["id"])
        by_id[s["id"]] = key
        kind = props.get("kind", "outside")
        elements[key] = {"kind": kind, "tags": tags, "package": props.get("package"),
                         "title": s["name"]}
    for s in d["model"].get("softwareSystems", []):
        for r in s.get("relationships", []):
            tags = {t.strip().lower() for t in (r.get("tags") or "").split(",")}
            kind = "imports" if "imports" in tags else "flow"
            rels.append({"src": by_id[r["sourceId"]], "dst": by_id[r["destinationId"]],
                         "kind": kind, "label": r.get("description") or ""})
    return elements, rels


elements, rels = (load_likec4 if flavor == "likec4" else load_structurizr)(
    json.load(open(model_path)))
findings: list[str] = []

# 1. Ownership and cardinality: every context and shared package names exactly
#    one package, no two name the same one, and the set matches the domain page.
packages = defaultdict(list)
for key, e in elements.items():
    if e["kind"] in ("context", "shared"):
        if not e["package"]:
            findings.append(f"ownership: {key} names no package")
        else:
            packages[e["package"]].append(key)
for pkg, keys in packages.items():
    if len(keys) > 1:
        findings.append(f"cardinality: package {pkg} is owned by {', '.join(keys)}")
missing = set(facts["packages"]) - set(packages)
extra = set(packages) - set(facts["packages"])
for p in sorted(missing):
    findings.append(f"domain page: package {p} has no element in the model")
for p in sorted(extra):
    findings.append(f"domain page: model element names package {p}, which the page doesn't list")

pkg_of = {k: e["package"] for k, e in elements.items() if e["package"]}
imports = [r for r in rels if r["kind"] == "imports"]

# 2. Model-to-code conformance: every import arrow is an import the code has,
#    and every import the code has is an arrow.
code = {(i["from"], i["to"]): i for i in facts["imports"]}
drawn = {}
for r in imports:
    pair = (pkg_of.get(r["src"]), pkg_of.get(r["dst"]))
    drawn[pair] = r
    if pair not in code:
        findings.append(f"conformance: model draws {pair[0]} -> {pair[1]}, the code has no such import")
for pair, i in code.items():
    if pair not in drawn:
        findings.append(f"conformance: code imports {pair[0]} -> {pair[1]} "
                        f"({i['example']}), the model has no arrow")

# 3. Labels: an import arrow's label names the modules it reaches.
for pair, r in drawn.items():
    if pair in code and r["label"]:
        said = {m.strip() for m in r["label"].split(",")}
        have = set(code[pair]["modules"]) or {pair[1]}
        if said != have:
            findings.append(f"label: {pair[0]} -> {pair[1]} says {sorted(said)}, code reaches {sorted(have)}")

# 4. Direction: an element tagged stable doesn't import one tagged volatile.
for r in imports:
    s, d = elements[r["src"]], elements[r["dst"]]
    if "stable" in s["tags"] and "volatile" in d["tags"]:
        findings.append(f"direction: {r['src']} (stable) imports {r['dst']} (volatile)")

# 5. Cycles among imports.
graph = defaultdict(set)
for r in imports:
    graph[r["src"]].add(r["dst"])
seen_cycles = set()
for a in list(graph):
    for b in graph[a]:
        if a in graph.get(b, ()) and frozenset((a, b)) not in seen_cycles:
            seen_cycles.add(frozenset((a, b)))
            findings.append(f"cycle: {a} <-> {b}")


def reaches(start: str) -> set[str]:
    found: set[str] = set()
    todo = [start]
    while todo:
        for nxt in graph.get(todo.pop(), set()) - found:
            found.add(nxt)
            todo.append(nxt)
    return found


# Longer cycles: elements that all reach each other.
reach = {a: reaches(a) for a in list(graph)}
for group in sorted({tuple(sorted({a} | {b for b in reach[a] if a in reach.get(b, ())})) for a in reach}):
    if len(group) > 2:
        findings.append(f"cycle: {', '.join(group)}")

# 6. The Context Map rule the import check enforces: a context imports another
#    only along a map arrow from the imported context to the importer.
title = {k: e["title"] for k, e in elements.items()}
flows = {(r["src"], r["dst"]) for r in rels if r["kind"] == "flow"}
for r in imports:
    if elements[r["src"]]["kind"] == "context" and elements[r["dst"]]["kind"] == "context":
        if (r["dst"], r["src"]) not in flows:
            findings.append(f"map: {r['src']} imports {r['dst']} with no map arrow {r['dst']} -> {r['src']}")

for f in findings:
    print(f)
print(f"{len(findings)} finding(s)")
sys.exit(min(len(findings), 100))
