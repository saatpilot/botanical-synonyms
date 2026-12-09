#!/usr/bin/env python3
"""Write 1.1.0 locale files (en, de, fr, es, it, nl) and refresh bundled copies.

English is the default and the fallback. The brand name SaatPilot stays untranslated.
"""

from __future__ import annotations

import json
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("en", "de", "fr", "es", "it", "nl")

# Shared result-label catalog used by the Python, PHP, JS and extension formatters.
FMT = {
    "accepted": {
        "en": "Accepted name",
        "de": "Akzeptierter Name",
        "fr": "Nom accepté",
        "es": "Nombre aceptado",
        "it": "Nome accettato",
        "nl": "Geaccepteerde naam",
    },
    "status": {"en": "Status", "de": "Status", "fr": "Statut", "es": "Estado", "it": "Stato", "nl": "Status"},
    "family": {"en": "Family", "de": "Familie", "fr": "Famille", "es": "Familia", "it": "Famiglia", "nl": "Familie"},
    "matched": {
        "en": "Matched name",
        "de": "Gefundener Name",
        "fr": "Nom correspondant",
        "es": "Nombre coincidente",
        "it": "Nome corrispondente",
        "nl": "Overeenkomende naam",
    },
    "synonyms": {
        "en": "Synonyms",
        "de": "Synonyme",
        "fr": "Synonymes",
        "es": "Sinónimos",
        "it": "Sinonimi",
        "nl": "Synoniemen",
    },
    "english": {
        "en": "English common names",
        "de": "Englische Trivialnamen",
        "fr": "Noms communs anglais",
        "es": "Nombres comunes en inglés",
        "it": "Nomi comuni inglesi",
        "nl": "Engelse volksnamen",
    },
    "none_syn": {
        "en": "No synonyms recorded.",
        "de": "Keine Synonyme verzeichnet.",
        "fr": "Aucun synonyme enregistré.",
        "es": "No hay sinónimos registrados.",
        "it": "Nessun sinonimo registrato.",
        "nl": "Geen synoniemen geregistreerd.",
    },
    "none_en": {
        "en": "No English common names at GBIF.",
        "de": "Keine englischen Trivialnamen bei GBIF.",
        "fr": "Aucun nom commun anglais dans GBIF.",
        "es": "No hay nombres comunes en inglés en GBIF.",
        "it": "Nessun nome comune inglese in GBIF.",
        "nl": "Geen Engelse volksnamen in GBIF.",
    },
    "not_found": {
        "en": "No plant entry in Catalogue of Life or GBIF.",
        "de": "Kein Pflanzeneintrag im Catalogue of Life oder bei GBIF.",
        "fr": "Aucune entrée végétale dans le Catalogue of Life ni dans GBIF.",
        "es": "No hay ningún registro vegetal en Catalogue of Life ni en GBIF.",
        "it": "Nessuna voce vegetale in Catalogue of Life o in GBIF.",
        "nl": "Geen plantenrecord in Catalogue of Life of GBIF.",
    },
    "sources": {"en": "Sources", "de": "Quellen", "fr": "Sources", "es": "Fuentes", "it": "Fonti", "nl": "Bronnen"},
    "by": {
        "en": "SaatPilot botanical synonyms",
        "de": "SaatPilot botanical synonyms",
        "fr": "SaatPilot botanical synonyms",
        "es": "SaatPilot botanical synonyms",
        "it": "SaatPilot botanical synonyms",
        "nl": "SaatPilot botanical synonyms",
    },
}

EXT = {
    "extName": {
        "en": "SaatPilot botanical synonyms",
        "de": "SaatPilot botanische Synonyme",
        "fr": "SaatPilot synonymes botaniques",
        "es": "SaatPilot sinónimos botánicos",
        "it": "SaatPilot sinonimi botanici",
        "nl": "SaatPilot botanische synoniemen",
    },
    "extDescription": {
        "en": "Detects scientific plant names and shows synonyms and English common names.",
        "de": "Erkennt wissenschaftliche Pflanzennamen und zeigt Synonyme sowie englische Trivialnamen.",
        "fr": "Repère les noms scientifiques de plantes et affiche synonymes et noms communs anglais.",
        "es": "Detecta nombres científicos de plantas y muestra sinónimos y nombres comunes en inglés.",
        "it": "Riconosce i nomi scientifici delle piante e mostra sinonimi e nomi comuni inglesi.",
        "nl": "Herkent wetenschappelijke plantennamen en toont synoniemen en Engelse volksnamen.",
    },
    "popupTitle": {lang: "SaatPilot" for lang in LANGS},
    "popupBlurb": {
        "en": "Detect scientific plant names on the page.",
        "de": "Wissenschaftliche Pflanzennamen auf der Seite erkennen.",
        "fr": "Repérer les noms scientifiques de plantes sur la page.",
        "es": "Detectar nombres científicos de plantas en la página.",
        "it": "Riconoscere i nomi scientifici delle piante nella pagina.",
        "nl": "Wetenschappelijke plantennamen op de pagina herkennen.",
    },
    "highlight": {
        "en": "Highlighting",
        "de": "Markierung",
        "fr": "Surlignage",
        "es": "Resaltado",
        "it": "Evidenziazione",
        "nl": "Markering",
    },
    "highlightOn": {
        "en": "Highlighting is on",
        "de": "Markierung ist an",
        "fr": "Le surlignage est activé",
        "es": "El resaltado está activado",
        "it": "L'evidenziazione è attiva",
        "nl": "Markering staat aan",
    },
    "highlightOff": {
        "en": "Highlighting is off",
        "de": "Markierung ist aus",
        "fr": "Le surlignage est désactivé",
        "es": "El resaltado está desactivado",
        "it": "L'evidenziazione è disattivata",
        "nl": "Markering staat uit",
    },
    "thisSite": {
        "en": "This website",
        "de": "Diese Website",
        "fr": "Ce site web",
        "es": "Este sitio web",
        "it": "Questo sito web",
        "nl": "Deze website",
    },
    "disableSite": {
        "en": "Hide on this site",
        "de": "Hier ausblenden",
        "fr": "Masquer sur ce site",
        "es": "Ocultar en este sitio",
        "it": "Nascondi in questo sito",
        "nl": "Verbergen op deze site",
    },
    "enableSite": {
        "en": "Highlight this site again",
        "de": "Hier wieder markieren",
        "fr": "Surligner à nouveau ce site",
        "es": "Volver a resaltar este sitio",
        "it": "Evidenzia di nuovo questo sito",
        "nl": "Deze site weer markeren",
    },
    "siteUnavailable": {
        "en": "Not available on this page.",
        "de": "Auf dieser Seite nicht verfügbar.",
        "fr": "Indisponible sur cette page.",
        "es": "No disponible en esta página.",
        "it": "Non disponibile in questa pagina.",
        "nl": "Niet beschikbaar op deze pagina.",
    },
    "openOptions": {
        "en": "Settings",
        "de": "Einstellungen",
        "fr": "Réglages",
        "es": "Ajustes",
        "it": "Impostazioni",
        "nl": "Instellingen",
    },
    "optionsTitle": {
        "en": "Settings",
        "de": "Einstellungen",
        "fr": "Réglages",
        "es": "Ajustes",
        "it": "Impostazioni",
        "nl": "Instellingen",
    },
    "optionsIntro": {
        "en": "SaatPilot detects scientific plant names locally. A click is what asks Catalogue of Life for synonyms and GBIF for English common names. There is no tracking.",
        "de": "SaatPilot erkennt wissenschaftliche Pflanzennamen lokal. Erst ein Klick fragt Catalogue of Life nach Synonymen und GBIF nach englischen Trivialnamen. Es gibt kein Tracking.",
        "fr": "SaatPilot reconnaît les noms scientifiques de plantes localement. Un clic interroge le Catalogue of Life pour les synonymes et GBIF pour les noms communs anglais. Aucun suivi.",
        "es": "SaatPilot reconoce los nombres científicos de plantas en local. Un clic consulta el Catalogue of Life para los sinónimos y GBIF para los nombres comunes en inglés. No hay seguimiento.",
        "it": "SaatPilot riconosce i nomi scientifici delle piante in locale. Un clic chiede i sinonimi al Catalogue of Life e i nomi comuni inglesi a GBIF. Nessun tracciamento.",
        "nl": "SaatPilot herkent wetenschappelijke plantennamen lokaal. Pas een klik vraagt synoniemen op bij Catalogue of Life en Engelse volksnamen bij GBIF. Er is geen tracking.",
    },
    "language": {"en": "Language", "de": "Sprache", "fr": "Langue", "es": "Idioma", "it": "Lingua", "nl": "Taal"},
    "german": {
        "en": "German",
        "de": "Deutsch",
        "fr": "Allemand",
        "es": "Alemán",
        "it": "Tedesco",
        "nl": "Duits",
    },
    "english": {
        "en": "English",
        "de": "Englisch",
        "fr": "Anglais",
        "es": "Inglés",
        "it": "Inglese",
        "nl": "Engels",
    },
    "french": {
        "en": "French",
        "de": "Französisch",
        "fr": "Français",
        "es": "Francés",
        "it": "Francese",
        "nl": "Frans",
    },
    "spanish": {
        "en": "Spanish",
        "de": "Spanisch",
        "fr": "Espagnol",
        "es": "Español",
        "it": "Spagnolo",
        "nl": "Spaans",
    },
    "italian": {
        "en": "Italian",
        "de": "Italienisch",
        "fr": "Italien",
        "es": "Italiano",
        "it": "Italiano",
        "nl": "Italiaans",
    },
    "dutch": {
        "en": "Dutch",
        "de": "Niederländisch",
        "fr": "Néerlandais",
        "es": "Neerlandés",
        "it": "Olandese",
        "nl": "Nederlands",
    },
    "displayMode": {
        "en": "Popover contents",
        "de": "Anzeige im Kasten",
        "fr": "Contenu du panneau",
        "es": "Contenido del recuadro",
        "it": "Contenuto del riquadro",
        "nl": "Inhoud van het venster",
    },
    "synonyms": {
        "en": "Synonyms",
        "de": "Synonyme",
        "fr": "Synonymes",
        "es": "Sinónimos",
        "it": "Sinonimi",
        "nl": "Synoniemen",
    },
    "englishNames": {
        "en": "English names",
        "de": "Englische Namen",
        "fr": "Noms anglais",
        "es": "Nombres en inglés",
        "it": "Nomi inglesi",
        "nl": "Engelse namen",
    },
    "both": {"en": "Both", "de": "Beides", "fr": "Les deux", "es": "Ambos", "it": "Entrambi", "nl": "Beide"},
    "highlightEnabled": {
        "en": "Highlight names on web pages",
        "de": "Namen auf Webseiten markieren",
        "fr": "Surligner les noms sur les pages web",
        "es": "Resaltar los nombres en las páginas web",
        "it": "Evidenziare i nomi nelle pagine web",
        "nl": "Namen op webpagina's markeren",
    },
    "disabledSites": {
        "en": "Sites without highlighting",
        "de": "Websites ohne Markierung",
        "fr": "Sites sans surlignage",
        "es": "Sitios sin resaltado",
        "it": "Siti senza evidenziazione",
        "nl": "Sites zonder markering",
    },
    "disabledSitesHelp": {
        "en": "Hostname exactly as shown in the address bar, for example saatpilot.de.",
        "de": "Hostname genau so, wie er in der Adresszeile steht, zum Beispiel saatpilot.de.",
        "fr": "Nom d'hôte tel qu'il apparaît dans la barre d'adresse, par exemple saatpilot.de.",
        "es": "Nombre de host tal como aparece en la barra de direcciones, por ejemplo saatpilot.de.",
        "it": "Nome host esattamente come nella barra degli indirizzi, per esempio saatpilot.de.",
        "nl": "Hostnaam precies zoals in de adresbalk, bijvoorbeeld saatpilot.de.",
    },
    "addSite": {
        "en": "Add",
        "de": "Hinzufügen",
        "fr": "Ajouter",
        "es": "Añadir",
        "it": "Aggiungi",
        "nl": "Toevoegen",
    },
    "remove": {
        "en": "Remove",
        "de": "Entfernen",
        "fr": "Retirer",
        "es": "Quitar",
        "it": "Rimuovi",
        "nl": "Verwijderen",
    },
    "invalidHost": {
        "en": "That is not a hostname.",
        "de": "Das ist kein Hostname.",
        "fr": "Ce n'est pas un nom d'hôte.",
        "es": "Eso no es un nombre de host.",
        "it": "Questo non è un nome host.",
        "nl": "Dat is geen hostnaam.",
    },
    "emptySites": {
        "en": "No sites excluded.",
        "de": "Keine Website ausgenommen.",
        "fr": "Aucun site exclu.",
        "es": "Ningún sitio excluido.",
        "it": "Nessun sito escluso.",
        "nl": "Geen sites uitgesloten.",
    },
    "save": {"en": "Save", "de": "Speichern", "fr": "Enregistrer", "es": "Guardar", "it": "Salva", "nl": "Opslaan"},
    "saved": {
        "en": "Saved.",
        "de": "Gespeichert.",
        "fr": "Enregistré.",
        "es": "Guardado.",
        "it": "Salvato.",
        "nl": "Opgeslagen.",
    },
    "close": {"en": "Close", "de": "Schließen", "fr": "Fermer", "es": "Cerrar", "it": "Chiudi", "nl": "Sluiten"},
    "loading": {
        "en": "Loading …",
        "de": "Wird geladen …",
        "fr": "Chargement …",
        "es": "Cargando …",
        "it": "Caricamento …",
        "nl": "Laden …",
    },
    "notFound": {
        "en": "No plant record in Catalogue of Life or GBIF.",
        "de": "Kein Pflanzeneintrag im Catalogue of Life oder bei GBIF.",
        "fr": "Aucun enregistrement végétal dans le Catalogue of Life ou chez GBIF.",
        "es": "No hay registro vegetal en Catalogue of Life ni en GBIF.",
        "it": "Nessuna scheda vegetale in Catalogue of Life o in GBIF.",
        "nl": "Geen plantenrecord in Catalogue of Life of bij GBIF.",
    },
    "networkError": {
        "en": "The sources are unreachable right now. Try again later.",
        "de": "Die Quellen sind gerade nicht erreichbar. Bitte später erneut versuchen.",
        "fr": "Les sources sont injoignables pour le moment. Réessayez plus tard.",
        "es": "Las fuentes no están disponibles ahora. Inténtelo más tarde.",
        "it": "Le fonti non sono raggiungibili in questo momento. Riprova più tardi.",
        "nl": "De bronnen zijn nu niet bereikbaar. Probeer het later opnieuw.",
    },
    "acceptedName": FMT["accepted"],
    "synonymOf": {
        "en": "Synonym of",
        "de": "Synonym von",
        "fr": "Synonyme de",
        "es": "Sinónimo de",
        "it": "Sinonimo di",
        "nl": "Synoniem van",
    },
    "statusLabel": FMT["status"],
    "statusAccepted": {
        "en": "accepted",
        "de": "akzeptiert",
        "fr": "accepté",
        "es": "aceptado",
        "it": "accettato",
        "nl": "geaccepteerd",
    },
    "statusProvisional": {
        "en": "provisionally accepted",
        "de": "vorläufig akzeptiert",
        "fr": "provisoirement accepté",
        "es": "provisionalmente aceptado",
        "it": "provvisoriamente accettato",
        "nl": "voorlopig geaccepteerd",
    },
    "statusSynonym": {
        "en": "synonym",
        "de": "Synonym",
        "fr": "synonyme",
        "es": "sinónimo",
        "it": "sinonimo",
        "nl": "synoniem",
    },
    "statusAmbiguous": {
        "en": "ambiguous synonym",
        "de": "unklares Synonym",
        "fr": "synonyme ambigu",
        "es": "sinónimo ambiguo",
        "it": "sinonimo ambiguo",
        "nl": "dubbelzinnig synoniem",
    },
    "family": FMT["family"],
    "noSynonyms": {
        "en": "No synonyms on record.",
        "de": "Keine Synonyme verzeichnet.",
        "fr": "Aucun synonyme enregistré.",
        "es": "No hay sinónimos registrados.",
        "it": "Nessun sinonimo registrato.",
        "nl": "Geen synoniemen geregistreerd.",
    },
    "noEnglish": {
        "en": "No English common names in GBIF.",
        "de": "Keine englischen Trivialnamen bei GBIF.",
        "fr": "Aucun nom commun anglais dans GBIF.",
        "es": "No hay nombres comunes en inglés en GBIF.",
        "it": "Nessun nome comune inglese in GBIF.",
        "nl": "Geen Engelse volksnamen in GBIF.",
    },
    "homotypicTitle": {
        "en": "Homotypic synonym (same type)",
        "de": "Homotypisches Synonym (gleicher Typus)",
        "fr": "Synonyme homotypique (même type)",
        "es": "Sinónimo homotípico (mismo tipo)",
        "it": "Sinonimo omotipico (stesso tipo)",
        "nl": "Homotypisch synoniem (hetzelfde type)",
    },
    "sourceCol": {
        "en": "Catalogue of Life record",
        "de": "Eintrag im Catalogue of Life",
        "fr": "Fiche du Catalogue of Life",
        "es": "Ficha de Catalogue of Life",
        "it": "Scheda di Catalogue of Life",
        "nl": "Record in Catalogue of Life",
    },
    "sourceGbif": {
        "en": "GBIF record",
        "de": "Eintrag bei GBIF",
        "fr": "Fiche GBIF",
        "es": "Ficha de GBIF",
        "it": "Scheda GBIF",
        "nl": "GBIF-record",
    },
    "countSynonyms": {
        "en": "{count} synonyms",
        "de": "{count} Synonyme",
        "fr": "{count} synonymes",
        "es": "{count} sinónimos",
        "it": "{count} sinonimi",
        "nl": "{count} synoniemen",
    },
    "countNames": {
        "en": "{count} English names",
        "de": "{count} englische Namen",
        "fr": "{count} noms anglais",
        "es": "{count} nombres en inglés",
        "it": "{count} nomi inglesi",
        "nl": "{count} Engelse namen",
    },
    "menuToggleHighlight": {
        "en": "Toggle highlighting (everywhere)",
        "de": "Markierung an/aus (überall)",
        "fr": "Activer ou désactiver le surlignage (partout)",
        "es": "Activar o desactivar el resaltado (en todas partes)",
        "it": "Attiva o disattiva l'evidenziazione (ovunque)",
        "nl": "Markering aan/uit (overal)",
    },
    "menuToggleSite": {
        "en": "Toggle on this website",
        "de": "Auf dieser Website an/aus",
        "fr": "Activer ou désactiver sur ce site",
        "es": "Activar o desactivar en este sitio",
        "it": "Attiva o disattiva in questo sito",
        "nl": "Aan/uit op deze website",
    },
    "menuCycleDisplay": {
        "en": "Display: synonyms / English / both",
        "de": "Anzeige: Synonyme / Englisch / Beides",
        "fr": "Affichage : synonymes / anglais / les deux",
        "es": "Vista: sinónimos / inglés / ambos",
        "it": "Vista: sinonimi / inglese / entrambi",
        "nl": "Weergave: synoniemen / Engels / beide",
    },
    "menuCycleLanguage": {
        "en": "Cycle interface language",
        "de": "Oberflächensprache wechseln",
        "fr": "Changer la langue de l'interface",
        "es": "Cambiar el idioma de la interfaz",
        "it": "Cambia la lingua dell'interfaccia",
        "nl": "Interfacetaal wisselen",
    },
}

