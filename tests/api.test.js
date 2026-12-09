const test = require("node:test");
const assert = require("node:assert/strict");
const {
  interpretColMatch,
  interpretColSynonyms,
  interpretGbifMatch,
  interpretGbifVernacular,
  lookupTaxon,
  normalizeQueryName,
  cacheKeyFor,
  isCacheFresh,
  pruneIndex,
  SUCCESS_TTL_MS,
} = require("../extension/api.js");
const { normalizeSettings, normalizeHost, siteDisabled } = require("../extension/settings.js");

const colSynonymMatch = {
  type: "variant",
  usage: {
    id: "3WLP6",
    name: "Lycopersicon esculentum",
    authorship: "Mill.",
    label: "Lycopersicon esculentum Mill.",
    rank: "species",
    status: "synonym",
    classification: [
      { id: "4Y369", name: "Solanum lycopersicum", authorship: "L.", label: "Solanum lycopersicum L.", rank: "species", status: "accepted" },
      { id: "63SD9", name: "Solanum", rank: "genus", status: "accepted" },
      { id: "626XM", name: "Solanaceae", rank: "family", status: "accepted" },
      { id: "P", name: "Plantae", rank: "kingdom", status: "accepted" },
    ],
  },
};

const colSynonyms = {
  homotypic: [
    {
      id: "99QBX",
      label: "Lycopersicon lycopersicum (L.) H.Karst.",
      status: "synonym",
      name: { scientificName: "Lycopersicon lycopersicum", authorship: "(L.) H.Karst.", rank: "species" },
    },
  ],
  heterotypic: [
    {
      id: "3WLP6",
      label: "Lycopersicon esculentum Mill.",
      status: "synonym",
      name: { scientificName: "Lycopersicon esculentum", authorship: "Mill.", rank: "species" },
    },
    {
      id: "65YM9",
      label: "Amatula flava Medik.",
      status: "synonym",
      name: { scientificName: "Amatula flava", authorship: "Medik.", rank: "species" },
    },
  ],
};

function jsonResponse(data, ok = true) {
  return { ok, status: ok ? 200 : 500, json: async () => data };
}

test("Catalogue of Life match keeps species-level plant names and rejects the rest", () => {
  const parsed = interpretColMatch(colSynonymMatch);
  assert.equal(parsed.accepted.name, "Solanum lycopersicum");
  assert.equal(parsed.matched.status, "synonym");
  assert.equal(parsed.family, "Solanaceae");

  assert.equal(interpretColMatch({ type: "higherrank", usage: colSynonymMatch.usage }), null);
  assert.equal(interpretColMatch({ type: "none" }), null);
  const animal = structuredClone(colSynonymMatch);
  animal.usage.status = "accepted";
  animal.usage.classification = [{ id: "A", name: "Animalia", rank: "kingdom", status: "accepted" }];
  assert.equal(interpretColMatch(animal), null);
});

test("Catalogue of Life synonyms keep authorship and homotypic order", () => {
  const synonyms = interpretColSynonyms(colSynonyms);
  assert.equal(synonyms[0].name, "Lycopersicon lycopersicum");
  assert.equal(synonyms[0].kind, "homotypic");
  assert.equal(synonyms[0].authorship, "(L.) H.Karst.");
  assert.deepEqual(
    synonyms.map((item) => item.name),
    ["Lycopersicon lycopersicum", "Amatula flava", "Lycopersicon esculentum"]
  );
});

test("GBIF match prefers an exact species synonym over a higher-rank hit", () => {
  const parsed = interpretGbifMatch({
    usageKey: 2928997,
    canonicalName: "Solanum",
    rank: "GENUS",
    status: "ACCEPTED",
    confidence: 98,
    matchType: "HIGHERRANK",
    kingdom: "Plantae",
    alternatives: [
      {
        usageKey: 2930181,
        acceptedUsageKey: 2930137,
        canonicalName: "Lycopersicon esculentum",
        scientificName: "Lycopersicon esculentum Mill.",
        species: "Solanum lycopersicum",
        rank: "SPECIES",
        status: "HETEROTYPIC_SYNONYM",
        confidence: 98,
        matchType: "EXACT",
        kingdom: "Plantae",
        family: "Solanaceae",
      },
    ],
  });
  assert.equal(parsed.acceptedUsageKey, 2930137);
  assert.equal(parsed.acceptedName, "Solanum lycopersicum");
  assert.equal(parsed.family, "Solanaceae");
});

