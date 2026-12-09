import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { spawnSync } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const source = path.join(root, "extension");
const dist = path.join(root, "dist");

function geckoManifest(manifest, { android = false, minVersion = "140.0", dataCollection = true, id = "botanical-synonyms@saatpilot.de" } = {}) {
  const copy = structuredClone(manifest);
  copy.background = { scripts: ["settings.js", "api.js", "background.js"] };
  copy.homepage_url = "https://www.saatpilot.de";
  const gecko = {
    id,
    strict_min_version: minVersion,
  };
  if (dataCollection) {
    gecko.data_collection_permissions = { required: ["none"] };
  }
  copy.browser_specific_settings = { gecko };
  if (android) {
    copy.browser_specific_settings.gecko_android = { strict_min_version: "142.0" };
  }
  return copy;
}

const UNUSED_NAMES = new Set(["plant-genera.meta.json", "plant-genera.json"]);

function packageFile(file) {
  const relative = path.relative(source, file);
  if (!relative || relative.startsWith("..")) return true;
  const parts = relative.split(path.sep);
  if (parts.some((part) => part.startsWith(".") || part === "__MACOSX")) return false;
  if (UNUSED_NAMES.has(path.basename(file))) return false;
  const suffix = path.extname(file).toLowerCase();
  if ([".md", ".map", ".txt", ".py"].includes(suffix)) return false;
  return true;
}

function stage(name, manifest) {
  const directory = path.join(dist, name);
  rmSync(directory, { recursive: true, force: true });
  mkdirSync(directory, { recursive: true });
  cpSync(source, directory, {
    recursive: true,
    filter: packageFile,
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
  ["opera", chromeManifest, "saatpilot-botanical-synonyms-opera.zip"],
  ["firefox", geckoManifest(chromeManifest, { android: true, minVersion: "140.0" }), "saatpilot-botanical-synonyms-firefox.zip"],
  ["thunderbird", geckoManifest(chromeManifest, { android: true, minVersion: "140.0", dataCollection: true, id: "botanical-synonyms-tb@saatpilot.de" }), "saatpilot-botanical-synonyms-thunderbird.xpi"],
  ["safari", chromeManifest, null],
];

for (const [name, manifest, archive] of targets) {
  const directory = stage(name, manifest);
  if (archive) zipDirectory(directory, path.join(dist, archive));
  console.log("built", name);
}

const firefoxZip = path.join(dist, "saatpilot-botanical-synonyms-firefox.zip");
const firefoxXpi = path.join(dist, "saatpilot-botanical-synonyms-firefox.xpi");
writeFileSync(firefoxXpi, readFileSync(firefoxZip));
console.log("built firefox.xpi");
