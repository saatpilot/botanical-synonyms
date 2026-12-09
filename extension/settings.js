(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  root.SaatPilotSettings = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  const DEFAULT_SETTINGS = {
    displayMode: "synonyms",
    highlightEnabled: true,
    disabledSites: [],
    language: "en",
  };
  const MODES = ["synonyms", "vernacular", "both"];
  const LANGUAGES = ["en", "de", "fr", "es", "it", "nl"];
  const LANGUAGE_LABEL_KEYS = {
    en: "english",
    de: "german",
    fr: "french",
    es: "spanish",
    it: "italian",
    nl: "dutch",
  };

  function preferredLanguage(uiLanguage) {
    const code = String(uiLanguage || "en").toLowerCase().replace("_", "-").split("-")[0];
    return LANGUAGES.includes(code) ? code : "en";
  }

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

  return {
    DEFAULT_SETTINGS,
    MODES,
    LANGUAGES,
    LANGUAGE_LABEL_KEYS,
    preferredLanguage,
    normalizeHost,
    normalizeSettings,
    siteDisabled,
  };
});