# msgid -> translations. English msgid is the gettext source.
CMS = {
    "Botanical Synonyms": {
        "de": "Botanische Synonyme",
        "fr": "Synonymes botaniques",
        "es": "Sinónimos botánicos",
        "it": "Sinonimi botanici",
        "nl": "Botanische synoniemen",
    },
    "Settings": {"de": "Einstellungen", "fr": "Réglages", "es": "Ajustes", "it": "Impostazioni", "nl": "Instellingen"},
    "Synonyms": {"de": "Synonyme", "fr": "Synonymes", "es": "Sinónimos", "it": "Sinonimi", "nl": "Synoniemen"},
    "English common names": {
        "de": "Englische Trivialnamen",
        "fr": "Noms communs anglais",
        "es": "Nombres comunes en inglés",
        "it": "Nomi comuni inglesi",
        "nl": "Engelse volksnamen",
    },
    "Both": {"de": "Beides", "fr": "Les deux", "es": "Ambos", "it": "Entrambi", "nl": "Beide"},
    "Automatic (site language)": {
        "de": "Automatisch (Sprache der Website)",
        "fr": "Automatique (langue du site)",
        "es": "Automático (idioma del sitio)",
        "it": "Automatico (lingua del sito)",
        "nl": "Automatisch (taal van de site)",
    },
    "Automatic (interface language)": {
        "de": "Automatisch (Oberflächensprache)",
        "fr": "Automatique (langue de l'interface)",
        "es": "Automático (idioma de la interfaz)",
        "it": "Automatico (lingua dell'interfaccia)",
        "nl": "Automatisch (interfacetaal)",
    },
    "German": {"de": "Deutsch", "fr": "Allemand", "es": "Alemán", "it": "Tedesco", "nl": "Duits"},
    "English": {"de": "Englisch", "fr": "Anglais", "es": "Inglés", "it": "Inglese", "nl": "Engels"},
    "French": {"de": "Französisch", "fr": "Français", "es": "Francés", "it": "Francese", "nl": "Frans"},
    "Spanish": {"de": "Spanisch", "fr": "Espagnol", "es": "Español", "it": "Spagnolo", "nl": "Spaans"},
    "Italian": {"de": "Italienisch", "fr": "Italien", "es": "Italiano", "it": "Italiano", "nl": "Italiaans"},
    "Dutch": {"de": "Niederländisch", "fr": "Néerlandais", "es": "Neerlandés", "it": "Olandese", "nl": "Nederlands"},
    "Automatic markup": {
        "de": "Automatische Markierung",
        "fr": "Balisage automatique",
        "es": "Marcado automático",
        "it": "Marcatura automatica",
        "nl": "Automatische markering",
    },
    "Detect scientific plant names on single posts and pages": {
        "de": "Wissenschaftliche Pflanzennamen in einzelnen Beiträgen und Seiten erkennen",
        "fr": "Repérer les noms scientifiques de plantes dans les articles et les pages",
        "es": "Detectar nombres científicos de plantas en entradas y páginas individuales",
        "it": "Riconoscere i nomi scientifici delle piante nei singoli articoli e nelle pagine",
        "nl": "Wetenschappelijke plantennamen in losse berichten en pagina's herkennen",
    },
    "Content area (CSS selector)": {
        "de": "Inhaltsbereich (CSS-Selektor)",
        "fr": "Zone de contenu (sélecteur CSS)",
        "es": "Área de contenido (selector CSS)",
        "it": "Area del contenuto (selettore CSS)",
        "nl": "Inhoudsgebied (CSS-selector)",
    },
    "The first element matching this selector is scanned for plant names.": {
        "de": "Das erste Element, das auf diesen Selektor passt, wird nach Pflanzennamen durchsucht.",
        "fr": "Le premier élément correspondant à ce sélecteur est analysé pour y trouver des noms de plantes.",
        "es": "El primer elemento que coincide con este selector se examina en busca de nombres de plantas.",
        "it": "Il primo elemento che corrisponde a questo selettore viene analizzato per i nomi delle piante.",
        "nl": "Het eerste element dat aan deze selector voldoet, wordt op plantennamen doorzocht.",
    },
    "Popover shows": {
        "de": "Der Kasten zeigt",
        "fr": "Le panneau affiche",
        "es": "El recuadro muestra",
        "it": "Il riquadro mostra",
        "nl": "Het venster toont",
    },
    "Popover language": {
        "de": "Sprache des Kastens",
        "fr": "Langue du panneau",
        "es": "Idioma del recuadro",
        "it": "Lingua del riquadro",
        "nl": "Taal van het venster",
    },
    "Credit link": {"de": "Hinweislink", "fr": "Lien de crédit", "es": "Enlace de crédito", "it": "Link di attribuzione", "nl": "Creditlink"},
    'Show a small "SaatPilot" credit link in the popover (off by default)': {
        "de": 'Einen kleinen „SaatPilot“-Hinweislink im Kasten anzeigen (standardmäßig aus)',
        "fr": "Afficher un petit lien « SaatPilot » dans le panneau (désactivé par défaut)",
        "es": "Mostrar un pequeño enlace «SaatPilot» en el recuadro (desactivado por defecto)",
        "it": "Mostra un piccolo link «SaatPilot» nel riquadro (disattivato per impostazione predefinita)",
        "nl": "Een kleine „SaatPilot”-creditlink in het venster tonen (standaard uit)",
    },
    "Shortcode:": {"de": "Shortcode:", "fr": "Code court :", "es": "Shortcode:", "it": "Shortcode:", "nl": "Shortcode:"},
    "When a visitor clicks a plant name, only that name is sent from the visitor's browser to api.catalogueoflife.org and api.gbif.org. See the plugin readme for details.": {
        "de": "Wenn eine Besucherin oder ein Besucher einen Pflanzennamen anklickt, wird nur dieser Name aus dem Browser an api.catalogueoflife.org und api.gbif.org gesendet. Einzelheiten stehen in der Readme des Plugins.",
        "fr": "Lorsqu'un visiteur clique sur un nom de plante, seul ce nom est envoyé depuis son navigateur à api.catalogueoflife.org et api.gbif.org. Voir le fichier readme pour le détail.",
        "es": "Cuando un visitante hace clic en un nombre de planta, solo ese nombre se envía desde su navegador a api.catalogueoflife.org y api.gbif.org. Consulte el readme del plugin.",
        "it": "Quando un visitatore fa clic su un nome di pianta, solo quel nome viene inviato dal suo browser a api.catalogueoflife.org e api.gbif.org. Vedere il readme del plugin.",
        "nl": "Als een bezoeker op een plantennaam klikt, wordt alleen die naam vanuit de browser naar api.catalogueoflife.org en api.gbif.org gestuurd. Zie de readme van de plugin.",
    },
    "Botanical synonyms lookup (SaatPilot)": {
        "de": "Botanische Synonyme (SaatPilot)",
        "fr": "Recherche de synonymes botaniques (SaatPilot)",
        "es": "Consulta de sinónimos botánicos (SaatPilot)",
        "it": "Ricerca di sinonimi botanici (SaatPilot)",
        "nl": "Opzoeken van botanische synoniemen (SaatPilot)",
    },
    "Search form for scientific plant names: accepted name, synonyms and English common names.": {
        "de": "Suchformular für wissenschaftliche Pflanzennamen: akzeptierter Name, Synonyme und englische Trivialnamen.",
        "fr": "Formulaire de recherche pour les noms scientifiques de plantes : nom accepté, synonymes et noms communs anglais.",
        "es": "Formulario de búsqueda de nombres científicos de plantas: nombre aceptado, sinónimos y nombres comunes en inglés.",
        "it": "Modulo di ricerca per nomi scientifici di piante: nome accettato, sinonimi e nomi comuni inglesi.",
        "nl": "Zoekformulier voor wetenschappelijke plantennamen: geaccepteerde naam, synoniemen en Engelse volksnamen.",
    },
    "Botanical synonyms": {
        "de": "Botanische Synonyme",
        "fr": "Synonymes botaniques",
        "es": "Sinónimos botánicos",
        "it": "Sinonimi botanici",
        "nl": "Botanische synoniemen",
    },
    "What to show": {
        "de": "Was anzeigen",
        "fr": "Quoi afficher",
        "es": "Qué mostrar",
        "it": "Cosa mostrare",
        "nl": "Wat tonen",
    },
    "Synonyms and English common names": {
        "de": "Synonyme und englische Trivialnamen",
        "fr": "Synonymes et noms communs anglais",
        "es": "Sinónimos y nombres comunes en inglés",
        "it": "Sinonimi e nomi comuni inglesi",
        "nl": "Synoniemen en Engelse volksnamen",
    },
    "Synonyms only": {
        "de": "Nur Synonyme",
        "fr": "Synonymes seulement",
        "es": "Solo sinónimos",
        "it": "Solo sinonimi",
        "nl": "Alleen synoniemen",
    },
    "English common names only": {
        "de": "Nur englische Trivialnamen",
        "fr": "Noms communs anglais seulement",
        "es": "Solo nombres comunes en inglés",
        "it": "Solo nomi comuni inglesi",
        "nl": "Alleen Engelse volksnamen",
    },
    "Language of the result labels": {
        "de": "Sprache der Beschriftungen",
        "fr": "Langue des libellés",
        "es": "Idioma de las etiquetas",
        "it": "Lingua delle etichette",
        "nl": "Taal van de labels",
    },
    "Maximum number of synonyms": {
        "de": "Maximale Anzahl Synonyme",
        "fr": "Nombre maximal de synonymes",
        "es": "Número máximo de sinónimos",
        "it": "Numero massimo di sinonimi",
        "nl": "Maximaal aantal synoniemen",
    },
    "0 = show all": {
        "de": "0 = alle anzeigen",
        "fr": "0 = tout afficher",
        "es": "0 = mostrar todos",
        "it": "0 = mostra tutti",
        "nl": "0 = alles tonen",
    },
    "0 shows all synonyms.": {
        "de": "0 zeigt alle Synonyme.",
        "fr": "0 affiche tous les synonymes.",
        "es": "0 muestra todos los sinónimos.",
        "it": "0 mostra tutti i sinonimi.",
        "nl": "0 toont alle synoniemen.",
    },
    "Fixed plant name (optional)": {
        "de": "Fester Pflanzenname (optional)",
        "fr": "Nom de plante fixe (facultatif)",
        "es": "Nombre de planta fijo (opcional)",
        "it": "Nome di pianta fisso (facoltativo)",
        "nl": "Vaste plantennaam (optioneel)",
    },
    "If set, the plugin shows this plant name directly instead of a search form.": {
        "de": "Wenn gesetzt, zeigt das Plugin diesen Pflanzennamen direkt an, statt eines Suchformulars.",
        "fr": "Si ce champ est rempli, le plugin affiche directement ce nom de plante au lieu d'un formulaire de recherche.",
        "es": "Si se indica, el plugin muestra directamente este nombre de planta en lugar de un formulario de búsqueda.",
        "it": "Se impostato, il plugin mostra direttamente questo nome di pianta invece di un modulo di ricerca.",
        "nl": "Als dit is ingevuld, toont de plugin deze plantennaam direct in plaats van een zoekformulier.",
    },
    "If set, the module shows this plant name directly instead of a search form.": {
        "de": "Wenn gesetzt, zeigt das Modul diesen Pflanzennamen direkt an, statt eines Suchformulars.",
        "fr": "Si ce champ est rempli, le module affiche directement ce nom de plante au lieu d'un formulaire de recherche.",
        "es": "Si se indica, el módulo muestra directamente este nombre de planta en lugar de un formulario de búsqueda.",
        "it": "Se impostato, il modulo mostra direttamente questo nome di pianta invece di un modulo di ricerca.",
        "nl": "Als dit is ingevuld, toont de module deze plantennaam direct in plaats van een zoekformulier.",
    },
    "If set, the block shows this plant name directly instead of a search form.": {
        "de": "Wenn gesetzt, zeigt der Block diesen Pflanzennamen direkt an, statt eines Suchformulars.",
        "fr": "Si ce champ est rempli, le bloc affiche directement ce nom de plante au lieu d'un formulaire de recherche.",
        "es": "Si se indica, el bloque muestra directamente este nombre de planta en lugar de un formulario de búsqueda.",
        "it": "Se impostato, il blocco mostra direttamente questo nome di pianta invece di un modulo di ricerca.",
        "nl": "Als dit is ingevuld, toont het blok deze plantennaam direct in plaats van een zoekformulier.",
    },
    "Scientific plant name": {
        "de": "Wissenschaftlicher Pflanzenname",
        "fr": "Nom scientifique de la plante",
        "es": "Nombre científico de la planta",
        "it": "Nome scientifico della pianta",
        "nl": "Wetenschappelijke plantennaam",
    },
    "e.g. Nepeta cataria": {
        "de": "z. B. Nepeta cataria",
        "fr": "p. ex. Nepeta cataria",
        "es": "p. ej. Nepeta cataria",
        "it": "es. Nepeta cataria",
        "nl": "bijv. Nepeta cataria",
    },
    "Look up": {
        "de": "Nachschlagen",
        "fr": "Rechercher",
        "es": "Consultar",
        "it": "Cerca",
        "nl": "Opzoeken",
    },
    "The lookup failed because Catalogue of Life and GBIF could not be reached. Please try again later.": {
        "de": "Die Abfrage ist fehlgeschlagen, weil Catalogue of Life und GBIF nicht erreichbar waren. Bitte später erneut versuchen.",
        "fr": "La recherche a échoué, car le Catalogue of Life et GBIF étaient injoignables. Veuillez réessayer plus tard.",
        "es": "La consulta ha fallado porque Catalogue of Life y GBIF no estaban disponibles. Inténtelo más tarde.",
        "it": "La ricerca non è riuscita perché Catalogue of Life e GBIF non erano raggiungibili. Riprova più tardi.",
        "nl": "De zoekopdracht is mislukt omdat Catalogue of Life en GBIF niet bereikbaar waren. Probeer het later opnieuw.",
    },
    "New search": {
        "de": "Neue Suche",
        "fr": "Nouvelle recherche",
        "es": "Nueva búsqueda",
        "it": "Nuova ricerca",
        "nl": "Nieuwe zoekopdracht",
    },
    "Please enter a scientific plant name with at least 5 characters.": {
        "de": "Bitte einen wissenschaftlichen Pflanzennamen mit mindestens 5 Zeichen eingeben.",
        "fr": "Veuillez saisir un nom scientifique de plante d'au moins 5 caractères.",
        "es": "Introduzca un nombre científico de planta de al menos 5 caracteres.",
        "it": "Inserire un nome scientifico di pianta di almeno 5 caratteri.",
        "nl": "Voer een wetenschappelijke plantennaam van minstens 5 tekens in.",
    },
    "SaatPilot": {"de": "SaatPilot", "fr": "SaatPilot", "es": "SaatPilot", "it": "SaatPilot", "nl": "SaatPilot"},
    "Fixed plant name": {
        "de": "Fester Pflanzenname",
        "fr": "Nom de plante fixe",
        "es": "Nombre de planta fijo",
        "it": "Nome di pianta fisso",
        "nl": "Vaste plantennaam",
    },
    "Botanical synonyms lookup block": {
        "de": "Block für botanische Synonyme",
        "fr": "Bloc de recherche de synonymes botaniques",
        "es": "Bloque de consulta de sinónimos botánicos",
        "it": "Blocco di ricerca dei sinonimi botanici",
        "nl": "Blok voor botanische synoniemen",
    },
}

