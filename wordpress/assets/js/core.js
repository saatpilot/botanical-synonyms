(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  root.SaatPilotSettings = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  const DEFAULT_SETTINGS = {
    displayMode: "synonyms",
    highlightEnabled: true,
    disabledSites: [],
    language: "de",
  };
  const MODES = ["synonyms", "vernacular", "both"];
  const LANGUAGES = ["de", "en"];

  function normalizeHost(value) {
    if (typeof value !== "string") return "";
    let host = value.trim().toLowerCase();
    host = host.replace(/^https?:\/\//, "").replace(/\/.*$/, "").replace(/:\d+$/, "");
    if (host.startsWith("www.") && host.split(".").length > 2) {
      // Keep www: disabling is exact-host, and the popup stores location.hostname as-is.
    }
    if (!/^[a-z0-9.-]+$/.test(host)) return "";
    if (!host.includes(".") && host !== "localhost") return "";
    if (host.startsWith(".") || host.endsWith(".") || host.includes("..")) return "";
    return host;
  }

  function normalizeSettings(raw) {
    const source = raw && typeof raw === "object" ? raw : {};
    const disabledSites = Array.isArray(source.disabledSites)
      ? [...new Set(source.disabledSites.map(normalizeHost).filter(Boolean))]
      : [];
    return {
      displayMode: MODES.includes(source.displayMode) ? source.displayMode : DEFAULT_SETTINGS.displayMode,
      highlightEnabled: source.highlightEnabled !== false,
      disabledSites,
      language: LANGUAGES.includes(source.language) ? source.language : DEFAULT_SETTINGS.language,
    };
  }

  function siteDisabled(settings, hostname) {
    const host = typeof hostname === "string" ? hostname.toLowerCase() : "";
    if (!host) return false;
    return normalizeSettings(settings).disabledSites.includes(host);
  }

  return { DEFAULT_SETTINGS, MODES, LANGUAGES, normalizeHost, normalizeSettings, siteDisabled };
});
(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  root.SaatPilotI18n = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  const MESSAGES = {
    de: {
      popupTitle: "SaatPilot",
      popupBlurb: "Wissenschaftliche Pflanzennamen auf der Seite erkennen.",
      highlight: "Markierung",
      highlightOn: "Markierung ist an",
      highlightOff: "Markierung ist aus",
      thisSite: "Diese Website",
      disableSite: "Hier ausblenden",
      enableSite: "Hier wieder markieren",
      siteUnavailable: "Auf dieser Seite nicht verfügbar.",
      openOptions: "Einstellungen",
      optionsTitle: "Einstellungen",
      optionsIntro: "SaatPilot erkennt wissenschaftliche Pflanzennamen lokal. Erst ein Klick fragt Catalogue of Life nach Synonymen und GBIF nach englischen Trivialnamen. Es gibt kein Tracking.",
      language: "Sprache",
      german: "Deutsch",
      english: "Englisch",
      displayMode: "Anzeige im Kasten",
      synonyms: "Synonyme",
      englishNames: "Englische Namen",
      both: "Beides",
      highlightEnabled: "Namen auf Webseiten markieren",
      disabledSites: "Websites ohne Markierung",
      disabledSitesHelp: "Hostname genau so, wie er in der Adresszeile steht, zum Beispiel saatpilot.de.",
      addSite: "Hinzufügen",
      remove: "Entfernen",
      invalidHost: "Das ist kein Hostname.",
      emptySites: "Keine Website ausgenommen.",
      save: "Speichern",
      saved: "Gespeichert.",
      close: "Schließen",
      loading: "Wird geladen …",
      notFound: "Kein Pflanzeneintrag im Catalogue of Life oder bei GBIF.",
      networkError: "Die Quellen sind gerade nicht erreichbar. Bitte später erneut versuchen.",
      acceptedName: "Akzeptierter Name",
      synonymOf: "Synonym von",
      statusLabel: "Status",
      statusAccepted: "akzeptiert",
      statusProvisional: "vorläufig akzeptiert",
      statusSynonym: "Synonym",
      statusAmbiguous: "unklares Synonym",
      family: "Familie",
      noSynonyms: "Keine Synonyme verzeichnet.",
      noEnglish: "Keine englischen Trivialnamen bei GBIF.",
      homotypicTitle: "Homotypisches Synonym (gleicher Typus)",
      sourceCol: "Eintrag im Catalogue of Life",
      sourceGbif: "Eintrag bei GBIF",
      countSynonyms: "{count} Synonyme",
      countNames: "{count} englische Namen",
    },
    en: {
      popupTitle: "SaatPilot",
      popupBlurb: "Detect scientific plant names on the page.",
      highlight: "Highlighting",
      highlightOn: "Highlighting is on",
      highlightOff: "Highlighting is off",
      thisSite: "This website",
      disableSite: "Hide on this site",
      enableSite: "Highlight this site again",
      siteUnavailable: "Not available on this page.",
      openOptions: "Settings",
      optionsTitle: "Settings",
      optionsIntro: "SaatPilot detects scientific plant names locally. A click is what asks Catalogue of Life for synonyms and GBIF for English common names. There is no tracking.",
      language: "Language",
      german: "German",
      english: "English",
      displayMode: "Popover contents",
      synonyms: "Synonyms",
      englishNames: "English names",
      both: "Both",
      highlightEnabled: "Highlight names on web pages",
      disabledSites: "Sites without highlighting",
      disabledSitesHelp: "Hostname exactly as shown in the address bar, for example saatpilot.de.",
      addSite: "Add",
      remove: "Remove",
      invalidHost: "That is not a hostname.",
      emptySites: "No sites excluded.",
      save: "Save",
      saved: "Saved.",
      close: "Close",
      loading: "Loading …",
      notFound: "No plant record in Catalogue of Life or GBIF.",
      networkError: "The sources are unreachable right now. Try again later.",
      acceptedName: "Accepted name",
      synonymOf: "Synonym of",
      statusLabel: "Status",
      statusAccepted: "accepted",
      statusProvisional: "provisionally accepted",
      statusSynonym: "synonym",
      statusAmbiguous: "ambiguous synonym",
      family: "Family",
      noSynonyms: "No synonyms on record.",
      noEnglish: "No English common names in GBIF.",
      homotypicTitle: "Homotypic synonym (same type)",
      sourceCol: "Catalogue of Life record",
      sourceGbif: "GBIF record",
      countSynonyms: "{count} synonyms",
      countNames: "{count} English names",
    },
  };

  function t(language, key, vars) {
    const table = MESSAGES[language] || MESSAGES.de;
    let value = table[key] || MESSAGES.de[key] || key;
    if (vars) {
      for (const [name, replacement] of Object.entries(vars)) {
        value = value.replaceAll("{" + name + "}", String(replacement));
      }
    }
    return value;
  }

  function statusText(language, status) {
    const normalized = String(status || "").toLowerCase();
    if (normalized === "accepted") return t(language, "statusAccepted");
    if (normalized === "provisionally accepted") return t(language, "statusProvisional");
    if (normalized.includes("ambiguous")) return t(language, "statusAmbiguous");
    return t(language, "statusSynonym");
  }

  return { t, statusText, MESSAGES };
});
(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  root.SaatPilotApi = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  const COL_DATASET = "3LR";
  const COL_ORIGIN = "https://api.catalogueoflife.org";
  const GBIF_ORIGIN = "https://api.gbif.org/v1";
  const SUCCESS_TTL_MS = 30 * 24 * 60 * 60 * 1000;
  const MISS_TTL_MS = 3 * 24 * 60 * 60 * 1000;
  const MAX_CACHE = 400;

  const ACCEPTED_STATUSES = new Set(["accepted", "provisionally accepted"]);
  const USABLE_RANKS = new Set([
    "species",
    "subspecies",
    "variety",
    "subvariety",
    "form",
    "forma",
    "infraspecific name",
    "infrasubspecific name",
  ]);
  const GOOD_MATCH = new Set(["exact", "variant"]);
  const GBIF_RANKS = new Set(["SPECIES", "SUBSPECIES", "VARIETY", "FORM", "SUBVARIETY"]);

  function joinName(name, authorship) {
    return [name, authorship].filter(Boolean).join(" ");
  }

  function normalizeQueryName(name) {
    if (typeof name !== "string") return "";
    const value = name.normalize("NFKC").trim().replace(/\s+/g, " ").replace(/ x /gi, " × ");
    if (value.length < 5 || value.length > 180) return "";
    return value;
  }

  function cacheKeyFor(name) {
    const normalized = normalizeQueryName(name).toLowerCase();
    return normalized ? "taxon:" + normalized : "";
  }

  function isCacheFresh(entry, now) {
    if (!entry || typeof entry.fetchedAt !== "number" || !entry.record) return false;
    const ttl = entry.record.found ? SUCCESS_TTL_MS : MISS_TTL_MS;
    return now - entry.fetchedAt < ttl;
  }

  function pruneIndex(index, max) {
    const limit = max || MAX_CACHE;
    const sorted = [...(index || [])].sort((a, b) => a.fetchedAt - b.fetchedAt);
    const overflowCount = Math.max(0, sorted.length - limit);
    return { kept: sorted.slice(overflowCount), overflow: sorted.slice(0, overflowCount) };
  }

  function kingdomOf(classification) {
    for (const item of classification || []) {
      if (String(item.rank || "").toLowerCase() === "kingdom") return item.name || "";
    }
    return "";
  }

  function familyOf(classification) {
    for (const item of classification || []) {
      if (String(item.rank || "").toLowerCase() === "family") return item.name || "";
    }
    return "";
  }

  function acceptedParent(classification) {
    for (const item of classification || []) {
      const rank = String(item.rank || "").toLowerCase();
      const status = String(item.status || "").toLowerCase();
      if (!USABLE_RANKS.has(rank) || !ACCEPTED_STATUSES.has(status)) continue;
      if (!item.id || !item.name) continue;
      return {
        id: String(item.id),
        name: item.name,
        authorship: item.authorship || "",
        label: item.label || joinName(item.name, item.authorship || ""),
        status,
        rank,
      };
    }
    return null;
  }

  function interpretColMatch(payload) {
    if (!payload || typeof payload !== "object") return null;
    const type = String(payload.type || "").toLowerCase();
    if (!GOOD_MATCH.has(type)) return null;
    const usage = payload.usage;
    if (!usage || typeof usage.name !== "string") return null;
    const rank = String(usage.rank || "").toLowerCase();
    if (!USABLE_RANKS.has(rank)) return null;
    const classification = Array.isArray(usage.classification) ? usage.classification : [];
    if (kingdomOf(classification) !== "Plantae") return null;
    const status = String(usage.status || "").toLowerCase();
    const matched = {
      id: String(usage.id || ""),
      name: usage.name,
      authorship: usage.authorship || "",
      label: usage.label || joinName(usage.name, usage.authorship || ""),
      status,
      rank,
    };
    if (!matched.id || !matched.name) return null;
    const accepted = ACCEPTED_STATUSES.has(status)
      ? {
          id: matched.id,
          name: matched.name,
          authorship: matched.authorship,
          label: matched.label,
          status,
          rank,
        }
      : acceptedParent(classification);
    if (!accepted) return null;
    return { source: "col", matchType: type, matched, accepted, family: familyOf(classification) };
  }

  function normalizeSynonym(raw, kind) {
    if (!raw || typeof raw !== "object") return null;
    const nameObject = raw.name && typeof raw.name === "object" ? raw.name : null;
    const name = nameObject
      ? nameObject.scientificName || ""
      : typeof raw.name === "string"
        ? raw.name
        : raw.canonicalName || "";
    if (!/^[A-ZÀ-ÖØ-Þ][A-Za-zà-öø-ÿ×.\- ]+$/.test(name)) return null;
    const authorship = (nameObject && nameObject.authorship) || raw.authorship || "";
    const status = String(raw.status || raw.taxonomicStatus || "synonym")
      .toLowerCase()
      .replaceAll("_", " ");
    return {
      name,
      authorship,
      label: raw.label || raw.scientificName || joinName(name, authorship),
      status,
      rank: String((nameObject && nameObject.rank) || raw.rank || "").toLowerCase(),
      kind,
      id: raw.id || raw.key ? String(raw.id || raw.key) : "",
    };
  }

  function dedupeSynonyms(items) {
    const byName = new Map();
    for (const item of items) {
      if (!item || !item.name) continue;
      const key = item.name.toLocaleLowerCase("en");
      const previous = byName.get(key);
      if (!previous) {
        byName.set(key, item);
        continue;
      }
      const score = (entry) => (entry.kind === "homotypic" ? 2 : 0) + (entry.authorship ? 1 : 0);
      if (score(item) > score(previous)) byName.set(key, item);
    }
    return [...byName.values()].sort((a, b) => {
      const kindOrder = (kind) => (kind === "homotypic" ? 0 : kind === "heterotypic" ? 1 : 2);
      const delta = kindOrder(a.kind) - kindOrder(b.kind);
      if (delta) return delta;
      return a.name.localeCompare(b.name, "en", { sensitivity: "base" });
    });
  }

  function interpretColSynonyms(payload) {
    if (!payload || typeof payload !== "object") return [];
    const items = [];
    for (const kind of ["homotypic", "heterotypic"]) {
      const list = Array.isArray(payload[kind]) ? payload[kind] : [];
      for (const raw of list) {
        const item = normalizeSynonym(raw, kind);
        if (item) items.push(item);
      }
    }
    return dedupeSynonyms(items);
  }

  function gbifCandidateScore(candidate) {
    if (!candidate) return -1;
    const matchType = String(candidate.matchType || "").toUpperCase();
    if (matchType !== "EXACT") return -1;
    const rank = String(candidate.rank || "").toUpperCase();
    if (!GBIF_RANKS.has(rank)) return -1;
    if (candidate.kingdom && candidate.kingdom !== "Plantae") return -1;
    const confidence = Number(candidate.confidence || 0);
    if (confidence < 90) return -1;
    return confidence;
  }

  function interpretGbifMatch(payload) {
    if (!payload || typeof payload !== "object") return null;
    const candidates = [];
    if (payload.usageKey) candidates.push(payload);
    for (const alternative of payload.alternatives || []) candidates.push(alternative);
    let best = null;
    let bestScore = -1;
    for (const candidate of candidates) {
      const score = gbifCandidateScore(candidate);
      if (score > bestScore) {
        best = candidate;
        bestScore = score;
      }
    }
    if (!best) return null;
    const status = String(best.status || "").toUpperCase();
    const synonym = status.includes("SYNONYM");
    const acceptedUsageKey = synonym && best.acceptedUsageKey ? best.acceptedUsageKey : best.usageKey;
    const acceptedName = synonym
      ? best.accepted || best.species || best.canonicalName || ""
      : best.canonicalName || best.species || "";
    return {
      usageKey: best.usageKey,
      acceptedUsageKey,
      status: status.toLowerCase().replaceAll("_", " "),
      rank: String(best.rank || "").toLowerCase(),
      canonicalName: best.canonicalName || "",
      scientificName: best.scientificName || "",
      acceptedName,
      family: best.family || "",
      confidence: bestScore,
    };
  }

  function tidyEnglishName(value) {
    return String(value || "")
      .replace(/\s+\((en|eng|english)\)\s*$/i, "")
      .replace(/\s+/g, " ")
      .trim();
  }

  function interpretGbifVernacular(payload) {
    const results = payload && Array.isArray(payload.results) ? payload.results : [];
    const names = [];
    for (const row of results) {
      const language = String(row.language || "").toLowerCase();
      const original = String(row.vernacularName || "").trim();
      const tagged = original.match(/^(.*)\s+\(([A-Za-z]{2,8})\)$/);
      const tag = tagged ? tagged[2].toLowerCase() : "";
      const english =
        language === "en" ||
        language === "eng" ||
        language === "english" ||
        tag === "en" ||
        tag === "eng" ||
        tag === "english";
      if (!english) continue;
      const name = tidyEnglishName(original);
      if (name) names.push(name);
    }
    return { names: dedupeEnglish(names), endOfRecords: Boolean(payload && payload.endOfRecords) };
  }

function nameScore(name) {
  const letters = [...name].filter((character) => /[A-Za-z]/.test(character));
  if (!letters.length) return 0;
  const upper = letters.filter((character) => character.toUpperCase() === character && character.toLowerCase() !== character).length;
  const hyphenPenalty = (name.match(/-/g) || []).length;
  if (upper === letters.length) return 1 - hyphenPenalty;
  return 2 + upper - hyphenPenalty;
}

function englishKey(name) {
  return name.toLocaleLowerCase("en").replace(/-+/g, " ").replace(/\s+/g, " ").trim();
}

function dedupeEnglish(names) {
  const byKey = new Map();
  for (const name of names) {
    const key = englishKey(name);
      const previous = byKey.get(key);
      if (!previous || nameScore(name) > nameScore(previous)) byKey.set(key, name);
    }
    return [...byKey.values()].sort((a, b) => a.localeCompare(b, "en", { sensitivity: "base" }));
  }

  function colUrl(id) {
    if (!/^[A-Za-z0-9]+$/.test(String(id || ""))) return null;
    return "https://www.catalogueoflife.org/data/taxon/" + id;
  }

  function gbifUrl(key) {
    if (!/^\d+$/.test(String(key || ""))) return null;
    return "https://www.gbif.org/species/" + key;
  }

  function buildLinks(colId, gbifKey) {
    const links = [];
    const catalogue = colUrl(colId);
    const gbif = gbifUrl(gbifKey);
    if (catalogue) links.push({ source: "COL", url: catalogue });
    if (gbif) links.push({ source: "GBIF", url: gbif });
    return links;
  }

  async function getJson(url, fetchImpl) {
    const fetchFn = fetchImpl || globalThis.fetch;
    const init = typeof AbortSignal !== "undefined" && typeof AbortSignal.timeout === "function" ? { signal: AbortSignal.timeout(15000) } : undefined;
    const response = await fetchFn(url, init);
    if (!response || !response.ok) {
      const status = response ? response.status : "no-response";
      throw new Error("HTTP " + status);
    }
    return response.json();
  }

  async function fetchVernacularNames(usageKey, fetchImpl) {
    const names = [];
    let offset = 0;
    for (let page = 0; page < 8; page += 1) {
      const url = GBIF_ORIGIN + "/species/" + usageKey + "/vernacularNames?limit=300&offset=" + offset;
      const payload = await getJson(url, fetchImpl);
      const parsed = interpretGbifVernacular(payload);
      names.push(...parsed.names);
      const count = (payload.results || []).length;
      if (parsed.endOfRecords || count === 0) break;
      offset += count;
    }
    return dedupeEnglish(names);
  }

  async function gbifVernacularFor(acceptedName, fetchImpl) {
    try {
      const url = GBIF_ORIGIN + "/species/match?verbose=true&kingdom=Plantae&name=" + encodeURIComponent(acceptedName);
      const parsed = interpretGbifMatch(await getJson(url, fetchImpl));
      if (!parsed) return { names: [], usageKey: null };
      const key = parsed.acceptedUsageKey || parsed.usageKey;
      return { names: await fetchVernacularNames(key, fetchImpl), usageKey: key };
    } catch (error) {
      return { names: [], usageKey: null };
    }
  }

  function withoutAccepted(synonyms, acceptedName) {
    const key = String(acceptedName || "").toLocaleLowerCase("en");
    return synonyms.filter((item) => item.name.toLocaleLowerCase("en") !== key).slice(0, 500);
  }

  async function lookupCol(query, fetchImpl) {
    const matchUrl = COL_ORIGIN + "/dataset/" + COL_DATASET + "/match/nameusage?q=" + encodeURIComponent(query);
    const interpreted = interpretColMatch(await getJson(matchUrl, fetchImpl));
    if (!interpreted) return null;
    const synonymsUrl = COL_ORIGIN + "/dataset/" + COL_DATASET + "/taxon/" + encodeURIComponent(interpreted.accepted.id) + "/synonyms";
    const synonyms = withoutAccepted(interpretColSynonyms(await getJson(synonymsUrl, fetchImpl)), interpreted.accepted.name);
    const gbif = await gbifVernacularFor(interpreted.accepted.name, fetchImpl);
    return {
      found: true,
      query,
      source: "col",
      matchedName: interpreted.matched.label,
      matchedStatus: interpreted.matched.status,
      acceptedName: interpreted.accepted.label,
      acceptedStatus: interpreted.accepted.status,
      acceptedId: interpreted.accepted.id,
      rank: interpreted.accepted.rank,
      family: interpreted.family,
      synonyms,
      englishNames: gbif.names,
      links: buildLinks(interpreted.accepted.id, gbif.usageKey),
    };
  }

  function interpretGbifSynonymPage(payload) {
    const results = payload && Array.isArray(payload.results) ? payload.results : [];
    const items = [];
    for (const raw of results) {
      const item = normalizeSynonym(
        {
          name: raw.canonicalName || "",
          authorship: "",
          label: raw.scientificName || raw.canonicalName || "",
          status: raw.taxonomicStatus || "synonym",
          rank: raw.rank,
          id: raw.key,
        },
        "heterotypic"
      );
      if (item) items.push(item);
    }
    return { items, endOfRecords: Boolean(payload && payload.endOfRecords), count: results.length };
  }

  async function lookupGbif(query, fetchImpl) {
    const matchUrl = GBIF_ORIGIN + "/species/match?verbose=true&kingdom=Plantae&name=" + encodeURIComponent(query);
    const parsed = interpretGbifMatch(await getJson(matchUrl, fetchImpl));
    if (!parsed || !parsed.acceptedUsageKey) return null;
    const synonyms = [];
    let offset = 0;
    for (let page = 0; page < 5; page += 1) {
      const url = GBIF_ORIGIN + "/species/" + parsed.acceptedUsageKey + "/synonyms?limit=1000&offset=" + offset;
      const pageResult = interpretGbifSynonymPage(await getJson(url, fetchImpl));
      synonyms.push(...pageResult.items);
      if (pageResult.endOfRecords || pageResult.count === 0) break;
      offset += pageResult.count;
    }
    const englishNames = await fetchVernacularNames(parsed.acceptedUsageKey, fetchImpl);
    const acceptedLabel = parsed.acceptedName || parsed.canonicalName;
    return {
      found: true,
      query,
      source: "gbif",
      matchedName: parsed.scientificName || parsed.canonicalName,
      matchedStatus: parsed.status,
      acceptedName: acceptedLabel,
      acceptedStatus: String(parsed.status).includes("synonym") ? "accepted" : parsed.status,
      acceptedId: "",
      rank: parsed.rank,
      family: parsed.family,
      synonyms: withoutAccepted(dedupeSynonyms(synonyms), acceptedLabel),
      englishNames,
      links: buildLinks("", parsed.acceptedUsageKey),
    };
  }

  async function lookupTaxon(scientificName, fetchImpl) {
    const query = normalizeQueryName(scientificName);
    if (!query) return { found: false, query: typeof scientificName === "string" ? scientificName : "" };
    let colError = null;
    try {
      const colRecord = await lookupCol(query, fetchImpl);
      if (colRecord) return colRecord;
    } catch (error) {
      colError = error;
    }
    try {
      const gbifRecord = await lookupGbif(query, fetchImpl);
      if (gbifRecord) return gbifRecord;
    } catch (error) {
      throw colError || error;
    }
    if (colError) throw colError;
    return { found: false, query };
  }

  return {
    COL_DATASET,
    SUCCESS_TTL_MS,
    MISS_TTL_MS,
    normalizeQueryName,
    cacheKeyFor,
    isCacheFresh,
    pruneIndex,
    interpretColMatch,
    interpretColSynonyms,
    interpretGbifMatch,
    interpretGbifVernacular,
    lookupTaxon,
  };
});
(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  root.SaatPilotDetect = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  // Epithets that are ordinary words, not Latin. Real epithets such as
  // major, alba, officinalis, vulgaris, sativa stay detectable.
  const STOPWORDS = new Set(
    (
      "about above account after again all also am among an and annual another any are " +
      "area areas around as at autumn back be because been before below best between " +
      "biennial blog blue book books brown but button buy by can cart chapter china " +
      "chrome click close color colour colors colours com contact cookie cookies " +
      "copyright county data day days der die das dem den des download during east " +
      "edit eight email english error errors europe family fern fig file files " +
      "firefox first five flower flowers for form four free from fruit fruits full " +
      "garden genera genus german google great green grow growing grown half has " +
      "have he help her here high his home house how html http https i if image " +
      "images in india info into is island it its japan just language large last " +
      "leaf leaves left length less level link links list lists loading login long low " +
      "many march may me menu month months more most mountain much my name names " +
      "near new news next nine no north not note now number of off old on one " +
      "online only open or orange order orders other our out over page pages park " +
      "parks part parts pdf people perennial photo photos pink plant plants please " +
      "policy previous price privacy purple read red review reviews right river " +
      "road root roots rose safari save search season second section seed seeds " +
      "see seven share shop show site sites six size sizes small so soil some " +
      "source south spring state status stock store street summer support system " +
      "table ten terms text than thank thanks that the their them then there these " +
      "they this those three through time times title to today tomorrow tree trees " +
      "two type types under until up upload us use used using valley value variety " +
      "very video view was water we website week weeks well were west what when " +
      "where which while white who why will winter with within without world www " +
      "year years yellow yesterday you your " +
      "aber als am auch auf aus bei bitte eine einem einen einer eines für haben " +
      "hat hier im ist jetzt kann mehr mit nach nicht noch nur oder sich sie sind " +
      "und vom von vor warum was wenn werden wird zu zum zur " +
      "apple bean pea corn tomato potato pepper onion garlic cabbage lettuce " +
      "cucumber melon berry mint basil sage thyme madness browser city wolf"
    ).split(/\s+/)
  );

  const SENTENCE_WORDS = new Set(
    (
      "The This That These Those When Where While After Before During Within Without " +
      "Today However Therefore Although Because Since Until Under Over Into From With " +
      "And But For Not Also Such Some Many Most Other Another Its His Her Their Our " +
      "Your About Above Across Against Along Among Around Behind Below Besides Between " +
      "Beyond Despite Except Inside Near Off Onto Outside Through Throughout Toward " +
      "Towards Unlike Upon Versus Via According Additionally Finally Furthermore " +
      "Meanwhile Moreover Nevertheless Nonetheless Otherwise Similarly Subsequently " +
      "Thus Yet Please Click Read See Note Figure Table Chapter Section Page Source " +
      "Photo Image Copyright All Rights Reserved In On At By To As It We He An Or If " +
      "So No Do My Der Die Das Ein Eine Und Oder Aber Mit Von Für Auf Ist Sind " +
      "Tomaten Tomate Pflanze Pflanzen Samen Saatgut"
    ).split(/\s+/)
  );

  const SKIP_TAGS = new Set([
    "SCRIPT",
    "STYLE",
    "NOSCRIPT",
    "TEXTAREA",
    "INPUT",
    "SELECT",
    "OPTION",
    "TEMPLATE",
    "CANVAS",
    "IFRAME",
    "OBJECT",
    "EMBED",
    "SVG",
    "MATH",
    "HEAD",
    "TITLE",
  ]);

  const INLINE_TAGS = new Set([
    "A",
    "ABBR",
    "ACRONYM",
    "B",
    "BDI",
    "BDO",
    "BIG",
    "CITE",
    "CODE",
    "DEL",
    "DFN",
    "EM",
    "FONT",
    "I",
    "INS",
    "KBD",
    "LABEL",
    "MARK",
    "Q",
    "S",
    "SAMP",
    "SMALL",
    "SPAN",
    "STRONG",
    "SUB",
    "SUP",
    "TIME",
    "TT",
    "U",
    "VAR",
    "WBR",
  ]);

  const RANK_RE = /^(\s+)(subsp\.|ssp\.|subspecies|var\.|variety|subvar\.|f\.|forma)(\s+)([a-z]{3,}(?:-[a-z]+)?)/;

  function isSkipped(element) {
    if (!element || element.nodeType !== 1) return true;
    if (element.id === "saatpilot-root") return true;
    if (element.dataset && element.dataset.saatpilotSkip === "true") return true;
    if (element.classList && element.classList.contains("saatpilot-taxon")) return true;
    if (SKIP_TAGS.has(element.tagName)) return true;
    if (element.isContentEditable) return true;
    return false;
  }

  function isBlockElement(element) {
    if (!element || element.nodeType !== 1) return false;
    if (element.tagName === "BR") return false;
    if (INLINE_TAGS.has(element.tagName)) return false;
    return true;
  }

  function readEpithet(text, index) {
    const hybrid = /^(\s+)([×x])(\s+)([a-z]{3,}(?:-[a-z]+)?)/.exec(text.slice(index));
    if (hybrid && !STOPWORDS.has(hybrid[4])) {
      return { end: index + hybrid[0].length, epithet: hybrid[4], hybrid: true };
    }
    const plain = /^(\s+)([a-z]{3,}(?:-[a-z]+)?)/.exec(text.slice(index));
    if (!plain || STOPWORDS.has(plain[2])) return null;
    return { end: index + plain[0].length, epithet: plain[2], hybrid: false };
  }

  function readRank(text, index) {
    const match = RANK_RE.exec(text.slice(index));
    if (!match || STOPWORDS.has(match[4])) return null;
    const raw = match[2].toLowerCase();
    let rank = raw;
    if (raw === "ssp." || raw === "subspecies") rank = "subsp.";
    else if (raw === "variety") rank = "var.";
    else if (raw === "forma") rank = "f.";
    return { end: index + match[0].length, rank, epithet: match[4] };
  }

  function consumeAuthor(text, index) {
    let cursor = index;
    let accepted = false;
    const paren = /^\s+\(([^)]{1,80})\)/.exec(text.slice(cursor));
    if (paren && /^[A-Z]/.test(paren[1].trim())) {
      cursor += paren[0].length;
      accepted = true;
    }
    for (let guard = 0; guard < 8; guard += 1) {
      const rest = text.slice(cursor);
      const connector = /^\s*(?:,|&|ex|et)\s+/.exec(rest);
      if (connector && accepted && /^[A-Z]/.test(rest.slice(connector[0].length))) {
        cursor += connector[0].length;
        continue;
      }
      const token = /^\s+([A-Z][A-Za-z.\-]{0,24})/.exec(rest);
      if (!token) break;
      const word = token[1];
      const bare = word.replace(/\./g, "");
      if (!bare || SENTENCE_WORDS.has(bare)) break;
      const abbreviated = word.endsWith(".") || word.includes(".");
      const continuation = accepted && /^[A-Z][a-z]{1,20}$/.test(word);
      if (!abbreviated && !continuation) break;
      cursor += token[0].length;
      accepted = true;
    }
    if (accepted) {
      const filius = /^\s+f\./.exec(text.slice(cursor));
      if (filius) cursor += filius[0].length;
    }
    return accepted ? cursor : index;
  }

  function findPlantNames(text, genera) {
    if (!text || !genera || typeof genera.has !== "function" || genera.size === 0) return [];
    const results = [];
    const genusRe = /\b[A-Z][a-z]{2,}(?:-[A-Z][a-z]+)?\b/g;
    let match;
    while ((match = genusRe.exec(text))) {
      const genus = match[0];
      if (!genera.has(genus)) continue;
      const epithet = readEpithet(text, match.index + genus.length);
      if (!epithet) continue;
      const after = text[epithet.end];
      if (after && /[A-Za-z]/.test(after)) continue;
      let end = epithet.end;
      const parts = [genus];
      if (epithet.hybrid) parts.push("×");
      parts.push(epithet.epithet);
      const rank = readRank(text, end);
      if (rank) {
        parts.push(rank.rank, rank.epithet);
        end = rank.end;
      }
      const authorEnd = consumeAuthor(text, end);
      results.push({
        start: match.index,
        end: authorEnd,
        lookupName: parts.join(" "),
        displayName: text.slice(match.index, authorEnd).replace(/\s+/g, " ").trim(),
      });
      genusRe.lastIndex = authorEnd;
    }
    return results;
  }

  function collectInline(block) {
    const segments = [];
    let text = "";
    function appendText(node) {
      const value = node.textContent || "";
      if (!value) return;
      segments.push({ node, start: text.length, end: text.length + value.length });
      text += value;
    }
    function appendGap() {
      segments.push({ node: null, start: text.length, end: text.length + 1 });
      text += " ";
    }
    function walk(element) {
      for (const child of element.childNodes) {
        if (child.nodeType === 3) {
          if (child.parentElement && isSkipped(child.parentElement)) continue;
          appendText(child);
        } else if (child.nodeType === 1) {
          if (child.tagName === "BR") {
            appendGap();
            continue;
          }
          if (isSkipped(child) || isBlockElement(child)) continue;
          walk(child);
        }
      }
    }
    walk(block);
    return { text, segments };
  }

  function replaceTextNodeWithWraps(node, ranges) {
    const text = node.textContent || "";
    const doc = node.ownerDocument;
    const fragment = doc.createDocumentFragment();
    let cursor = 0;
    for (const range of ranges) {
      if (range.start > cursor) fragment.appendChild(doc.createTextNode(text.slice(cursor, range.start)));
      const slice = text.slice(range.start, range.end);
      if (!slice.trim()) {
        fragment.appendChild(doc.createTextNode(slice));
        cursor = range.end;
        continue;
      }
      const span = doc.createElement("span");
      span.className = "saatpilot-taxon";
      span.dataset.saatpilotName = range.match.lookupName;
      span.dataset.saatpilotDisplay = range.match.displayName;
      span.setAttribute("role", "button");
      span.tabIndex = 0;
      span.textContent = text.slice(range.start, range.end);
      fragment.appendChild(span);
      cursor = range.end;
    }
    if (cursor < text.length) fragment.appendChild(doc.createTextNode(text.slice(cursor)));
    node.parentNode.replaceChild(fragment, node);
  }

  function applyMatches(segments, matches) {
    if (!matches.length) return;
    for (const segment of segments) {
      if (!segment.node || !segment.node.parentNode) continue;
      const local = [];
      for (const match of matches) {
        const start = Math.max(segment.start, match.start);
        const end = Math.min(segment.end, match.end);
        if (end > start) local.push({ start: start - segment.start, end: end - segment.start, match });
      }
      if (local.length) replaceTextNodeWithWraps(segment.node, local);
    }
  }

  function highlightBlock(block, genera) {
    if (!block || block.nodeType !== 1 || isSkipped(block)) return [];
    const collected = collectInline(block);
    const matches = findPlantNames(collected.text, genera);
    if (matches.length) applyMatches(collected.segments, matches);
    const children = [];
    for (const child of block.children) {
      if (isBlockElement(child) && !isSkipped(child)) children.push(child);
    }
    return children;
  }

  function highlightAll(root, genera) {
    if (!root || root.nodeType !== 1) return;
    const queue = [root];
    const seen = new Set();
    while (queue.length) {
      const block = queue.shift();
      if (!block || seen.has(block)) continue;
      seen.add(block);
      if (block.isConnected === false) continue;
      for (const child of highlightBlock(block, genera)) queue.push(child);
    }
  }

  function clearHighlights(root) {
    if (!root || !root.querySelectorAll) return;
    const spans = [...root.querySelectorAll("span.saatpilot-taxon")];
    for (const span of spans) {
      const text = span.ownerDocument.createTextNode(span.textContent || "");
      span.replaceWith(text);
    }
    if (typeof root.normalize === "function") root.normalize();
  }

  function nearestBlock(node, root) {
    let current = node && node.nodeType === 3 ? node.parentElement : node;
    while (current && current !== root.parentElement) {
      if (current === root) return root;
      if (!isSkipped(current) && isBlockElement(current)) return current;
      current = current.parentElement;
    }
    return root;
  }

  function createHighlighter(root, getGenera, isEnabled) {
    const pending = new Set();
    let timer = 0;
    let observing = false;
    const config = { childList: true, subtree: true, characterData: true };
    const view = root.ownerDocument && root.ownerDocument.defaultView;

    function pump() {
      if (!isEnabled()) {
        pending.clear();
        return;
      }
      const genera = getGenera();
      const started = Date.now();
      while (pending.size) {
        const block = pending.values().next().value;
        pending.delete(block);
        if (!block || block.isConnected === false) continue;
        const target = nearestBlock(block, root);
        for (const child of highlightBlock(target, genera)) pending.add(child);
        if (Date.now() - started > 12) {
          schedule();
          return;
        }
      }
    }

    function schedule() {
      if (timer) return;
      const run = () => {
        timer = 0;
        pump();
      };
      if (view && typeof view.requestIdleCallback === "function") {
        timer = view.requestIdleCallback(run, { timeout: 400 });
      } else {
        timer = setTimeout(run, 40);
      }
    }

    const observer = new (view || globalThis).MutationObserver((records) => {
      if (!isEnabled()) return;
      for (const record of records) {
        const target = record.target && record.target.nodeType === 1 ? record.target : record.target && record.target.parentElement;
        if (target && isSkipped(target)) continue;
        if (record.type === "childList") {
          for (const node of record.addedNodes) {
            if (node.nodeType === 1 && !isSkipped(node)) pending.add(node);
            else if (node.nodeType === 3 && node.parentElement && !isSkipped(node.parentElement)) pending.add(node.parentElement);
          }
        } else if (record.type === "characterData" && record.target.parentElement && !isSkipped(record.target.parentElement)) {
          pending.add(record.target.parentElement);
        }
      }
      if (pending.size) schedule();
    });

    return {
      start() {
        pending.add(root);
        schedule();
        if (!observing) {
          observer.observe(root, config);
          observing = true;
        }
      },
      stop() {
        if (observing) observer.disconnect();
        observing = false;
        pending.clear();
        if (timer && view && typeof view.cancelIdleCallback === "function") view.cancelIdleCallback(timer);
        if (timer) clearTimeout(timer);
        timer = 0;
        clearHighlights(root);
      },
      flushNow: pump,
    };
  }

  function loadGenusSet(raw) {
    if (typeof raw === "string") return new Set(raw.split("\n").filter(Boolean));
    if (Array.isArray(raw)) return new Set(raw);
    return new Set();
  }

  return {
    STOPWORDS,
    findPlantNames,
    highlightBlock,
    highlightAll,
    clearHighlights,
    createHighlighter,
    loadGenusSet,
    isSkipped,
  };
});
