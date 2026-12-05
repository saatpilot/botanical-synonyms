import { test } from "node:test";
import assert from "node:assert/strict";
import { createRequire } from "node:module";
import { findPlantNames, formatRecord, loadGenera, lookupTaxon, normalizeQueryName, HOMEPAGE } from "../dist/index.mjs";

const require = createRequire(import.meta.url);

test("genera list is bundled", () => {
  const genera = loadGenera();
  assert.ok(genera.size > 40000);
  assert.ok(genera.has("Nepeta"));
});

test("detects names with author, hybrid and rank", () => {
  const text = "We sowed Psophocarpus tetragonolobus (L.) DC. and Nepeta cataria next to Mentha x piperita. The garden is nice.";
  const hits = findPlantNames(text);
  assert.deepEqual(hits.map((h) => h.lookupName), ["Psophocarpus tetragonolobus", "Nepeta cataria", "Mentha × piperita"]);
  assert.equal(hits[0].displayName, "Psophocarpus tetragonolobus (L.) DC.");
  assert.deepEqual(findPlantNames("Brassica oleracea var. capitata grows. Rosa the plant.").map((h) => h.lookupName), ["Brassica oleracea var. capitata"]);
});

test("normalizes query names", () => {
  assert.equal(normalizeQueryName("  Mentha  x piperita "), "Mentha × piperita");
  assert.equal(normalizeQueryName("abc"), "");
});

test("CommonJS build works too", () => {
  const cjs = require("../dist/index.cjs");
  assert.equal(typeof cjs.lookupTaxon, "function");
  assert.ok(cjs.loadGenera().has("Rosa"));
  assert.equal(cjs.findPlantNames("Nepeta cataria L.")[0].lookupName, "Nepeta cataria");
});

test("lookupTaxon with a fake fetch + formatRecord", async () => {
  const json = (data) => Promise.resolve({ ok: true, status: 200, json: async () => data });
  const fake = (url) => {
    if (url.includes("/match/nameusage")) {
      return json({ type: "exact", usage: { id: "ACC9", name: "Nepeta cataria", authorship: "L.", rank: "species", status: "accepted",
        classification: [{ rank: "family", name: "Lamiaceae" }, { rank: "kingdom", name: "Plantae" }] } });
    }
    if (url.includes("/synonyms")) return json({ heterotypic: [{ id: "s1", name: { scientificName: "Calamintha cataria", authorship: "Moench" }, status: "synonym" }] });
    if (url.includes("/species/match")) return json({ usageKey: 5, matchType: "EXACT", rank: "SPECIES", status: "ACCEPTED", confidence: 99, canonicalName: "Nepeta cataria", kingdom: "Plantae" });
    return json({ results: [{ language: "eng", vernacularName: "Catnip" }], endOfRecords: true });
  };
  const record = await lookupTaxon("Nepeta cataria", fake);
  assert.equal(record.found, true);
  assert.equal(record.family, "Lamiaceae");
  assert.equal(record.synonyms[0].name, "Calamintha cataria");
  assert.deepEqual(record.englishNames, ["Catnip"]);
  const text = formatRecord(record, { lang: "de" });
  assert.match(text, /Akzeptierter Name: Nepeta cataria L\./);
  assert.ok(text.includes(HOMEPAGE));
});

test("live lookup (SAATPILOT_LIVE=1)", { skip: process.env.SAATPILOT_LIVE !== "1" }, async () => {
  const record = await lookupTaxon("Nepeta cataria");
  assert.equal(record.found, true);
  assert.equal(record.family, "Lamiaceae");
  assert.ok(record.synonyms.length > 0);
  assert.ok(record.englishNames.map((n) => n.toLowerCase()).includes("catnip"));
});