JOOMLA_KEYS = {
    "MOD_SAATPILOT_SYNONYMS": "Botanical Synonyms (SaatPilot)",
    "MOD_SAATPILOT_SYNONYMS_XML_DESCRIPTION": "Looks up botanical synonyms, the accepted name, family and English common names of scientific plant names (Catalogue of Life, GBIF). Visitors get a search form, or you can fix a plant name. By SaatPilot, online seed shop: https://www.saatpilot.de",
    "MOD_SAATPILOT_SYNONYMS_FIELD_NAME_LABEL": "Fixed plant name (optional)",
    "MOD_SAATPILOT_SYNONYMS_FIELD_NAME_DESC": "If set, the module shows this plant name directly instead of a search form.",
    "MOD_SAATPILOT_SYNONYMS_FIELD_MODE_LABEL": "What to show",
    "MOD_SAATPILOT_SYNONYMS_MODE_BOTH": "Synonyms and English common names",
    "MOD_SAATPILOT_SYNONYMS_MODE_SYNONYMS": "Synonyms only",
    "MOD_SAATPILOT_SYNONYMS_MODE_VERNACULAR": "English common names only",
    "MOD_SAATPILOT_SYNONYMS_FIELD_LANG_LABEL": "Language of the result labels",
    "MOD_SAATPILOT_SYNONYMS_LANG_AUTO": "Automatic (site language)",
    "MOD_SAATPILOT_SYNONYMS_LANG_EN": "English",
    "MOD_SAATPILOT_SYNONYMS_LANG_DE": "German",
    "MOD_SAATPILOT_SYNONYMS_LANG_FR": "French",
    "MOD_SAATPILOT_SYNONYMS_LANG_ES": "Spanish",
    "MOD_SAATPILOT_SYNONYMS_LANG_IT": "Italian",
    "MOD_SAATPILOT_SYNONYMS_LANG_NL": "Dutch",
    "MOD_SAATPILOT_SYNONYMS_FIELD_LIMIT_LABEL": "Maximum number of synonyms",
    "MOD_SAATPILOT_SYNONYMS_FIELD_LIMIT_DESC": "0 = show all",
    "MOD_SAATPILOT_SYNONYMS_LABEL": "Scientific plant name",
    "MOD_SAATPILOT_SYNONYMS_PLACEHOLDER": "e.g. Nepeta cataria",
    "MOD_SAATPILOT_SYNONYMS_SUBMIT": "Look up",
    "MOD_SAATPILOT_SYNONYMS_TOO_SHORT": "Please enter a scientific plant name with at least 5 characters.",
    "MOD_SAATPILOT_SYNONYMS_FAILED": "The lookup failed because Catalogue of Life and GBIF could not be reached. Please try again later.",
}

