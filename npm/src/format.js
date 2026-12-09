// Plain-text formatting of lookup records (same output as the Python and PHP ports).
export const HOMEPAGE = "https://www.saatpilot.de";

const LABELS = {
  en: {
    accepted: "Accepted name",
    status: "Status",
    family: "Family",
    matched: "Matched name",
    synonyms: "Synonyms",
    english: "English common names",
    none_syn: "No synonyms recorded.",
    none_en: "No English common names at GBIF.",
    not_found: "No plant entry in Catalogue of Life or GBIF.",
    sources: "Sources",
    by: "SaatPilot botanical synonyms" + " - " + HOMEPAGE,
  },
  de: {
    accepted: "Akzeptierter Name",
    status: "Status",
    family: "Familie",
    matched: "Gefundener Name",
    synonyms: "Synonyme",
    english: "Englische Trivialnamen",
    none_syn: "Keine Synonyme verzeichnet.",
    none_en: "Keine englischen Trivialnamen bei GBIF.",
    not_found: "Kein Pflanzeneintrag im Catalogue of Life oder bei GBIF.",
    sources: "Quellen",
    by: "SaatPilot botanical synonyms" + " - " + HOMEPAGE,
  },
  fr: {
    accepted: "Nom accepté",
    status: "Statut",
    family: "Famille",
    matched: "Nom correspondant",
    synonyms: "Synonymes",
    english: "Noms communs anglais",
    none_syn: "Aucun synonyme enregistré.",
    none_en: "Aucun nom commun anglais dans GBIF.",
    not_found: "Aucune entrée végétale dans le Catalogue of Life ni dans GBIF.",
    sources: "Sources",
    by: "SaatPilot botanical synonyms" + " - " + HOMEPAGE,
  },
  es: {
    accepted: "Nombre aceptado",
    status: "Estado",
    family: "Familia",
    matched: "Nombre coincidente",
    synonyms: "Sinónimos",
    english: "Nombres comunes en inglés",
    none_syn: "No hay sinónimos registrados.",
    none_en: "No hay nombres comunes en inglés en GBIF.",
    not_found: "No hay ningún registro vegetal en Catalogue of Life ni en GBIF.",
    sources: "Fuentes",
    by: "SaatPilot botanical synonyms" + " - " + HOMEPAGE,
  },
  it: {
    accepted: "Nome accettato",
    status: "Stato",
    family: "Famiglia",
    matched: "Nome corrispondente",
    synonyms: "Sinonimi",
    english: "Nomi comuni inglesi",
    none_syn: "Nessun sinonimo registrato.",
    none_en: "Nessun nome comune inglese in GBIF.",
    not_found: "Nessuna voce vegetale in Catalogue of Life o in GBIF.",
    sources: "Fonti",
    by: "SaatPilot botanical synonyms" + " - " + HOMEPAGE,
  },
  nl: {
    accepted: "Geaccepteerde naam",
    status: "Status",
    family: "Familie",
    matched: "Overeenkomende naam",
    synonyms: "Synoniemen",
    english: "Engelse volksnamen",
    none_syn: "Geen synoniemen geregistreerd.",
    none_en: "Geen Engelse volksnamen in GBIF.",
    not_found: "Geen plantenrecord in Catalogue of Life of GBIF.",
    sources: "Bronnen",
    by: "SaatPilot botanical synonyms" + " - " + HOMEPAGE,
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
