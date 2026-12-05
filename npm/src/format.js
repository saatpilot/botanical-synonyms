// Plain-text formatting of lookup records (same output as the Python and PHP ports).
export const HOMEPAGE = "https://www.saatpilot.de";

const LABELS = {
  en: {
    accepted: "Accepted name", status: "Status", family: "Family", matched: "Matched name",
    synonyms: "Synonyms", english: "English common names", none_syn: "No synonyms recorded.",
    none_en: "No English common names at GBIF.", not_found: "No plant entry in Catalogue of Life or GBIF.",
    sources: "Sources", by: "SaatPilot botanical synonyms - " + HOMEPAGE,
  },
  de: {
    accepted: "Akzeptierter Name", status: "Status", family: "Familie", matched: "Gefundener Name",
    synonyms: "Synonyme", english: "Englische Trivialnamen", none_syn: "Keine Synonyme verzeichnet.",
    none_en: "Keine englischen Trivialnamen bei GBIF.",
    not_found: "Kein Pflanzeneintrag im Catalogue of Life oder bei GBIF.",
    sources: "Quellen", by: "SaatPilot botanical synonyms - " + HOMEPAGE,
  },
};

/**
 * Render a lookup record as text.
 * @param {object} record result of lookupTaxon()
 * @param {{mode?: "synonyms"|"vernacular"|"both", lang?: "en"|"de", limit?: number}} [options]
 */
export function formatRecord(record, options = {}) {
  const { mode = "both", lang = "en", limit = 0 } = options;
  const t = LABELS[lang] || LABELS.en;
  if (!record || !record.found) return `${(record && record.query) || ""}\n${t.not_found}\n\n${t.by}`;
  const lines = [`${t.accepted}: ${record.acceptedName}`];
  if (record.matchedName && !["accepted", "provisionally accepted"].includes(record.matchedStatus)) {
    lines.push(`${t.matched}: ${record.matchedName} (${record.matchedStatus || ""})`);
  }
  lines.push(`${t.status}: ${record.acceptedStatus || ""}`);
  if (record.family) lines.push(`${t.family}: ${record.family}`);
  if (mode === "synonyms" || mode === "both") {
    const syns = record.synonyms || [];
    const shown = limit ? syns.slice(0, limit) : syns;
    lines.push("", `${t.synonyms} (${syns.length}):`);
    for (const s of shown) lines.push((s.kind === "homotypic" ? "  = " : "  - ") + s.label);
    if (limit && syns.length > limit) lines.push(`  … (+${syns.length - limit})`);
    if (!syns.length) lines.push("  " + t.none_syn);
  }
  if (mode === "vernacular" || mode === "both") {
    const names = record.englishNames || [];
    lines.push("", `${t.english} (${names.length}):`, "  " + (names.length ? names.join(", ") : t.none_en));
  }
  if (record.links && record.links.length) lines.push("", t.sources + ": " + record.links.map((l) => l.url).join("  "));
  lines.push("", t.by);
  return lines.join("\n");
}
