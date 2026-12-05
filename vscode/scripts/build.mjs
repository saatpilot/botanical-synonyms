import { build } from "esbuild";
await build({
  entryPoints: ["src/extension.js"],
  bundle: true,
  platform: "node",
  format: "cjs",
  target: "node18",
  external: ["vscode"],
  outfile: "out/extension.js",
  minify: false,
  banner: { js: "/* SaatPilot Botanical Synonyms - https://www.saatpilot.de - MIT - https://github.com/saatpilot/botanical-synonyms */" },
});
await build({
  entryPoints: ["src/core.js"],
  bundle: true,
  platform: "node",
  format: "cjs",
  target: "node18",
  outfile: "out/core.cjs",
});
console.log("built out/extension.js");
