// Render a DOT file to SVG with Graphviz compiled to WebAssembly: no browser, no system dot.
// Usage: node render.mjs <in.dot> <out.svg>
import { Graphviz } from "@hpcc-js/wasm-graphviz";
import { readFileSync, writeFileSync } from "node:fs";

const [, , input, output] = process.argv;
const graphviz = await Graphviz.load();
writeFileSync(output, graphviz.dot(readFileSync(input, "utf8"), "svg"));
console.error(`graphviz ${graphviz.version()} -> ${output}`);