JOOMLA_LONG = {
    "en": "Looks up botanical synonyms, the accepted name, family and English common names of scientific plant names (Catalogue of Life, GBIF). Visitors get a search form, or you can fix a plant name. By SaatPilot, online seed shop: https://www.saatpilot.de",
    "de": "Schlägt botanische Synonyme, den akzeptierten Namen, die Familie und englische Trivialnamen wissenschaftlicher Pflanzennamen nach (Catalogue of Life, GBIF). Besucher erhalten ein Suchformular, alternativ lässt sich ein fester Pflanzenname vorgeben. Von SaatPilot, Online-Saatgutshop: https://www.saatpilot.de",
    "fr": "Recherche les synonymes botaniques, le nom accepté, la famille et les noms communs anglais des noms scientifiques de plantes (Catalogue of Life, GBIF). Les visiteurs obtiennent un formulaire de recherche, ou vous pouvez fixer un nom. Par SaatPilot, boutique de semences en ligne : https://www.saatpilot.de",
    "es": "Consulta sinónimos botánicos, el nombre aceptado, la familia y los nombres comunes en inglés de los nombres científicos de plantas (Catalogue of Life, GBIF). Los visitantes obtienen un formulario de búsqueda, o puede fijar un nombre. De SaatPilot, tienda de semillas en línea: https://www.saatpilot.de",
    "it": "Cerca sinonimi botanici, il nome accettato, la famiglia e i nomi comuni inglesi dei nomi scientifici delle piante (Catalogue of Life, GBIF). I visitatori ottengono un modulo di ricerca, oppure si può fissare un nome. Di SaatPilot, negozio di semi online: https://www.saatpilot.de",
    "nl": "Zoekt botanische synoniemen, de geaccepteerde naam, de familie en Engelse volksnamen van wetenschappelijke plantennamen op (Catalogue of Life, GBIF). Bezoekers krijgen een zoekformulier, of u legt een naam vast. Van SaatPilot, online zaadwinkel: https://www.saatpilot.de",
}

TYPO3_IDS = [
    ("plugin.title", "Botanical synonyms lookup (SaatPilot)"),
    ("plugin.description", "Search form for scientific plant names: accepted name, synonyms and English common names."),
    ("flexform.sheet", "Botanical synonyms"),
    ("flexform.mode", "What to show"),
    ("flexform.mode.both", "Synonyms and English common names"),
    ("flexform.mode.synonyms", "Synonyms only"),
    ("flexform.mode.vernacular", "English common names only"),
    ("flexform.language", "Language of the result labels"),
    ("flexform.language.auto", "Automatic (site language)"),
    ("flexform.language.en", "English"),
    ("flexform.language.de", "German"),
    ("flexform.language.fr", "French"),
    ("flexform.language.es", "Spanish"),
    ("flexform.language.it", "Italian"),
    ("flexform.language.nl", "Dutch"),
    ("flexform.limit", "Maximum number of synonyms"),
    ("flexform.limit.description", "0 = show all"),
    ("flexform.name", "Fixed plant name (optional)"),
    ("flexform.name.description", "If set, the plugin shows this plant name directly instead of a search form."),
    ("form.label", "Scientific plant name"),
    ("form.placeholder", "e.g. Nepeta cataria"),
    ("form.submit", "Look up"),
    ("result.error", "The lookup failed because Catalogue of Life and GBIF could not be reached. Please try again later."),
    ("result.again", "New search"),
    ("result.empty", "Please enter a scientific plant name with at least 5 characters."),
]

QGIS = {
    "menu": {
        "en": "&SaatPilot Botanical Synonyms",
        "de": "&SaatPilot Botanische Synonyme",
        "fr": "&SaatPilot synonymes botaniques",
        "es": "&SaatPilot sinónimos botánicos",
        "it": "&SaatPilot sinonimi botanici",
        "nl": "&SaatPilot botanische synoniemen",
    },
    "action": {
        "en": "Botanical Synonyms (SaatPilot)",
        "de": "Botanische Synonyme (SaatPilot)",
        "fr": "Synonymes botaniques (SaatPilot)",
        "es": "Sinónimos botánicos (SaatPilot)",
        "it": "Sinonimi botanici (SaatPilot)",
        "nl": "Botanische synoniemen (SaatPilot)",
    },
    "tooltip": {
        "en": "Look up botanical synonyms and English common names of a plant name",
        "de": "Botanische Synonyme und englische Trivialnamen eines Pflanzennamens nachschlagen",
        "fr": "Rechercher les synonymes botaniques et les noms communs anglais d'un nom de plante",
        "es": "Consultar los sinónimos botánicos y los nombres comunes en inglés de un nombre de planta",
        "it": "Cercare i sinonimi botanici e i nomi comuni inglesi di un nome di pianta",
        "nl": "Botanische synoniemen en Engelse volksnamen van een plantennaam opzoeken",
    },
    "window": {
        "en": "Botanical Synonyms – SaatPilot",
        "de": "Botanische Synonyme – SaatPilot",
        "fr": "Synonymes botaniques – SaatPilot",
        "es": "Sinónimos botánicos – SaatPilot",
        "it": "Sinonimi botanici – SaatPilot",
        "nl": "Botanische synoniemen – SaatPilot",
    },
    "placeholder": {
        "en": "Scientific plant name, e.g. Nepeta cataria",
        "de": "Wissenschaftlicher Pflanzenname, z. B. Nepeta cataria",
        "fr": "Nom scientifique, p. ex. Nepeta cataria",
        "es": "Nombre científico, p. ej. Nepeta cataria",
        "it": "Nome scientifico, es. Nepeta cataria",
        "nl": "Wetenschappelijke plantennaam, bijv. Nepeta cataria",
    },
    "lookup": {"en": "Look up", "de": "Nachschlagen", "fr": "Rechercher", "es": "Consultar", "it": "Cerca", "nl": "Opzoeken"},
    "modeBoth": {
        "en": "Synonyms + English names",
        "de": "Synonyme + englische Namen",
        "fr": "Synonymes + noms anglais",
        "es": "Sinónimos + nombres en inglés",
        "it": "Sinonimi + nomi inglesi",
        "nl": "Synoniemen + Engelse namen",
    },
    "modeSynonyms": FMT["synonyms"],
    "modeEnglish": FMT["english"],
    "field": {
        "en": "Field of active layer:",
        "de": "Feld der aktiven Ebene:",
        "fr": "Champ de la couche active :",
        "es": "Campo de la capa activa:",
        "it": "Campo del layer attivo:",
        "nl": "Veld van de actieve laag:",
    },
    "useSelection": {
        "en": "Use selected feature",
        "de": "Gewähltes Objekt verwenden",
        "fr": "Utiliser l'entité sélectionnée",
        "es": "Usar el elemento seleccionado",
        "it": "Usa l'elemento selezionato",
        "nl": "Geselecteerd object gebruiken",
    },
    "selectFirst": {
        "en": "Select a feature in the active layer first.",
        "de": "Bitte zuerst ein Objekt in der aktiven Ebene auswählen.",
        "fr": "Sélectionnez d'abord une entité dans la couche active.",
        "es": "Seleccione primero un elemento de la capa activa.",
        "it": "Selezionare prima un elemento nel layer attivo.",
        "nl": "Selecteer eerst een object in de actieve laag.",
    },
    "loading": {"en": "Loading …", "de": "Wird geladen …", "fr": "Chargement …", "es": "Cargando …", "it": "Caricamento …", "nl": "Laden …"},
    "network": {
        "en": "Catalogue of Life and GBIF are not reachable right now. Please try again later.",
        "de": "Catalogue of Life und GBIF sind gerade nicht erreichbar. Bitte später erneut versuchen.",
        "fr": "Le Catalogue of Life et GBIF sont injoignables pour le moment. Veuillez réessayer plus tard.",
        "es": "Catalogue of Life y GBIF no están disponibles ahora. Inténtelo más tarde.",
        "it": "Catalogue of Life e GBIF non sono raggiungibili in questo momento. Riprova più tardi.",
        "nl": "Catalogue of Life en GBIF zijn nu niet bereikbaar. Probeer het later opnieuw.",
    },
    "credit": {
        "en": 'Data: Catalogue of Life, GBIF · Plugin by <a href="{0}">SaatPilot</a>',
        "de": 'Daten: Catalogue of Life, GBIF · Plugin von <a href="{0}">SaatPilot</a>',
        "fr": 'Données : Catalogue of Life, GBIF · Extension de <a href="{0}">SaatPilot</a>',
        "es": 'Datos: Catalogue of Life, GBIF · Complemento de <a href="{0}">SaatPilot</a>',
        "it": 'Dati: Catalogue of Life, GBIF · Plugin di <a href="{0}">SaatPilot</a>',
        "nl": 'Gegevens: Catalogue of Life, GBIF · Plugin van <a href="{0}">SaatPilot</a>',
    },
}

