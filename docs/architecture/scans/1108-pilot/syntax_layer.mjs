// What the diagram languages' own parsers say about M1 (an arrow to an undefined
// element) and M2 (a duplicate id), with no rule script on top.
import { Graphviz } from "@hpcc-js/wasm-graphviz";
import { parse } from "@mermaid-js/parser";

const gv = await Graphviz.load();
const tryDot = (name, src) => {
  try {
    const json = JSON.parse(gv.dot(src, "dot_json"));
    console.log(`graphviz ${name}: accepted, ${json.objects?.length ?? 0} nodes, ${json.edges?.length ?? 0} edges`);
  } catch (e) {
    console.log(`graphviz ${name}: rejected: ${String(e).slice(0, 120)}`);
  }
};
tryDot("M1", 'digraph { guard [label="Worktree guard"]; evidence [label="Evidence"]; guard -> evidance; }');
tryDot("M2", 'digraph { speckit [label="Spec Kit"]; speckit [label="Spec Kit again"]; }');

const tryMermaid = async (name, src) => {
  try {
    const ast = await parse("architecture", src);
    console.log(`mermaid architecture-beta ${name}: accepted, ${ast.services?.length ?? "?"} services, ${ast.edges?.length ?? "?"} edges`);
  } catch (e) {
    console.log(`mermaid architecture-beta ${name}: rejected: ${String(e.message ?? e).slice(0, 160)}`);
  }
};
await tryMermaid("M1", "architecture-beta\n  service guard(server)[Worktree guard]\n  service evidence(server)[Evidence]\n  guard:R --> L:evidance\n");
await tryMermaid("M2", "architecture-beta\n  service speckit(server)[Spec Kit]\n  service speckit(server)[Spec Kit again]\n");
