// SaatPilot botanical synonyms for VS Code - https://www.saatpilot.de
// Source: https://github.com/saatpilot/botanical-synonyms (MIT)
import * as vscode from "vscode";
import { readFileSync } from "node:fs";
import { join } from "node:path";
import { lookupTaxon, normalizeQueryName } from "./api.js";
import { findPlantNames } from "./detect.js";
import { formatRecord } from "./format.js";
import { buildPickItems, nameFromPosition } from "./core.js";
import { normalizeLang, uiText } from "./i18n.js";

const CACHE_TTL_MS = 6 * 60 * 60 * 1000;

export function activate(context) {
  let genera = null;
  const cache = new Map();
  const loadGenera = () => {
    if (!genera) {
      const file = join(context.extensionPath, "data", "genera.txt");
      genera = new Set(readFileSync(file, "utf8").split("\n").map((l) => l.trim()).filter(Boolean));
    }
    return genera;
  };
  const config = () => vscode.workspace.getConfiguration("saatpilot");
  const language = () => normalizeLang(config().get("language", "auto"), vscode.env.language);
  const text = () => uiText(language());

  async function lookup(name) {
    const key = normalizeQueryName(name).toLowerCase();
    const hit = cache.get(key);
    if (hit && Date.now() - hit.at < CACHE_TTL_MS) return hit.record;
    const record = await lookupTaxon(name);
    if (key) cache.set(key, { at: Date.now(), record });
    return record;
  }

  function target(editor) {
    if (!editor) return null;
    const doc = editor.document;
    const sel = editor.selection;
    const lines = [];
    for (let i = sel.start.line; i <= sel.end.line; i++) lines[i] = doc.lineAt(i).text;
    return nameFromPosition(lines, sel.start, sel.end, loadGenera());
  }

  async function replaceRange(editor, found, text) {
    const range = new vscode.Range(found.range.line, found.range.start, found.range.line, found.range.end);
    await editor.edit((builder) => builder.replace(range, text));
  }

  async function withRecord(name) {
    return vscode.window.withProgress(
      { location: vscode.ProgressLocation.Notification, title: `SaatPilot: ${name}` },
      () => lookup(name)
    );
  }

  function reportError(error) {
    vscode.window.showErrorMessage(text().lookupFailed.replace("{message}", error.message));
  }

  async function runLookup() {
    const editor = vscode.window.activeTextEditor;
    let found = target(editor);
    let name = found ? found.name : "";
    if (!name) {
      name = (await vscode.window.showInputBox({
        title: "SaatPilot botanical synonyms",
        prompt: text().promptName,
        placeHolder: "Nepeta cataria",
      })) || "";
      found = null;
    }
    if (!name.trim()) return;
    let record;
    try {
      record = await withRecord(name.trim());
    } catch (error) {
      return reportError(error);
    }
    if (!record.found) {
      vscode.window.showInformationMessage(formatRecord(record, { lang: language() }).split("\n").slice(0, 2).join(" – "));
      return;
    }
    const items = buildPickItems(record, { lang: language(), includeAuthor: config().get("replacement.includeAuthor", false) })
      .map((i) => (i.kind === "separator" ? { kind: vscode.QuickPickItemKind.Separator, label: i.label } : i));
    const picked = await vscode.window.showQuickPick(items, {
      title: `${record.acceptedName}`,
      placeHolder: text().pickPlaceholder,
      matchOnDescription: true,
    });
    if (!picked) return;
    if (picked.action === "open") await vscode.env.openExternal(vscode.Uri.parse(picked.value));
    else if (picked.action === "copy") await vscode.env.clipboard.writeText(picked.value);
    else if (picked.action === "replace") {
      if (editor && found) await replaceRange(editor, found, picked.value);
      else await vscode.env.clipboard.writeText(picked.value);
    }
  }

  async function runReplaceAccepted() {
    const editor = vscode.window.activeTextEditor;
    const found = target(editor);
    if (!found) {
      vscode.window.showInformationMessage(text().noCursor);
      return;
    }
    let record;
    try {
      record = await withRecord(found.name);
    } catch (error) {
      return reportError(error);
    }
    if (!record.found) {
      vscode.window.showInformationMessage(formatRecord(record, { lang: language() }).split("\n").slice(0, 2).join(" – "));
      return;
    }
    const items = buildPickItems(record, { lang: language(), includeAuthor: config().get("replacement.includeAuthor", false) });
    const accepted = items.find((i) => i.action === "replace");
    await replaceRange(editor, found, accepted.value);
    vscode.window.setStatusBarMessage(`SaatPilot: ${found.display} → ${accepted.value}`, 5000);
  }

  async function runListNames() {
    const editor = vscode.window.activeTextEditor;
    if (!editor) return;
    const text = editor.document.getText();
    const matches = findPlantNames(text, loadGenera());
    if (!matches.length) {
      vscode.window.showInformationMessage(text().noneInDoc);
      return;
    }
    const items = matches.map((m) => ({
      label: m.lookupName,
      description: m.displayName !== m.lookupName ? m.displayName : "",
      detail: `${text().line} ${editor.document.positionAt(m.start).line + 1}`,
      match: m,
    }));
    const picked = await vscode.window.showQuickPick(items, {
      title: text().namesInDoc,
      matchOnDescription: true,
    });
    if (!picked) return;
    const start = editor.document.positionAt(picked.match.start);
    const end = editor.document.positionAt(picked.match.end);
    editor.selection = new vscode.Selection(start, end);
    editor.revealRange(new vscode.Range(start, end), vscode.TextEditorRevealType.InCenter);
  }

  async function runShowReport() {
    const editor = vscode.window.activeTextEditor;
    const found = target(editor);
    const name = found ? found.name : (await vscode.window.showInputBox({ prompt: text().promptName, placeHolder: "Nepeta cataria" })) || "";
    if (!name.trim()) return;
    try {
      const record = await withRecord(name.trim());
      const doc = await vscode.workspace.openTextDocument({ language: "markdown", content: "```\n" + formatRecord(record, { lang: language() }) + "\n```\n" });
      await vscode.window.showTextDocument(doc, { preview: true, viewColumn: vscode.ViewColumn.Beside });
    } catch (error) {
      reportError(error);
    }
  }

  context.subscriptions.push(
    vscode.commands.registerCommand("saatpilot.lookup", runLookup),
    vscode.commands.registerCommand("saatpilot.replaceWithAccepted", runReplaceAccepted),
    vscode.commands.registerCommand("saatpilot.listPlantNames", runListNames),
    vscode.commands.registerCommand("saatpilot.showReport", runShowReport),
    vscode.commands.registerCommand("saatpilot.openWebsite", () => vscode.env.openExternal(vscode.Uri.parse("https://www.saatpilot.de")))
  );
}

export function deactivate() {}