LIBRE_UI = {
    "needName": {
        "en": "Please select a scientific plant name first, e.g. Nepeta cataria.",
        "de": "Bitte zuerst einen wissenschaftlichen Pflanzennamen markieren, z. B. Nepeta cataria.",
        "fr": "Veuillez d'abord sélectionner un nom scientifique de plante, p. ex. Nepeta cataria.",
        "es": "Seleccione primero un nombre científico de planta, p. ej. Nepeta cataria.",
        "it": "Selezionare prima un nome scientifico di pianta, es. Nepeta cataria.",
        "nl": "Selecteer eerst een wetenschappelijke plantennaam, bijv. Nepeta cataria.",
    },
    "network": QGIS["network"],
    "menu": {
        "en": "Botanical Synonyms (SaatPilot)",
        "de": "Botanische Synonyme (SaatPilot)",
        "fr": "Synonymes botaniques (SaatPilot)",
        "es": "Sinónimos botánicos (SaatPilot)",
        "it": "Sinonimi botanici (SaatPilot)",
        "nl": "Botanische synoniemen (SaatPilot)",
    },
}

VS_UI = {
    "replace": {
        "en": "Replace in text",
        "de": "Im Text ersetzen",
        "fr": "Remplacer dans le texte",
        "es": "Sustituir en el texto",
        "it": "Sostituisci nel testo",
        "nl": "Vervangen in de tekst",
    },
    "copy": {
        "en": "Copy to clipboard",
        "de": "In die Zwischenablage",
        "fr": "Copier dans le presse-papiers",
        "es": "Copiar al portapapeles",
        "it": "Copia negli appunti",
        "nl": "Naar het klembord kopiëren",
    },
    "open": {
        "en": "Open in browser",
        "de": "Im Browser öffnen",
        "fr": "Ouvrir dans le navigateur",
        "es": "Abrir en el navegador",
        "it": "Apri nel browser",
        "nl": "Openen in de browser",
    },
    "by": {
        "en": "SaatPilot botanical synonyms",
        "de": "SaatPilot – botanische Synonyme",
        "fr": "SaatPilot – synonymes botaniques",
        "es": "SaatPilot – sinónimos botánicos",
        "it": "SaatPilot – sinonimi botanici",
        "nl": "SaatPilot – botanische synoniemen",
    },
    "acc": FMT["accepted"],
    "syn": FMT["synonyms"],
    "eng": FMT["english"],
    "src": FMT["sources"],
    "lookupFailed": {
        "en": "Lookup failed ({message}). Catalogue of Life and GBIF could not be reached.",
        "de": "Abfrage fehlgeschlagen ({message}). Catalogue of Life und GBIF waren nicht erreichbar.",
        "fr": "Recherche échouée ({message}). Le Catalogue of Life et GBIF étaient injoignables.",
        "es": "Consulta fallida ({message}). Catalogue of Life y GBIF no estaban disponibles.",
        "it": "Ricerca non riuscita ({message}). Catalogue of Life e GBIF non erano raggiungibili.",
        "nl": "Zoeken mislukt ({message}). Catalogue of Life en GBIF waren niet bereikbaar.",
    },
    "promptName": {
        "en": "Scientific plant name",
        "de": "Wissenschaftlicher Pflanzenname",
        "fr": "Nom scientifique de la plante",
        "es": "Nombre científico de la planta",
        "it": "Nome scientifico della pianta",
        "nl": "Wetenschappelijke plantennaam",
    },
    "pickPlaceholder": {
        "en": "Pick an entry: replaces the name in the text",
        "de": "Eintrag wählen: ersetzt den Namen im Text",
        "fr": "Choisir une entrée : remplace le nom dans le texte",
        "es": "Elija una entrada: sustituye el nombre en el texto",
        "it": "Scegli una voce: sostituisce il nome nel testo",
        "nl": "Kies een item: vervangt de naam in de tekst",
    },
    "noCursor": {
        "en": "No plant name found at the cursor.",
        "de": "Kein Pflanzenname an der Cursorposition gefunden.",
        "fr": "Aucun nom de plante trouvé au curseur.",
        "es": "No se ha encontrado ningún nombre de planta en el cursor.",
        "it": "Nessun nome di pianta trovato alla posizione del cursore.",
        "nl": "Geen plantennaam gevonden bij de cursor.",
    },
    "noneInDoc": {
        "en": "No plant names found in this document.",
        "de": "Keine Pflanzennamen im Dokument gefunden.",
        "fr": "Aucun nom de plante trouvé dans ce document.",
        "es": "No se han encontrado nombres de plantas en este documento.",
        "it": "Nessun nome di pianta trovato in questo documento.",
        "nl": "Geen plantennamen gevonden in dit document.",
    },
    "line": {"en": "Line", "de": "Zeile", "fr": "Ligne", "es": "Línea", "it": "Riga", "nl": "Regel"},
    "namesInDoc": {
        "en": "Plant names in this document",
        "de": "Pflanzennamen im Dokument",
        "fr": "Noms de plantes dans ce document",
        "es": "Nombres de plantas en este documento",
        "it": "Nomi di piante in questo documento",
        "nl": "Plantennamen in dit document",
    },
}

SHORT = {
    "en": "Detects scientific plant names and shows synonyms and English common names.",
    "de": "Erkennt wissenschaftliche Pflanzennamen und zeigt Synonyme sowie englische Trivialnamen.",
    "fr": "Repère les noms scientifiques de plantes et affiche synonymes et noms communs anglais.",
    "es": "Detecta nombres científicos de plantas y muestra sinónimos y nombres comunes en inglés.",
    "it": "Riconosce i nomi scientifici delle piante e mostra sinonimi e nomi comuni inglesi.",
    "nl": "Herkent wetenschappelijke plantennamen en toont synoniemen en Engelse volksnamen.",
}

SUMMARY = {
    "en": "Click a scientific plant name to see its accepted name, family, synonyms from the Catalogue of Life, or English common names from GBIF. Detection stays on your device. No tracking.",
    "de": "Ein Klick auf einen wissenschaftlichen Pflanzennamen zeigt den akzeptierten Namen, die Familie, Synonyme aus dem Catalogue of Life oder englische Trivialnamen von GBIF. Die Erkennung bleibt auf dem Gerät. Kein Tracking.",
    "fr": "Cliquez sur un nom scientifique de plante pour voir le nom accepté, la famille, les synonymes du Catalogue of Life ou les noms communs anglais de GBIF. La détection reste sur l'appareil. Aucun suivi.",
    "es": "Haga clic en un nombre científico de planta para ver el nombre aceptado, la familia, los sinónimos del Catalogue of Life o los nombres comunes en inglés de GBIF. La detección permanece en el dispositivo. Sin seguimiento.",
    "it": "Fate clic su un nome scientifico di pianta per vedere il nome accettato, la famiglia, i sinonimi del Catalogue of Life o i nomi comuni inglesi di GBIF. Il riconoscimento resta sul dispositivo. Nessun tracciamento.",
    "nl": "Klik op een wetenschappelijke plantennaam om de geaccepteerde naam, de familie, synoniemen uit Catalogue of Life of Engelse volksnamen van GBIF te zien. Herkenning blijft op het apparaat. Geen tracking.",
}

LONG = {
    "en": """SaatPilot botanical synonyms finds scientific plant names such as Nepeta cataria, Psophocarpus tetragonolobus or Mentha × piperita and shows:

- the accepted scientific name and taxonomic status (accepted, synonym, or provisionally accepted)
- the plant family
- the known synonyms, with homotypic synonyms (same type) marked
- English common names
- links to the Catalogue of Life and GBIF records

Name detection uses a local snapshot of about 41,500 plant genera and does not upload the page. A lookup sends only the scientific name you chose to api.catalogueoflife.org and api.gbif.org. Results are cached on the device. There is no account, no analytics and no tracking.

Made by SaatPilot, an online seed shop in Bad Liebenzell, Germany: https://www.saatpilot.de

Catalogue of Life data is licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). How to cite: https://www.catalogueoflife.org/howto/cite
Catalogue of Life contact: https://www.catalogueoflife.org/howto/contact
GBIF terms: https://www.gbif.org/terms
""",
    "de": """SaatPilot botanische Synonyme findet wissenschaftliche Pflanzennamen wie Nepeta cataria, Psophocarpus tetragonolobus oder Mentha × piperita und zeigt:

- den akzeptierten wissenschaftlichen Namen und den taxonomischen Status (akzeptiert, Synonym oder vorläufig akzeptiert)
- die Pflanzenfamilie
- die bekannten Synonyme, homotypische Synonyme (gleicher Typus) gekennzeichnet
- englische Trivialnamen
- Links zu den Einträgen im Catalogue of Life und bei GBIF

Die Erkennung nutzt eine lokale Liste von etwa 41.500 Pflanzengattungen und lädt die Seite nicht hoch. Eine Abfrage sendet nur den gewählten wissenschaftlichen Namen an api.catalogueoflife.org und api.gbif.org. Ergebnisse bleiben auf dem Gerät im Cache. Kein Konto, keine Analyse, kein Tracking.

Von SaatPilot, Online-Saatgutshop in Bad Liebenzell: https://www.saatpilot.de

Catalogue-of-Life-Daten stehen unter CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Zitierhinweis: https://www.catalogueoflife.org/howto/cite
Kontakt Catalogue of Life: https://www.catalogueoflife.org/howto/contact
GBIF-Bedingungen: https://www.gbif.org/terms
""",
    "fr": """SaatPilot synonymes botaniques repère les noms scientifiques de plantes tels que Nepeta cataria, Psophocarpus tetragonolobus ou Mentha × piperita et affiche :

- le nom scientifique accepté et le statut taxonomique (accepté, synonyme ou provisoirement accepté)
- la famille
- les synonymes connus, les synonymes homotypiques (même type) étant signalés
- les noms communs anglais
- des liens vers les fiches du Catalogue of Life et de GBIF

La détection utilise une liste locale d'environ 41 500 genres de plantes et n'envoie pas la page. Une recherche ne transmet que le nom scientifique choisi à api.catalogueoflife.org et api.gbif.org. Les résultats restent en cache sur l'appareil. Pas de compte, pas d'analyse, pas de suivi.

Réalisé par SaatPilot, boutique de semences en ligne à Bad Liebenzell, en Allemagne : https://www.saatpilot.de

Les données du Catalogue of Life sont sous licence CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Comment citer : https://www.catalogueoflife.org/howto/cite
Contact du Catalogue of Life : https://www.catalogueoflife.org/howto/contact
Conditions de GBIF : https://www.gbif.org/terms
""",
    "es": """SaatPilot sinónimos botánicos encuentra nombres científicos de plantas como Nepeta cataria, Psophocarpus tetragonolobus o Mentha × piperita y muestra:

- el nombre científico aceptado y el estado taxonómico (aceptado, sinónimo o provisionalmente aceptado)
- la familia
- los sinónimos conocidos, con los sinónimos homotípicos (mismo tipo) señalados
- los nombres comunes en inglés
- enlaces a las fichas de Catalogue of Life y de GBIF

La detección usa una lista local de unos 41.500 géneros de plantas y no envía la página. Una consulta solo transmite el nombre científico elegido a api.catalogueoflife.org y api.gbif.org. Los resultados se guardan en caché en el dispositivo. Sin cuenta, sin analítica y sin seguimiento.

Hecho por SaatPilot, tienda de semillas en línea en Bad Liebenzell, Alemania: https://www.saatpilot.de

Los datos de Catalogue of Life tienen licencia CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Cómo citar: https://www.catalogueoflife.org/howto/cite
Contacto de Catalogue of Life: https://www.catalogueoflife.org/howto/contact
Condiciones de GBIF: https://www.gbif.org/terms
""",
    "it": """SaatPilot sinonimi botanici riconosce i nomi scientifici delle piante come Nepeta cataria, Psophocarpus tetragonolobus o Mentha × piperita e mostra:

- il nome scientifico accettato e lo stato tassonomico (accettato, sinonimo o provvisoriamente accettato)
- la famiglia
- i sinonimi noti, con i sinonimi omotipici (stesso tipo) indicati
- i nomi comuni inglesi
- i link alle schede di Catalogue of Life e di GBIF

Il riconoscimento usa un elenco locale di circa 41.500 generi di piante e non carica la pagina. Una ricerca invia solo il nome scientifico scelto a api.catalogueoflife.org e api.gbif.org. I risultati restano nella cache del dispositivo. Nessun account, nessuna analisi, nessun tracciamento.

Realizzato da SaatPilot, negozio di semi online a Bad Liebenzell, in Germania: https://www.saatpilot.de

I dati del Catalogue of Life sono sotto licenza CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Come citare: https://www.catalogueoflife.org/howto/cite
Contatto del Catalogue of Life: https://www.catalogueoflife.org/howto/contact
Condizioni di GBIF: https://www.gbif.org/terms
""",
    "nl": """SaatPilot botanische synoniemen vindt wetenschappelijke plantennamen zoals Nepeta cataria, Psophocarpus tetragonolobus of Mentha × piperita en toont:

- de geaccepteerde wetenschappelijke naam en de taxonomische status (geaccepteerd, synoniem of voorlopig geaccepteerd)
- de familie
- de bekende synoniemen, met homotypische synoniemen (hetzelfde type) gemarkeerd
- Engelse volksnamen
- links naar de records van Catalogue of Life en GBIF

De herkenning gebruikt een lokale lijst van ongeveer 41.500 plantengeslachten en uploadt de pagina niet. Een zoekopdracht stuurt alleen de gekozen wetenschappelijke naam naar api.catalogueoflife.org en api.gbif.org. Resultaten blijven in de cache op het apparaat. Geen account, geen analyse, geen tracking.

Gemaakt door SaatPilot, online zaadwinkel in Bad Liebenzell, Duitsland: https://www.saatpilot.de

Gegevens van Catalogue of Life vallen onder CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Citeren: https://www.catalogueoflife.org/howto/cite
Contact Catalogue of Life: https://www.catalogueoflife.org/howto/contact
Voorwaarden van GBIF: https://www.gbif.org/terms
""",
}

