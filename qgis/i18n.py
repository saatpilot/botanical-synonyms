"""UI strings for the QGIS plugin. English is the fallback.

Qt .ts/.qm tooling is not required: the dialog reads this catalog and the
active QLocale. The brand name SaatPilot is not translated.
"""

LANGS = ('en', 'de', 'fr', 'es', 'it', 'nl')

STRINGS = {
    "menu": {
        "en": "&SaatPilot Botanical Synonyms",
        "de": "&SaatPilot Botanische Synonyme",
        "fr": "&SaatPilot synonymes botaniques",
        "es": "&SaatPilot sinónimos botánicos",
        "it": "&SaatPilot sinonimi botanici",
        "nl": "&SaatPilot botanische synoniemen"
    },
    "action": {
        "en": "Botanical Synonyms (SaatPilot)",
        "de": "Botanische Synonyme (SaatPilot)",
        "fr": "Synonymes botaniques (SaatPilot)",
        "es": "Sinónimos botánicos (SaatPilot)",
        "it": "Sinonimi botanici (SaatPilot)",
        "nl": "Botanische synoniemen (SaatPilot)"
    },
    "tooltip": {
        "en": "Look up botanical synonyms and English common names of a plant name",
        "de": "Botanische Synonyme und englische Trivialnamen eines Pflanzennamens nachschlagen",
        "fr": "Rechercher les synonymes botaniques et les noms communs anglais d'un nom de plante",
        "es": "Consultar los sinónimos botánicos y los nombres comunes en inglés de un nombre de planta",
        "it": "Cercare i sinonimi botanici e i nomi comuni inglesi di un nome di pianta",
        "nl": "Botanische synoniemen en Engelse volksnamen van een plantennaam opzoeken"
    },
    "window": {
        "en": "Botanical Synonyms – SaatPilot",
        "de": "Botanische Synonyme – SaatPilot",
        "fr": "Synonymes botaniques – SaatPilot",
        "es": "Sinónimos botánicos – SaatPilot",
        "it": "Sinonimi botanici – SaatPilot",
        "nl": "Botanische synoniemen – SaatPilot"
    },
    "placeholder": {
        "en": "Scientific plant name, e.g. Nepeta cataria",
        "de": "Wissenschaftlicher Pflanzenname, z. B. Nepeta cataria",
        "fr": "Nom scientifique, p. ex. Nepeta cataria",
        "es": "Nombre científico, p. ej. Nepeta cataria",
        "it": "Nome scientifico, es. Nepeta cataria",
        "nl": "Wetenschappelijke plantennaam, bijv. Nepeta cataria"
    },
    "lookup": {
        "en": "Look up",
        "de": "Nachschlagen",
        "fr": "Rechercher",
        "es": "Consultar",
        "it": "Cerca",
        "nl": "Opzoeken"
    },
    "modeBoth": {
        "en": "Synonyms + English names",
        "de": "Synonyme + englische Namen",
        "fr": "Synonymes + noms anglais",
        "es": "Sinónimos + nombres en inglés",
        "it": "Sinonimi + nomi inglesi",
        "nl": "Synoniemen + Engelse namen"
    },
    "modeSynonyms": {
        "en": "Synonyms",
        "de": "Synonyme",
        "fr": "Synonymes",
        "es": "Sinónimos",
        "it": "Sinonimi",
        "nl": "Synoniemen"
    },
    "modeEnglish": {
        "en": "English common names",
        "de": "Englische Trivialnamen",
        "fr": "Noms communs anglais",
        "es": "Nombres comunes en inglés",
        "it": "Nomi comuni inglesi",
        "nl": "Engelse volksnamen"
    },
    "field": {
        "en": "Field of active layer:",
        "de": "Feld der aktiven Ebene:",
        "fr": "Champ de la couche active :",
        "es": "Campo de la capa activa:",
        "it": "Campo del layer attivo:",
        "nl": "Veld van de actieve laag:"
    },
    "useSelection": {
        "en": "Use selected feature",
        "de": "Gewähltes Objekt verwenden",
        "fr": "Utiliser l'entité sélectionnée",
        "es": "Usar el elemento seleccionado",
        "it": "Usa l'elemento selezionato",
        "nl": "Geselecteerd object gebruiken"
    },
    "selectFirst": {
        "en": "Select a feature in the active layer first.",
        "de": "Bitte zuerst ein Objekt in der aktiven Ebene auswählen.",
        "fr": "Sélectionnez d'abord une entité dans la couche active.",
        "es": "Seleccione primero un elemento de la capa activa.",
        "it": "Selezionare prima un elemento nel layer attivo.",
        "nl": "Selecteer eerst een object in de actieve laag."
    },
    "loading": {
        "en": "Loading …",
        "de": "Wird geladen …",
        "fr": "Chargement …",
        "es": "Cargando …",
        "it": "Caricamento …",
        "nl": "Laden …"
    },
    "network": {
        "en": "Catalogue of Life and GBIF are not reachable right now. Please try again later.",
        "de": "Catalogue of Life und GBIF sind gerade nicht erreichbar. Bitte später erneut versuchen.",
        "fr": "Le Catalogue of Life et GBIF sont injoignables pour le moment. Veuillez réessayer plus tard.",
        "es": "Catalogue of Life y GBIF no están disponibles ahora. Inténtelo más tarde.",
        "it": "Catalogue of Life e GBIF non sono raggiungibili in questo momento. Riprova più tardi.",
        "nl": "Catalogue of Life en GBIF zijn nu niet bereikbaar. Probeer het later opnieuw."
    },
    "credit": {
        "en": "Data: Catalogue of Life, GBIF · Plugin by <a href=\"{0}\">SaatPilot</a>",
        "de": "Daten: Catalogue of Life, GBIF · Plugin von <a href=\"{0}\">SaatPilot</a>",
        "fr": "Données : Catalogue of Life, GBIF · Extension de <a href=\"{0}\">SaatPilot</a>",
        "es": "Datos: Catalogue of Life, GBIF · Complemento de <a href=\"{0}\">SaatPilot</a>",
        "it": "Dati: Catalogue of Life, GBIF · Plugin di <a href=\"{0}\">SaatPilot</a>",
        "nl": "Gegevens: Catalogue of Life, GBIF · Plugin van <a href=\"{0}\">SaatPilot</a>"
    }
}

def ui_language():
    try:
        from qgis.PyQt.QtCore import QLocale
        code = str(QLocale().name()).replace('-', '_').split('_')[0].lower()
    except Exception:  # noqa: BLE001
        code = 'en'
    return code if code in LANGS else 'en'

def tr(key, lang=None):
    code = lang or ui_language()
    table = STRINGS[key]
    return table.get(code) or table['en']
