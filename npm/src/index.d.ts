export const HOMEPAGE: "https://www.saatpilot.de";
export const SOURCE: "https://github.com/saatpilot/botanical-synonyms";

export interface Synonym {
  name: string;
  authorship: string;
  label: string;
  status: string;
  rank: string;
  kind: "homotypic" | "heterotypic" | string;
  id?: string;
}

export interface TaxonLink {
  source: "COL" | "GBIF" | string;
  url: string;
}

export interface TaxonRecord {
  found: boolean;
  query: string;
  source?: "col" | "gbif";
  matchedName?: string;
  matchedStatus?: string;
  acceptedName?: string;
  acceptedStatus?: string;
  acceptedId?: string;
  rank?: string;
  family?: string;
  synonyms?: Synonym[];
  englishNames?: string[];
  links?: TaxonLink[];
}

export interface PlantMatch {
  /** Start index in the input string (UTF-16 code units). */
  start: number;
  /** End index (exclusive), including a trailing author citation. */
  end: number;
  /** Genus + epithet [+ rank + infraspecific epithet], ready for lookupTaxon(). */
  lookupName: string;
  /** The name as written, including the author citation. */
  displayName: string;
}

export type FetchLike = (
  url: string,
  init?: Record<string, unknown>
) => Promise<{ ok: boolean; status: number; json(): Promise<unknown> }>;

export interface FormatOptions {
  mode?: "synonyms" | "vernacular" | "both";
  lang?: "en" | "de" | "fr" | "es" | "it" | "nl";
  /** Maximum number of synonyms to print (0 = all). */
  limit?: number;
}

/** Normalise a name for lookup ("Mentha x piperita" -> "Mentha × piperita"); returns "" if unusable. */
export function normalizeQueryName(name: string): string;

/**
 * Look up a scientific plant name (accepted name, status, family, synonyms, English names).
 * Rejects if both Catalogue of Life and GBIF are unreachable.
 */
export function lookupTaxon(scientificName: string, fetchImpl?: FetchLike): Promise<TaxonRecord>;

/** Detect scientific plant names in text, fully offline. */
export function findPlantNames(text: string, genera?: Set<string> | string[]): PlantMatch[];

/** The bundled set of ~41,500 plant genus names. */
export function loadGenera(): Set<string>;

/** Render a lookup record as plain text. */
export function formatRecord(record: TaxonRecord, options?: FormatOptions): string;