LANG_NAMES = {
    "en": "English",
    "de": "Deutsch",
    "fr": "Français",
    "es": "Español",
    "it": "Italiano",
    "nl": "Nederlands",
}


def cms_text(msgid: str, lang: str) -> str:
    if lang == "en":
        return msgid
    return CMS[msgid][lang]


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def messages_json(lang: str) -> str:
    payload = {}
    for key, table in EXT.items():
        message = table[lang].replace("{count}", "$COUNT$")
        entry = {"message": message, "description": key}
        if "{count}" in table["en"] or "$COUNT$" in message:
            entry["placeholders"] = {"count": {"content": "$1", "example": "12"}}
        payload[key] = entry
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def i18n_js() -> str:
    tables = {lang: {key: table[lang] for key, table in EXT.items()} for lang in LANGS}
    body = json.dumps(tables, ensure_ascii=False, indent=2)
    return f"""(function (root, factory) {{
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  root.SaatPilotI18n = api;
}})(typeof globalThis !== "undefined" ? globalThis : this, function () {{
  const MESSAGES = {body};
  const LOCALES = {json.dumps(list(LANGS))};

  function localeCode(value) {{
    return String(value || "en").toLowerCase().replace("_", "-").split("-")[0];
  }}

  function extensionI18n() {{
    const ext = globalThis.browser || globalThis.chrome;
    return ext && ext.i18n ? ext.i18n : null;
  }}

  function applyVars(value, vars) {{
    if (!vars) return value;
    for (const [name, replacement] of Object.entries(vars)) {{
      value = value.replaceAll("{{" + name + "}}", String(replacement));
    }}
    return value;
  }}

  function t(language, key, vars) {{
    const lang = MESSAGES[language] ? language : "en";
    const api = extensionI18n();
    const ui = api && typeof api.getUILanguage === "function" ? localeCode(api.getUILanguage()) : "";
    if (api && typeof api.getMessage === "function" && lang === ui) {{
      const substitutions = vars && Object.prototype.hasOwnProperty.call(vars, "count") ? [String(vars.count)] : undefined;
      const fromApi = substitutions ? api.getMessage(key, substitutions) : api.getMessage(key);
      if (fromApi) return fromApi;
    }}
    const table = MESSAGES[lang] || MESSAGES.en;
    return applyVars(table[key] || MESSAGES.en[key] || key, vars);
  }}

  function statusText(language, status) {{
    const normalized = String(status || "").toLowerCase();
    if (normalized === "accepted") return t(language, "statusAccepted");
    if (normalized === "provisionally accepted") return t(language, "statusProvisional");
    if (normalized.includes("ambiguous")) return t(language, "statusAmbiguous");
    return t(language, "statusSynonym");
  }}

  return {{ t, statusText, MESSAGES, LOCALES }};
}});
"""


def py_labels() -> str:
    lines = ["LABELS = {"]
    for lang in LANGS:
        parts = ", ".join(f'"{key}": {json.dumps(FMT[key][lang], ensure_ascii=False)}' for key in FMT)
        if lang == "en":
            # Keep the homepage suffix used by the Python formatter.
            lines.append(f'    "{lang}": {{')
            for key in FMT:
                value = FMT[key][lang]
                if key == "by":
                    lines.append(f'        "{key}": {json.dumps(value, ensure_ascii=False)} + " - " + HOMEPAGE,')
                else:
                    lines.append(f'        "{key}": {json.dumps(value, ensure_ascii=False)},')
            lines.append("    },")
        else:
            lines.append(f'    "{lang}": {{')
            for key in FMT:
                value = FMT[key][lang]
                if key == "by":
                    lines.append(f'        "{key}": {json.dumps(value, ensure_ascii=False)} + " - " + HOMEPAGE,')
                else:
                    lines.append(f'        "{key}": {json.dumps(value, ensure_ascii=False)},')
            lines.append("    },")
    lines.append("}")
    return "\n".join(lines)


def replace_block(path: Path, start: str, end: str, replacement: str) -> None:
    text = path.read_text(encoding="utf-8")
    begin = text.index(start)
    finish = text.index(end, begin)
    path.write_text(text[:begin] + replacement + text[finish:], encoding="utf-8")


def js_labels() -> str:
    lines = ["const LABELS = {"]
    for lang in LANGS:
        lines.append(f"  {lang}: {{")
        for key in FMT:
            value = FMT[key][lang]
            if key == "by":
                lines.append(f"    {key}: {json.dumps(value, ensure_ascii=False)} + \" - \" + HOMEPAGE,")
            else:
                lines.append(f"    {key}: {json.dumps(value, ensure_ascii=False)},")
        lines.append("  },")
    lines.append("};")
    return "\n".join(lines)


def php_labels() -> str:
    lines = ["    public const LABELS = ["]
    for lang in LANGS:
        lines.append(f"        '{lang}' => [")
        for key in FMT:
            value = FMT[key][lang].replace("'", "\\'")
            lines.append(f"            '{key}' => '{value}',")
        lines.append("        ],")
    lines.append("    ];")
    return "\n".join(lines)


def po_escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")


def write_po(path: Path, lang: str, pairs: dict[str, str], plural: str) -> None:
    locale = {"de": "de_DE", "fr": "fr_FR", "es": "es_ES", "it": "it_IT", "nl": "nl_NL", "en": "en_US"}[lang]
    header = (
        'msgid ""\n'
        'msgstr ""\n'
        '"Project-Id-Version: SaatPilot botanical synonyms 1.1.0\\n"\n'
        f'"Language: {locale}\\n"\n'
        '"MIME-Version: 1.0\\n"\n'
        '"Content-Type: text/plain; charset=UTF-8\\n"\n'
        '"Content-Transfer-Encoding: 8bit\\n"\n'
        f'"Plural-Forms: {plural}\\n"\n'
        "\n"
    )
    chunks = [header]
    for msgid, msgstr in pairs.items():
        if msgid == "":
            continue
        chunks.append(f'msgid "{po_escape(msgid)}"\nmsgstr "{po_escape(msgstr)}"\n\n')
    write(path, "".join(chunks))


def write_mo(path: Path, pairs: dict[str, str]) -> None:
    items = [("", "Content-Type: text/plain; charset=UTF-8\n")]
    items.extend(sorted((key, value) for key, value in pairs.items() if key))

    def enc(value: str) -> bytes:
        return value.encode("utf-8") + b"\0"

    originals = [enc(key) for key, _value in items]
    translations = [enc(value) for _key, value in items]
    count = len(items)
    header_len = 28
    orig_table = header_len
    trans_table = orig_table + 8 * count
    data_start = trans_table + 8 * count
    data = bytearray()
    orig_entries = []
    for blob in originals:
        orig_entries.append((len(blob) - 1, data_start + len(data)))
        data += blob
    trans_entries = []
    for blob in translations:
        trans_entries.append((len(blob) - 1, data_start + len(data)))
        data += blob
    out = bytearray()
    out += struct.pack("<7I", 0x950412DE, 0, count, orig_table, trans_table, 0, 0)
    for length, offset in orig_entries:
        out += struct.pack("<II", length, offset)
    for length, offset in trans_entries:
        out += struct.pack("<II", length, offset)
    out += data
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(bytes(out))


PLURALS = {
    "de": "nplurals=2; plural=(n != 1);",
    "fr": "nplurals=2; plural=(n > 1);",
    "es": "nplurals=2; plural=(n != 1);",
    "it": "nplurals=2; plural=(n != 1);",
    "nl": "nplurals=2; plural=(n != 1);",
    "en": "nplurals=2; plural=(n != 1);",
}

WP_LOCALES = {"de": "de_DE", "fr": "fr_FR", "es": "es_ES", "it": "it_IT", "nl": "nl_NL"}


def xlf(lang: str | None) -> str:
    units = []
    for unit_id, source in TYPO3_IDS:
        target = cms_text(source, lang) if lang else None
        if target is None:
            units.append(f'            <trans-unit id="{unit_id}"><source>{xml_escape(source)}</source></trans-unit>')
        else:
            units.append(
                f'            <trans-unit id="{unit_id}"><source>{xml_escape(source)}</source>'
                f"<target>{xml_escape(target)}</target></trans-unit>"
            )
    if lang:
        file_attrs = f'source-language="en" target-language="{lang}" datatype="plaintext" original="locallang.xlf" product-name="saatpilot_synonyms"'
    else:
        file_attrs = 'source-language="en" datatype="plaintext" original="locallang.xlf" product-name="saatpilot_synonyms"'
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<xliff version="1.2" xmlns="urn:oasis:names:tc:xliff:document:1.2">\n'
        f"    <file {file_attrs}>\n"
        "        <body>\n"
        + "\n".join(units)
        + "\n        </body>\n    </file>\n</xliff>\n"
    )


def xml_escape(value: str) -> str:
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def ini_file(lang: str) -> str:
    lines = []
    for key, english in JOOMLA_KEYS.items():
        if key == "MOD_SAATPILOT_SYNONYMS_XML_DESCRIPTION":
            value = JOOMLA_LONG[lang]
        elif key == "MOD_SAATPILOT_SYNONYMS":
            value = EXT["extName"][lang].replace("SaatPilot ", "") 
            # Keep the established "Botanical Synonyms (SaatPilot)" pattern.
            names = {
                "en": "Botanical Synonyms (SaatPilot)",
                "de": "Botanische Synonyme (SaatPilot)",
                "fr": "Synonymes botaniques (SaatPilot)",
                "es": "Sinónimos botánicos (SaatPilot)",
                "it": "Sinonimi botanici (SaatPilot)",
                "nl": "Botanische synoniemen (SaatPilot)",
            }
            value = names[lang]
        else:
            value = english if lang == "en" else cms_text(english, lang)
        value = value.replace('"', '\\"')
        lines.append(f'{key}="{value}"')
    return "\n".join(lines) + "\n"


