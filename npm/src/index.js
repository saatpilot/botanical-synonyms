// SaatPilot botanical synonyms - https://www.saatpilot.de
// Source: https://github.com/saatpilot/botanical-synonyms (MIT)
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { lookupTaxon, normalizeQueryName } from "./api.js";
import { findPlantNames as findWithGenera } from "./detect.js";
import { formatRecord, HOMEPAGE } from "./format.js";

export { lookupTaxon, normalizeQueryName, formatRecord, HOMEPAGE };
export const SOURCE = "https://github.com/saatpilot/botanical-synonyms";

let generaCache = null;

/** The bundled set of ~41,500 plant genus names (Catalogue of Life). */
export function loadGenera() {
  if (!generaCache) {
    const file = fileURLToPath(new URL("../data/genera.txt", import.meta.url));
    generaCache = new Set(readFileSync(file, "utf8").split("\n").map((l) => l.trim()).filter(Boolean));
  }
  return generaCache;
}

/**
 * Find scientific plant names in plain text (offline). Offsets are UTF-16 string indices.
 * @param {string} text
 * @param {Set<string>|string[]} [genera] custom genus list; defaults to the bundled list
 */
export function findPlantNames(text, genera) {
  const set = genera ? (genera instanceof Set ? genera : new Set(genera)) : loadGenera();
  return findWithGenera(String(text || ""), set);
}
