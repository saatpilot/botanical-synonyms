import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { spawnSync } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const source = path.join(root, "extension");
const dist = path.join(root, "dist");

function firefoxManifest(manifest) {
  const copy = structuredClone(manifest);
  copy.background = { scripts: ["settings.js", "api.js", "background.js"] };
  copy.browser_specific_settings = {
    gecko: {
      id: "botanical-synonyms@saatpilot.de",
      strict_min_version: "140.0",
      data_collection_permissions: {
        required: ["none"],
      },
    },
    gecko_android: {
      strict_min_version: "142.0",
    },
  };
  return copy;
}

function stage(name, manifest) {
  const directory = path.join(dist, name);
  rmSync(directory, { recursive: true, force: true });
  mkdirSync(directory, { recursive: true });
  cpSync(source, directory, {
    recursive: true,
    filter: (file) => !file.endsWith("plant-genera.json"),
  });
  writeFileSync(path.join(directory, "manifest.json"), JSON.stringify(manifest, null, 2) + "\n");
  return directory;
}

function zipDirectory(directory, zipPath) {
  rmSync(zipPath, { force: true });
  const result = spawnSync(
    "python3",
    [
      "-c",
      `import pathlib, sys, zipfile
root = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])
with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as archive:
    for path in sorted(root.rglob("*")):
        if path.is_file():
            archive.write(path, path.relative_to(root).as_posix())
`,
      directory,
      zipPath,
    ],
    { stdio: "inherit" }
  );
  if (result.status !== 0) process.exit(result.status ?? 1);
}

const chromeManifest = JSON.parse(readFileSync(path.join(source, "manifest.json"), "utf8"));
rmSync(dist, { recursive: true, force: true });
mkdirSync(dist, { recursive: true });

const targets = [
  ["chrome", chromeManifest, "saatpilot-botanical-synonyms-chrome.zip"],
  ["edge", chromeManifest, "saatpilot-botanical-synonyms-edge.zip"],
  ["firefox", firefoxManifest(chromeManifest), "saatpilot-botanical-synonyms-firefox.zip"],
  ["safari", chromeManifest, null],
];

for (const [name, manifest, archive] of targets) {
  const directory = stage(name, manifest);
  if (archive) zipDirectory(directory, path.join(dist, archive));
  console.log("built", name);
}