def qgis_i18n_py() -> str:
    return (
        '"""UI strings for the QGIS plugin. English is the fallback.\n\n'
        "Qt .ts/.qm tooling is not required: the dialog reads this catalog and the\n"
        "active QLocale. The brand name SaatPilot is not translated.\n"
        '"""\n\n'
        "LANGS = ('en', 'de', 'fr', 'es', 'it', 'nl')\n\n"
        f"STRINGS = {json.dumps(QGIS, ensure_ascii=False, indent=4)}\n\n"
        "def ui_language():\n"
        "    try:\n"
        "        from qgis.PyQt.QtCore import QLocale\n"
        "        code = str(QLocale().name()).replace('-', '_').split('_')[0].lower()\n"
        "    except Exception:  # noqa: BLE001\n"
        "        code = 'en'\n"
        "    return code if code in LANGS else 'en'\n\n"
        "def tr(key, lang=None):\n"
        "    code = lang or ui_language()\n"
        "    table = STRINGS[key]\n"
        "    return table.get(code) or table['en']\n"
    )


def vscode_i18n_js() -> str:
    return (
        "/** UI copy for the VS Code extension. English is the fallback. */\n"
        f"export const LANGS = {json.dumps(list(LANGS))};\n"
        f"export const UI = {json.dumps(VS_UI, ensure_ascii=False, indent=2)};\n\n"
        "export function normalizeLang(value, fallbackUi) {\n"
        "  const raw = value && value !== 'auto' ? value : fallbackUi;\n"
        "  const code = String(raw || 'en').toLowerCase().replace('_', '-').split('-')[0];\n"
        "  return LANGS.includes(code) ? code : 'en';\n"
        "}\n\n"
        "export function uiText(lang) {\n"
        "  const code = LANGS.includes(lang) ? lang : 'en';\n"
        "  const out = {};\n"
        "  for (const key of Object.keys(UI)) out[key] = UI[key][code] || UI[key].en;\n"
        "  return out;\n"
        "}\n"
    )


def nls(lang: str) -> dict:
    display = {
        "en": "SaatPilot Botanical Synonyms",
        "de": "SaatPilot Botanische Synonyme",
        "fr": "SaatPilot synonymes botaniques",
        "es": "SaatPilot sinónimos botánicos",
        "it": "SaatPilot sinonimi botanici",
        "nl": "SaatPilot botanische synoniemen",
    }
    description = {
        "en": "Look up and replace botanical synonyms, accepted names and English common names of scientific plant names (Catalogue of Life, GBIF) right in the editor.",
        "de": "Botanische Synonyme, akzeptierte Namen und englische Trivialnamen wissenschaftlicher Pflanzennamen (Catalogue of Life, GBIF) direkt im Editor nachschlagen und ersetzen.",
        "fr": "Rechercher et remplacer les synonymes botaniques, les noms acceptés et les noms communs anglais des noms scientifiques (Catalogue of Life, GBIF) dans l'éditeur.",
        "es": "Consultar y sustituir sinónimos botánicos, nombres aceptados y nombres comunes en inglés de nombres científicos (Catalogue of Life, GBIF) en el editor.",
        "it": "Cercare e sostituire sinonimi botanici, nomi accettati e nomi comuni inglesi dei nomi scientifici (Catalogue of Life, GBIF) nell'editor.",
        "nl": "Botanische synoniemen, geaccepteerde namen en Engelse volksnamen van wetenschappelijke plantennamen (Catalogue of Life, GBIF) opzoeken en vervangen in de editor.",
    }
    commands = {
        "cmd.lookup": {
            "en": "Look up botanical synonyms",
            "de": "Botanische Synonyme nachschlagen",
            "fr": "Rechercher les synonymes botaniques",
            "es": "Consultar sinónimos botánicos",
            "it": "Cerca sinonimi botanici",
            "nl": "Botanische synoniemen opzoeken",
        },
        "cmd.replace": {
            "en": "Replace plant name with accepted name",
            "de": "Pflanzennamen durch den akzeptierten Namen ersetzen",
            "fr": "Remplacer le nom de plante par le nom accepté",
            "es": "Sustituir el nombre de planta por el nombre aceptado",
            "it": "Sostituisci il nome di pianta con il nome accettato",
            "nl": "Plantnaam vervangen door de geaccepteerde naam",
        },
        "cmd.list": {
            "en": "List plant names in this document",
            "de": "Pflanzennamen in diesem Dokument auflisten",
            "fr": "Lister les noms de plantes de ce document",
            "es": "Listar los nombres de plantas de este documento",
            "it": "Elenca i nomi di piante in questo documento",
            "nl": "Plantennamen in dit document weergeven",
        },
        "cmd.report": {
            "en": "Show synonym report for plant name",
            "de": "Synonymbericht zum Pflanzennamen anzeigen",
            "fr": "Afficher le rapport de synonymes d'un nom de plante",
            "es": "Mostrar el informe de sinónimos de un nombre de planta",
            "it": "Mostra il rapporto dei sinonimi di un nome di pianta",
            "nl": "Synoniemenrapport van een plantennaam tonen",
        },
        "cmd.website": {
            "en": "Open the SaatPilot website",
            "de": "SaatPilot-Website öffnen",
            "fr": "Ouvrir le site de SaatPilot",
            "es": "Abrir el sitio de SaatPilot",
            "it": "Apri il sito di SaatPilot",
            "nl": "SaatPilot-website openen",
        },
    }
    config_title = {
        "en": "SaatPilot Botanical Synonyms",
        "de": "SaatPilot Botanische Synonyme",
        "fr": "SaatPilot synonymes botaniques",
        "es": "SaatPilot sinónimos botánicos",
        "it": "SaatPilot sinonimi botanici",
        "nl": "SaatPilot botanische synoniemen",
    }
    language_desc = {
        "en": "Language of labels and messages. Automatic follows the editor display language and falls back to English.",
        "de": "Sprache der Beschriftungen und Meldungen. Automatisch folgt der Anzeigesprache des Editors und fällt sonst auf Englisch zurück.",
        "fr": "Langue des libellés et des messages. Automatique suit la langue de l'éditeur, sinon l'anglais.",
        "es": "Idioma de las etiquetas y los mensajes. Automático sigue el idioma del editor y, si no está disponible, el inglés.",
        "it": "Lingua di etichette e messaggi. Automatico segue la lingua dell'editor, altrimenti l'inglese.",
        "nl": "Taal van labels en berichten. Automatisch volgt de weergavetaal van de editor, anders Engels.",
    }
    author_desc = {
        "en": 'Include the author citation (e.g. "L.") when replacing a plant name.',
        "de": "Die Autorenangabe (z. B. „L.“) beim Ersetzen eines Pflanzennamens mit übernehmen.",
        "fr": "Inclure la citation d'auteur (p. ex. « L. ») lors du remplacement d'un nom de plante.",
        "es": "Incluir la cita de autor (p. ej. «L.») al sustituir un nombre de planta.",
        "it": "Includere la citazione dell'autore (es. «L.») quando si sostituisce un nome di pianta.",
        "nl": "De auteurscitatie (bijv. „L.”) meenemen bij het vervangen van een plantennaam.",
    }
    payload = {
        "displayName": display[lang],
        "description": description[lang],
        "config.title": config_title[lang],
        "config.language": language_desc[lang],
        "config.author": author_desc[lang],
    }
    for key, table in commands.items():
        payload[key] = table[lang]
    return payload


def store_listing(lang: str) -> str:
    others = ", ".join(f"[{LANG_NAMES[code]}]({code}.md)" for code in LANGS if code != lang)
    return f"""# Store listings ({LANG_NAMES[lang]})

Paste these texts into each store dashboard. English is the default listing. Other languages: {others}.

Keep the brand name **SaatPilot** untranslated. The website is always [https://www.saatpilot.de](https://www.saatpilot.de).

Catalogue of Life: cite [https://www.catalogueoflife.org/howto/cite](https://www.catalogueoflife.org/howto/cite) (CC BY 4.0, [https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/)). Contact: [https://www.catalogueoflife.org/howto/contact](https://www.catalogueoflife.org/howto/contact).

## Short description

Use this where the limit is about 132 characters (Chrome Web Store, Edge, Opera). {len(SHORT[lang])} characters.

{SHORT[lang]}

## Summary

Use this for Firefox, Thunderbird and other stores that allow a longer summary. {len(SUMMARY[lang])} characters.

{SUMMARY[lang]}

## Long description

Use this for the full listing on Chrome, Edge, Opera, Firefox AMO, Thunderbird, the WordPress plugin directory, Joomla Extensions Directory, Drupal.org, QGIS plugins, LibreOffice extensions, the VS Code Marketplace, npm, PyPI, Packagist, the TYPO3 Extension Repository, Greasy Fork, and the Obsidian community directory.

{LONG[lang]}
### Where to paste it

| Store | Field |
| --- | --- |
| Chrome Web Store | Short description + detailed description. Name: {EXT['extName'][lang]} |
| Microsoft Edge Add-ons | Same package and the same texts as Chrome. |
| Opera add-ons | Same Chromium package and the same texts as Chrome. |
| Firefox AMO | Summary + description. Add-on id `botanical-synonyms@saatpilot.de`. |
| addons.thunderbird.net | Summary + description. English (`en`) is the default locale. |
| WordPress.org | Plugin name and description. The readme.txt in the zip is the English source; paste this long text into a translated readme or the translation UI. |
| Joomla Extensions Directory | Extension name and description. |
| Drupal.org | Project description. |
| QGIS plugin repository | `description` and `about` in metadata.txt stay English because the repository shows one metadata language. Paste this text if the repository form offers a translation. The plugin dialog itself follows the QGIS locale. |
| LibreOffice extensions | Localized description files are already inside the `.oxt`. |
| Visual Studio Marketplace | `package.nls.*.json` supplies the manifest strings. Paste the long text into the marketplace listing. |
| npm | Package description stays the English `package.json` description. Paste the long text into the listing notes if you publish a translated readme. |
| PyPI | English `pyproject.toml` description. Paste the long text as the project description if the form allows one language; the README is English. |
| Packagist | Composer description is English. This long text is the directory blurb. |
| TYPO3 Extension Repository | English `ext_emconf.php` description, plus this text for a translated listing. |
| Greasy Fork | The userscript header carries `@description` and `@description:de`, `:fr`, `:es`, `:it`, `:nl`. Paste the long text into the additional info. |
| Obsidian community plugins | Manifest `description` is English. Paste this long text into the plugin README for readers of this language. |

## Name

{EXT['extName'][lang]}
"""


