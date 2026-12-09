/** UI copy for the VS Code extension. English is the fallback. */
export const LANGS = ["en", "de", "fr", "es", "it", "nl"];
export const UI = {
  "replace": {
    "en": "Replace in text",
    "de": "Im Text ersetzen",
    "fr": "Remplacer dans le texte",
    "es": "Sustituir en el texto",
    "it": "Sostituisci nel testo",
    "nl": "Vervangen in de tekst"
  },
  "copy": {
    "en": "Copy to clipboard",
    "de": "In die Zwischenablage",
    "fr": "Copier dans le presse-papiers",
    "es": "Copiar al portapapeles",
    "it": "Copia negli appunti",
    "nl": "Naar het klembord kopiëren"
  },
  "open": {
    "en": "Open in browser",
    "de": "Im Browser öffnen",
    "fr": "Ouvrir dans le navigateur",
    "es": "Abrir en el navegador",
    "it": "Apri nel browser",
    "nl": "Openen in de browser"
  },
  "by": {
    "en": "SaatPilot botanical synonyms",
    "de": "SaatPilot – botanische Synonyme",
    "fr": "SaatPilot – synonymes botaniques",
    "es": "SaatPilot – sinónimos botánicos",
    "it": "SaatPilot – sinonimi botanici",
    "nl": "SaatPilot – botanische synoniemen"
  },
  "acc": {
    "en": "Accepted name",
    "de": "Akzeptierter Name",
    "fr": "Nom accepté",
    "es": "Nombre aceptado",
    "it": "Nome accettato",
    "nl": "Geaccepteerde naam"
  },
  "syn": {
    "en": "Synonyms",
    "de": "Synonyme",
    "fr": "Synonymes",
    "es": "Sinónimos",
    "it": "Sinonimi",
    "nl": "Synoniemen"
  },
  "eng": {
    "en": "English common names",
    "de": "Englische Trivialnamen",
    "fr": "Noms communs anglais",
    "es": "Nombres comunes en inglés",
    "it": "Nomi comuni inglesi",
    "nl": "Engelse volksnamen"
  },
  "src": {
    "en": "Sources",
    "de": "Quellen",
    "fr": "Sources",
    "es": "Fuentes",
    "it": "Fonti",
    "nl": "Bronnen"
  },
  "lookupFailed": {
    "en": "Lookup failed ({message}). Catalogue of Life and GBIF could not be reached.",
    "de": "Abfrage fehlgeschlagen ({message}). Catalogue of Life und GBIF waren nicht erreichbar.",
    "fr": "Recherche échouée ({message}). Le Catalogue of Life et GBIF étaient injoignables.",
    "es": "Consulta fallida ({message}). Catalogue of Life y GBIF no estaban disponibles.",
    "it": "Ricerca non riuscita ({message}). Catalogue of Life e GBIF non erano raggiungibili.",
    "nl": "Zoeken mislukt ({message}). Catalogue of Life en GBIF waren niet bereikbaar."
  },
  "promptName": {
    "en": "Scientific plant name",
    "de": "Wissenschaftlicher Pflanzenname",
    "fr": "Nom scientifique de la plante",
    "es": "Nombre científico de la planta",
    "it": "Nome scientifico della pianta",
    "nl": "Wetenschappelijke plantennaam"
  },
  "pickPlaceholder": {
    "en": "Pick an entry: replaces the name in the text",
    "de": "Eintrag wählen: ersetzt den Namen im Text",
    "fr": "Choisir une entrée : remplace le nom dans le texte",
    "es": "Elija una entrada: sustituye el nombre en el texto",
    "it": "Scegli una voce: sostituisce il nome nel testo",
    "nl": "Kies een item: vervangt de naam in de tekst"
  },
  "noCursor": {
    "en": "No plant name found at the cursor.",
    "de": "Kein Pflanzenname an der Cursorposition gefunden.",
    "fr": "Aucun nom de plante trouvé au curseur.",
    "es": "No se ha encontrado ningún nombre de planta en el cursor.",
    "it": "Nessun nome di pianta trovato alla posizione del cursore.",
    "nl": "Geen plantennaam gevonden bij de cursor."
  },
  "noneInDoc": {
    "en": "No plant names found in this document.",
    "de": "Keine Pflanzennamen im Dokument gefunden.",
    "fr": "Aucun nom de plante trouvé dans ce document.",
    "es": "No se han encontrado nombres de plantas en este documento.",
    "it": "Nessun nome di pianta trovato in questo documento.",
    "nl": "Geen plantennamen gevonden in dit document."
  },
  "line": {
    "en": "Line",
    "de": "Zeile",
    "fr": "Ligne",
    "es": "Línea",
    "it": "Riga",
    "nl": "Regel"
  },
  "namesInDoc": {
    "en": "Plant names in this document",
    "de": "Pflanzennamen im Dokument",
    "fr": "Noms de plantes dans ce document",
    "es": "Nombres de plantas en este documento",
    "it": "Nomi di piante in questo documento",
    "nl": "Plantennamen in dit document"
  }
};

export function normalizeLang(value, fallbackUi) {
  const raw = value && value !== 'auto' ? value : fallbackUi;
  const code = String(raw || 'en').toLowerCase().replace('_', '-').split('-')[0];
  return LANGS.includes(code) ? code : 'en';
}

export function uiText(lang) {
  const code = LANGS.includes(lang) ? lang : 'en';
  const out = {};
  for (const key of Object.keys(UI)) out[key] = UI[key][code] || UI[key].en;
  return out;
}
