import { build } from "esbuild";
import { copyFileSync, rmSync } from "node:fs";

rmSync("dist", { recursive: true, force: true });
const banner = "/* SaatPilot botanical synonyms - https://www.saatpilot.de - MIT - https://github.com/saatpilot/botanical-synonyms */";
const common = { entryPoints: ["src/index.js"], bundle: true, platform: "node", target: "node18", packages: "external", banner: { js: banner } };
await build({ ...common, format: "esm", outfile: "dist/index.mjs" });
await build({
  ...common,
  format: "cjs",
  outfile: "dist/index.cjs",
  define: { "import.meta.url": "__importMetaUrl" },
  banner: { js: banner + "\nconst __importMetaUrl = require('node:url').pathToFileURL(__filename).href;" },
});
console.log("built dist/index.mjs and dist/index.cjs");
copyFileSync("src/index.d.ts", "dist/index.d.mts");
copyFileSync("src/index.d.ts", "dist/index.d.cts");
copyFileSync("src/index.d.ts", "dist/index.d.ts");