def libreoffice_description(lang: str) -> str:
    intros = {
        "en": "Select a scientific plant name (e.g. Nepeta cataria) in Writer, Calc or Impress and choose Tools > Botanical Synonyms (SaatPilot). A dialog shows the accepted name, taxonomic status, family, all known synonyms (Catalogue of Life) and English common names (GBIF). In Writer you can also just place the cursor on a name.",
        "de": "Markieren Sie einen wissenschaftlichen Pflanzennamen (z. B. Nepeta cataria) in Writer, Calc oder Impress und wählen Sie Extras > Botanische Synonyme (SaatPilot). Ein Dialog zeigt den akzeptierten Namen, den taxonomischen Status, die Familie, alle bekannten Synonyme (Catalogue of Life) und die englischen Trivialnamen (GBIF). In Writer genügt es, den Cursor auf einen Namen zu setzen.",
        "fr": "Sélectionnez un nom scientifique de plante (p. ex. Nepeta cataria) dans Writer, Calc ou Impress, puis choisissez Outils > Synonymes botaniques (SaatPilot). Une boîte de dialogue affiche le nom accepté, le statut taxonomique, la famille, tous les synonymes connus (Catalogue of Life) et les noms communs anglais (GBIF). Dans Writer, placer le curseur sur le nom suffit.",
        "es": "Seleccione un nombre científico de planta (p. ej. Nepeta cataria) en Writer, Calc o Impress y elija Herramientas > Sinónimos botánicos (SaatPilot). Un cuadro de diálogo muestra el nombre aceptado, el estado taxonómico, la familia, todos los sinónimos conocidos (Catalogue of Life) y los nombres comunes en inglés (GBIF). En Writer también basta con colocar el cursor sobre el nombre.",
        "it": "Selezionate un nome scientifico di pianta (es. Nepeta cataria) in Writer, Calc o Impress e scegliete Strumenti > Sinonimi botanici (SaatPilot). Una finestra mostra il nome accettato, lo stato tassonomico, la famiglia, tutti i sinonimi noti (Catalogue of Life) e i nomi comuni inglesi (GBIF). In Writer basta anche posizionare il cursore sul nome.",
        "nl": "Selecteer een wetenschappelijke plantennaam (bijv. Nepeta cataria) in Writer, Calc of Impress en kies Extra > Botanische synoniemen (SaatPilot). Een dialoog toont de geaccepteerde naam, de taxonomische status, de familie, alle bekende synoniemen (Catalogue of Life) en de Engelse volksnamen (GBIF). In Writer volstaat het ook de cursor op een naam te zetten.",
    }
    privacy = {
        "en": "Only the selected name is sent to the public APIs api.catalogueoflife.org and api.gbif.org. No tracking.",
        "de": "Nur der ausgewählte Name wird an die öffentlichen APIs api.catalogueoflife.org und api.gbif.org gesendet. Kein Tracking.",
        "fr": "Seul le nom sélectionné est envoyé aux API publiques api.catalogueoflife.org et api.gbif.org. Aucun suivi.",
        "es": "Solo el nombre seleccionado se envía a las API públicas api.catalogueoflife.org y api.gbif.org. Sin seguimiento.",
        "it": "Solo il nome selezionato viene inviato alle API pubbliche api.catalogueoflife.org e api.gbif.org. Nessun tracciamento.",
        "nl": "Alleen de geselecteerde naam wordt naar de openbare API's api.catalogueoflife.org en api.gbif.org gestuurd. Geen tracking.",
    }
    credit = {
        "en": "Made by SaatPilot, online seed shop from Germany: https://www.saatpilot.de - Source: https://github.com/saatpilot/botanical-synonyms",
        "de": "Von SaatPilot, Online-Saatgutshop aus Deutschland: https://www.saatpilot.de - Quellcode: https://github.com/saatpilot/botanical-synonyms",
        "fr": "Réalisé par SaatPilot, boutique de semences en ligne en Allemagne : https://www.saatpilot.de - Source : https://github.com/saatpilot/botanical-synonyms",
        "es": "Hecho por SaatPilot, tienda de semillas en línea de Alemania: https://www.saatpilot.de - Código: https://github.com/saatpilot/botanical-synonyms",
        "it": "Realizzato da SaatPilot, negozio di semi online dalla Germania: https://www.saatpilot.de - Codice: https://github.com/saatpilot/botanical-synonyms",
        "nl": "Gemaakt door SaatPilot, online zaadwinkel uit Duitsland: https://www.saatpilot.de - Bron: https://github.com/saatpilot/botanical-synonyms",
    }
    cite = "Catalogue of Life: https://www.catalogueoflife.org/howto/cite (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/). Contact: https://www.catalogueoflife.org/howto/contact"
    return f"{intros[lang]}\n{privacy[lang]}\n{credit[lang]}\n{cite}\n"


def sync_bundles() -> None:
    settings = (ROOT / "extension/settings.js").read_text(encoding="utf-8")
    i18n = (ROOT / "extension/i18n.js").read_text(encoding="utf-8")
    api = (ROOT / "extension/api.js").read_text(encoding="utf-8")
    detect = (ROOT / "extension/detect.js").read_text(encoding="utf-8")
    (ROOT / "wordpress/assets/js/core.js").write_text(settings + i18n + api + detect, encoding="utf-8")
    user_path = ROOT / "userscript/saatpilot-botanical-synonyms.user.js"
    lines = user_path.read_text(encoding="utf-8").splitlines(keepends=True)
    markers = {}
    for index, line in enumerate(lines):
        if line.startswith("/* ====="):
            markers[index] = line
    indexes = sorted(markers)
    def section(title_prefix: str) -> tuple[int, int]:
        start = next(i for i in indexes if title_prefix in lines[i])
        later = [i for i in indexes if i > start]
        end = later[0]
        return start, end
    def splice(start: int, end: int, header: str, body: str) -> None:
        nonlocal lines
        lines = lines[: start + 1] + [body if body.endswith("\n") else body + "\n", "\n"] + lines[end:]
    # Replace from the bottom so indexes stay valid.
    start, end = section("i18n.js")
    lines = lines[: start + 1] + [i18n if i18n.endswith("\n") else i18n + "\n", "\n"] + lines[end:]
    start, end = section("settings.js")
    lines = lines[: start + 1] + [settings if settings.endswith("\n") else settings + "\n", "\n"] + lines[end:]
    user_path.write_text("".join(lines), encoding="utf-8")


def replace_links() -> None:
    old_terms = "https://www.catalogueoflife.org/howto/cite"
    new_terms = "https://www.catalogueoflife.org/howto/cite"
    old_privacy = "https://www.catalogueoflife.org/howto/contact"
    new_privacy = "https://www.catalogueoflife.org/howto/contact"
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in {".git", "node_modules", "dist", "release"} for part in path.parts):
            continue
        if path.suffix.lower() not in {".md", ".txt", ".html", ".xml", ".php", ".py", ".js", ".mjs", ".json", ".yml", ".ini", ".user.js"} and path.name != "saatpilot-botanical-synonyms.user.js":
            continue
        if path.stat().st_size > 2_000_000:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        updated = text.replace(old_terms, new_terms).replace(old_privacy, new_privacy)
        updated = updated.replace("https://www.saatpilot.de", "https://www.saatpilot.de")
        if updated != text:
            path.write_text(updated, encoding="utf-8")


def main() -> None:
    for lang in LANGS:
        write(ROOT / f"extension/_locales/{lang}/messages.json", messages_json(lang))
    write(ROOT / "extension/i18n.js", i18n_js())
    py = py_labels()
    for path in (
        ROOT / "python/src/saatpilot_botanical_synonyms/format.py",
        ROOT / "qgis/botanical/format.py",
        ROOT / "libreoffice/pythonpath/saatpilot_botanical_synonyms/format.py",
    ):
        replace_block(path, "LABELS = {", "\n\n\ndef format_record", py + "\n")
    js = js_labels()
    for path in (ROOT / "npm/src/format.js", ROOT / "vscode/src/format.js"):
        replace_block(path, "const LABELS = {", "\n\n/**\n * Render a lookup record", js + "\n")
    replace_block(ROOT / "php/src/Formatter.php", "    public const LABELS = [", "\n\n    /**\n     * Plain text.", php_labels() + "\n")
    wp_pairs_source = {
        "Botanical Synonyms": True,
        "Settings": True,
        "Synonyms": True,
        "English common names": True,
        "Both": True,
        "Automatic (site language)": True,
        "German": True,
        "English": True,
        "French": True,
        "Spanish": True,
        "Italian": True,
        "Dutch": True,
        "Automatic markup": True,
        "Detect scientific plant names on single posts and pages": True,
        "Content area (CSS selector)": True,
        "The first element matching this selector is scanned for plant names.": True,
        "Popover shows": True,
        "Popover language": True,
        "Credit link": True,
        'Show a small "SaatPilot" credit link in the popover (off by default)': True,
        "Shortcode:": True,
        "When a visitor clicks a plant name, only that name is sent from the visitor's browser to api.catalogueoflife.org and api.gbif.org. See the plugin readme for details.": True,
    }
    for lang, locale in WP_LOCALES.items():
        pairs = {msgid: cms_text(msgid, lang) for msgid in wp_pairs_source}
        po = ROOT / f"wordpress/languages/saatpilot-botanical-synonyms-{locale}.po"
        write_po(po, lang, pairs, PLURALS[lang])
        write_mo(po.with_suffix(".mo"), pairs)
    pot_pairs = {msgid: "" for msgid in wp_pairs_source}
    write_po(ROOT / "wordpress/languages/saatpilot-botanical-synonyms.pot", "en", {k: "" for k in pot_pairs}, PLURALS["en"])
    # Python gettext catalogs mirror the formatter labels (msgid is the English label).
    py_msgids = [FMT[key]["en"] for key in FMT]
    write_po(ROOT / "python/locales/saatpilot-botanical-synonyms.pot", "en", {msgid: "" for msgid in py_msgids}, PLURALS["en"])
    for lang in ("de", "fr", "es", "it", "nl"):
        pairs = {FMT[key]["en"]: FMT[key][lang] for key in FMT}
        po = ROOT / f"python/locales/{lang}/LC_MESSAGES/saatpilot-botanical-synonyms.po"
        write_po(po, lang, pairs, PLURALS[lang])
        write_mo(po.with_suffix(".mo"), pairs)
    drupal_msgids = [
        "Scientific plant name",
        "e.g. Nepeta cataria",
        "Look up",
        "Fixed plant name (optional)",
        "If set, the block shows this plant name directly instead of a search form.",
        "What to show",
        "Synonyms and English common names",
        "Synonyms only",
        "English common names only",
        "Language of the result labels",
        "Automatic (interface language)",
        "English",
        "German",
        "French",
        "Spanish",
        "Italian",
        "Dutch",
        "Maximum number of synonyms",
        "0 shows all synonyms.",
        "Botanical synonyms lookup (SaatPilot)",
        "SaatPilot",
        "The lookup failed because Catalogue of Life and GBIF could not be reached. Please try again later.",
        "Please enter a scientific plant name with at least 5 characters.",
        "Fixed plant name",
        "Botanical synonyms lookup block",
    ]
    for lang in ("de", "fr", "es", "it", "nl"):
        pairs = {msgid: cms_text(msgid, lang) for msgid in drupal_msgids}
        po = ROOT / f"drupal/saatpilot_synonyms/translations/saatpilot_synonyms.{lang}.po"
        write_po(po, lang, pairs, PLURALS[lang])
    write(ROOT / "typo3/saatpilot_synonyms/Resources/Private/Language/locallang.xlf", xlf(None))
    for lang in ("de", "fr", "es", "it", "nl"):
        write(ROOT / f"typo3/saatpilot_synonyms/Resources/Private/Language/{lang}.locallang.xlf", xlf(lang))
    joomla_locales = {"en": "en-GB", "de": "de-DE", "fr": "fr-FR", "es": "es-ES", "it": "it-IT", "nl": "nl-NL"}
    for lang, folder in joomla_locales.items():
        text = ini_file(lang)
        base = ROOT / f"joomla/mod_saatpilot_synonyms/language/{folder}"
        write(base / "mod_saatpilot_synonyms.ini", text)
        write(base / "mod_saatpilot_synonyms.sys.ini", text)
    write(ROOT / "qgis/i18n.py", qgis_i18n_py())
    write(ROOT / "vscode/src/i18n.js", vscode_i18n_js())
    for lang in LANGS:
        name = "package.nls.json" if lang == "en" else f"package.nls.{lang}.json"
        write(ROOT / "vscode" / name, json.dumps(nls(lang), ensure_ascii=False, indent=2) + "\n")
    listing_dir = ROOT / "docs/store-listings"
    for lang in LANGS:
        write(listing_dir / f"{lang}.md", store_listing(lang))
    for lang in LANGS:
        write(ROOT / f"libreoffice/description/description_{lang}.txt", libreoffice_description(lang))
    sync_bundles()
    replace_links()
    print("i18n files written")


if __name__ == "__main__":
    main()
