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
