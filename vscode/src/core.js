// Pure helpers (no vscode dependency) so they can be unit-tested.
import { findPlantNames } from "./detect.js";

/** Plain accepted name without author, e.g. "Nepeta cataria L." -> "Nepeta cataria". */
export function plainName(label) {
  const m = /^([A-ZÀ-ÖØ-Þ][a-zà-öø-ÿ-]+(?: × | )[a-z-]+(?: (?:subsp\.|var\.|subvar\.|f\.) [a-z-]+)?)/.exec(String(label || "").trim())
    || /^(×?[A-ZÀ-ÖØ-Þ][a-zà-öø-ÿ-]+ ×? ?[a-z-]+(?: (?:subsp\.|var\.|subvar\.|f\.) [a-z-]+)?)/.exec(String(label || "").trim());
  return m ? m[1] : String(label || "").trim();
}

/**
 * Determine which text to look up and which range to replace.
 * @param {string[]} lines document lines (or only the cursor line)
 * @param {{line:number, character:number}} start selection start
 * @param {{line:number, character:number}} end selection end
 * @param {Set<string>} genera
 * @returns {{name: string, range: {line:number, start:number, end:number}|null, display: string}|null}
 */
export function nameFromPosition(lines, start, end, genera) {
  const sameLine = start.line === end.line;
  if (sameLine && end.character > start.character) {
    const selected = lines[start.line].slice(start.character, end.character).trim();
    if (selected) {
      const hits = findPlantNames(selected, genera);
      const hit = hits.length === 1 ? hits[0] : null;
      return { name: hit ? hit.lookupName : selected, display: selected, range: { line: start.line, start: start.character, end: end.character } };
    }
  }
  const text = lines[start.line] || "";
  const hit = findPlantNames(text, genera).find((m) => start.character >= m.start && start.character <= m.end);
  if (!hit) return null;
  // Replace only genus + epithet (+ rank): keep trailing author citation untouched unless the user selects it.
  return { name: hit.lookupName, display: hit.displayName, range: { line: start.line, start: hit.start, end: hit.end } };
}

/** Build the entries of the result picker. */
export function buildPickItems(record, options = {}) {
  const items = [];
  const lang = options.lang === "de" ? "de" : "en";
  const T = lang === "de"
    ? { acc: "Akzeptierter Name", syn: "Synonyme", eng: "Englische Trivialnamen", src: "Quellen", replace: "Im Text ersetzen", copy: "In die Zwischenablage", open: "Im Browser öffnen", by: "SaatPilot – botanische Synonyme" }
    : { acc: "Accepted name", syn: "Synonyms", eng: "English common names", src: "Sources", replace: "Replace in text", copy: "Copy to clipboard", open: "Open in browser", by: "SaatPilot botanical synonyms" };
  const includeAuthor = options.includeAuthor === true;
  items.push({ kind: "separator", label: T.acc });
  items.push({
    action: "replace",
    value: includeAuthor ? record.acceptedName : plainName(record.acceptedName),
    label: record.acceptedName,
    description: [record.acceptedStatus, record.family].filter(Boolean).join(" · "),
    detail: T.replace,
  });
  const synonyms = record.synonyms || [];
  items.push({ kind: "separator", label: `${T.syn} (${synonyms.length})` });
  for (const s of synonyms) {
    items.push({
      action: "replace",
      value: includeAuthor ? s.label : s.name,
      label: s.label,
      description: s.kind === "homotypic" ? "= homotypic" : "heterotypic",
      detail: T.replace,
    });
  }
  const english = record.englishNames || [];
  if (english.length) {
    items.push({ kind: "separator", label: `${T.eng} (${english.length})` });
    for (const name of english) items.push({ action: "copy", value: name, label: name, detail: T.copy });
  }
  if (record.links && record.links.length) {
    items.push({ kind: "separator", label: T.src });
    for (const link of record.links) items.push({ action: "open", value: link.url, label: link.source, description: link.url, detail: T.open });
  }
  items.push({ kind: "separator", label: "" });
  items.push({ action: "open", value: "https://www.saatpilot.de", label: T.by, description: "https://www.saatpilot.de" });
  return items;
}
