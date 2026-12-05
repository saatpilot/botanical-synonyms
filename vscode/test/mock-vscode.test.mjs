// Smoke test of the bundled extension with a minimal fake "vscode" module and a fake network.
import { test } from "node:test";
import assert from "node:assert/strict";
import Module, { createRequire } from "node:module";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const require = createRequire(import.meta.url);
const root = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const commands = new Map();
const shown = { picks: null, info: [], clipboard: "", opened: [] };
let pickChoice = (items) => items.find((i) => i.action === "replace");
const doc = { lines: ["Wir säen Nepeta cataria L. aus."] };
const editor = {
  document: { lineAt: (i) => ({ text: doc.lines[i] }), getText: () => doc.lines.join("\n"), positionAt: (o) => ({ line: 0, character: o }) },
  selection: { start: { line: 0, character: 12 }, end: { line: 0, character: 12 } },
  async edit(fn) { fn({ replace: (range, text) => { const l = doc.lines[range.start.line]; doc.lines[range.start.line] = l.slice(0, range.start.character) + text + l.slice(range.end.character); } }); return true; },
};
const vscodeMock = {
  commands: { registerCommand: (id, fn) => { commands.set(id, fn); return { dispose() {} }; } },
  window: {
    activeTextEditor: editor,
    showQuickPick: async (items) => { shown.picks = items; return pickChoice(items); },
    showInputBox: async () => "",
    showInformationMessage: (m) => shown.info.push(m),
    showErrorMessage: (m) => shown.info.push("ERR " + m),
    setStatusBarMessage: () => {},
    withProgress: (_o, task) => task(),
  },
  workspace: { getConfiguration: () => ({ get: (_k, d) => d }), openTextDocument: async () => ({}) },
  env: { language: "en", clipboard: { writeText: async (t) => { shown.clipboard = t; } }, openExternal: async (u) => { shown.opened.push(u.toString()); } },
  Uri: { parse: (s) => ({ toString: () => s }) },
  Range: class { constructor(a, b, c, d) { this.start = { line: a, character: b }; this.end = { line: c, character: d }; } },
  Selection: class {},
  ProgressLocation: { Notification: 15 }, QuickPickItemKind: { Separator: -1 }, TextEditorRevealType: { InCenter: 2 }, ViewColumn: { Beside: -2 },
};
const original = Module._load;
Module._load = function (request, ...rest) { return request === "vscode" ? vscodeMock : original.call(this, request, ...rest); };

const json = (data) => Promise.resolve({ ok: true, status: 200, json: async () => data });
globalThis.fetch = (url) => {
  if (url.includes("/match/nameusage")) return json({ type: "exact", usage: { id: "ACC9", name: "Nepeta cataria", authorship: "L.", rank: "species", status: "accepted", classification: [{ rank: "family", name: "Lamiaceae" }, { rank: "kingdom", name: "Plantae" }] } });
  if (url.includes("/synonyms")) return json({ heterotypic: [{ id: "s1", name: { scientificName: "Calamintha cataria", authorship: "Moench" }, status: "synonym" }] });
  if (url.includes("/species/match")) return json({ usageKey: 5, matchType: "EXACT", rank: "SPECIES", status: "ACCEPTED", confidence: 99, canonicalName: "Nepeta cataria", kingdom: "Plantae" });
  return json({ results: [{ language: "eng", vernacularName: "Catnip" }], endOfRecords: true });
};

test("commands register and edit the document", async () => {
  const ext = require(resolve(root, "out/extension.js"));
  ext.activate({ extensionPath: root, subscriptions: [] });
  assert.deepEqual([...commands.keys()].sort(), ["saatpilot.listPlantNames", "saatpilot.lookup", "saatpilot.openWebsite", "saatpilot.replaceWithAccepted", "saatpilot.showReport"]);

  // lookup + pick a synonym -> replaces name in text
  pickChoice = (items) => items.find((i) => i.value === "Calamintha cataria");
  await commands.get("saatpilot.lookup")();
  assert.ok(shown.picks.some((i) => i.label === "Nepeta cataria L."));
  assert.equal(doc.lines[0], "Wir säen Calamintha cataria aus.");

  // replace with accepted name (cursor sits on the synonym now)
  doc.lines[0] = "Wir säen Nepeta cataria L. aus.";
  await commands.get("saatpilot.replaceWithAccepted")();
  assert.equal(doc.lines[0], "Wir säen Nepeta cataria aus.");

  // pick the homepage entry
  pickChoice = (items) => items.find((i) => i.value === "https://www.saatpilot.de");
  doc.lines[0] = "Wir säen Nepeta cataria L. aus.";
  await commands.get("saatpilot.lookup")();
  assert.deepEqual(shown.opened, ["https://www.saatpilot.de"]);
});