test("English vernacular names are filtered and de-duplicated", () => {
  const parsed = interpretGbifVernacular({
    endOfRecords: true,
    results: [
      { language: "eng", vernacularName: "tomato" },
      { language: "eng", vernacularName: "Tomato" },
      { language: "eng", vernacularName: "Cat-mint" },
      { language: "eng", vernacularName: "Cat mint" },
      { language: "deu", vernacularName: "Tomate" },
      { language: "", vernacularName: "Garden tomato (EN)" },
      { language: "", vernacularName: "Tomate (DE)" },
    ],
  });
  assert.deepEqual(parsed.names, ["Cat mint", "Garden tomato", "Tomato"]);
});

test("lookup combines Catalogue of Life synonyms with GBIF English names", async () => {
  const calls = [];
  const fetchImpl = async (url) => {
    calls.push(url);
    if (url.includes("/match/nameusage")) return jsonResponse(colSynonymMatch);
    if (url.includes("/synonyms")) return jsonResponse(colSynonyms);
    if (url.includes("/species/match")) {
      return jsonResponse({
        usageKey: 2930137,
        canonicalName: "Solanum lycopersicum",
        scientificName: "Solanum lycopersicum L.",
        rank: "SPECIES",
        status: "ACCEPTED",
        confidence: 100,
        matchType: "EXACT",
        kingdom: "Plantae",
      });
    }
    if (url.includes("/vernacularNames")) {
      return jsonResponse({
        endOfRecords: true,
        results: [
          { language: "eng", vernacularName: "Tomato" },
          { language: "eng", vernacularName: "Garden tomato" },
        ],
      });
    }
    throw new Error("unexpected " + url);
  };

  const record = await lookupTaxon("Lycopersicon esculentum Mill.", fetchImpl);
  assert.equal(record.found, true);
  assert.equal(record.source, "col");
  assert.equal(record.acceptedName, "Solanum lycopersicum L.");
  assert.equal(record.matchedStatus, "synonym");
  assert.ok(record.synonyms.some((item) => item.name === "Lycopersicon esculentum"));
  assert.equal(record.synonyms.some((item) => item.name === "Solanum lycopersicum"), false);
  assert.deepEqual(record.englishNames, ["Garden tomato", "Tomato"]);
  assert.equal(record.links[0].url, "https://www.catalogueoflife.org/data/taxon/4Y369");
  assert.equal(record.links[1].url, "https://www.gbif.org/species/2930137");
  assert.ok(calls.some((url) => url.includes("name=Solanum%20lycopersicum")));
});

test("a higher-rank-only response is a miss, and network errors are not cached as misses", async () => {
  const fetchImpl = async (url) => {
    if (url.includes("catalogueoflife")) return jsonResponse({ type: "higherrank", usage: { name: "Nepeta", rank: "genus", status: "accepted", classification: [] } });
    return jsonResponse({ matchType: "HIGHERRANK", rank: "GENUS", usageKey: 1, kingdom: "Plantae", confidence: 90, status: "ACCEPTED" });
  };
  const miss = await lookupTaxon("Nepeta kataria", fetchImpl);
  assert.equal(miss.found, false);

  await assert.rejects(() => lookupTaxon("Nepeta cataria", async () => jsonResponse({}, false)));
});

test("cache keys and settings ignore bad values", () => {
  assert.equal(normalizeQueryName("  Mentha   x   piperita "), "Mentha × piperita");
  assert.equal(cacheKeyFor("Nepeta cataria L."), "taxon:nepeta cataria l.");
  const fresh = { fetchedAt: 1_000, record: { found: true } };
  assert.equal(isCacheFresh(fresh, 1_000 + SUCCESS_TTL_MS - 1), true);
  assert.equal(isCacheFresh(fresh, 1_000 + SUCCESS_TTL_MS + 1), false);
  const pruned = pruneIndex(
    Array.from({ length: 5 }, (_unused, index) => ({ key: "taxon:" + index, fetchedAt: index })),
    3
  );
  assert.deepEqual(pruned.kept.map((item) => item.key), ["taxon:2", "taxon:3", "taxon:4"]);

  const settings = normalizeSettings({
    displayMode: "nope",
    language: "pl",
    highlightEnabled: false,
    disabledSites: [" https://Saatpilot.de/shop ", "not a host", "example.com"],
  });
  assert.equal(settings.displayMode, "synonyms");
  assert.equal(settings.language, "en");
  assert.equal(normalizeSettings({ language: "fr" }).language, "fr");
  assert.equal(normalizeSettings({ language: "nl" }).language, "nl");
  assert.equal(settings.highlightEnabled, false);
  assert.deepEqual(settings.disabledSites, ["saatpilot.de", "example.com"]);
  assert.equal(normalizeHost("localhost"), "localhost");
  assert.equal(siteDisabled(settings, "Saatpilot.de"), true);
  assert.equal(siteDisabled(settings, "www.saatpilot.de"), false);
});
