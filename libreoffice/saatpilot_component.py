# SaatPilot Botanical Synonyms for LibreOffice (UNO component, Python)
# Made by SaatPilot, online seed shop from Germany: https://www.saatpilot.de
# Source (MIT): https://github.com/saatpilot/botanical-synonyms
#
# Select a scientific plant name in Writer, Calc, Impress or Draw (in Writer the
# cursor inside the name is enough) and choose Tools > Botanical Synonyms (SaatPilot).
# Only the selected name is sent to api.catalogueoflife.org and api.gbif.org.

import uno
import unohelper
from com.sun.star.task import XJobExecutor
from com.sun.star.awt.MessageBoxType import INFOBOX, ERRORBOX
from com.sun.star.awt.MessageBoxButtons import BUTTONS_OK

from saatpilot_botanical_synonyms.api import LookupError_, lookup_taxon
from saatpilot_botanical_synonyms.detect import find_plant_names
from saatpilot_botanical_synonyms.format import format_record

IMPLEMENTATION_NAME = "de.saatpilot.BotanicalSynonyms"
TITLE = "Botanical Synonyms - SaatPilot (www.saatpilot.de)"


UI_LANGS = ("en", "de", "fr", "es", "it", "nl")
UI_TEXT = {
    "needName": {
        "en": "Please select a scientific plant name first, e.g. Nepeta cataria.",
        "de": "Bitte zuerst einen wissenschaftlichen Pflanzennamen markieren, z. B. Nepeta cataria.",
        "fr": "Veuillez d'abord sélectionner un nom scientifique de plante, p. ex. Nepeta cataria.",
        "es": "Seleccione primero un nombre científico de planta, p. ej. Nepeta cataria.",
        "it": "Selezionare prima un nome scientifico di pianta, es. Nepeta cataria.",
        "nl": "Selecteer eerst een wetenschappelijke plantennaam, bijv. Nepeta cataria.",
    },
    "network": {
        "en": "Catalogue of Life and GBIF are not reachable right now. Please try again later.",
        "de": "Catalogue of Life und GBIF sind gerade nicht erreichbar. Bitte später erneut versuchen.",
        "fr": "Le Catalogue of Life et GBIF sont injoignables pour le moment. Veuillez réessayer plus tard.",
        "es": "Catalogue of Life y GBIF no están disponibles ahora. Inténtelo más tarde.",
        "it": "Catalogue of Life e GBIF non sono raggiungibili in questo momento. Riprova più tardi.",
        "nl": "Catalogue of Life en GBIF zijn nu niet bereikbaar. Probeer het later opnieuw.",
    },
}


def ui_text(lang, key):
    table = UI_TEXT[key]
    return table.get(lang) or table["en"]


def ui_language(ctx):
    try:
        provider = ctx.ServiceManager.createInstanceWithContext("com.sun.star.configuration.ConfigurationProvider", ctx)
        node = uno.createUnoStruct("com.sun.star.beans.PropertyValue")
        node.Name = "nodepath"
        node.Value = "/org.openoffice.Setup/L10N"
        access = provider.createInstanceWithArguments("com.sun.star.configuration.ConfigurationAccess", (node,))
        locale = (access.getByName("ooLocale") or "").lower().replace("_", "-")
        code = locale.split("-")[0]
        return code if code in UI_LANGS else "en"
    except Exception:  # noqa: BLE001
        return "en"


def selected_name(doc):
    """Return the selected plant name, or the plant name around the cursor in Writer."""
    selection = doc.getCurrentController().getSelection()
    text = ""
    try:
        if selection.supportsService("com.sun.star.text.TextRanges") and selection.getCount() > 0:
            rng = selection.getByIndex(0)
            text = rng.getString()
            if not text.strip():
                para = rng.getText().createTextCursorByRange(rng)
                para.gotoStartOfParagraph(False)
                para.gotoEndOfParagraph(True)
                before = rng.getText().createTextCursorByRange(rng)
                before.gotoStartOfParagraph(True)
                column = len(before.getString())
                for hit in find_plant_names(para.getString()):
                    if hit["start"] <= column <= hit["end"]:
                        return hit["lookupName"]
        elif hasattr(selection, "getString"):
            text = selection.getString()
    except Exception:  # noqa: BLE001
        text = ""
    text = " ".join(text.split())
    hits = find_plant_names(text)
    return hits[0]["lookupName"] if hits else text


def build_message(name, lang="en", fetch=None):
    """Lookup + formatting, separated from the UI so it can be tested."""
    if not name:
        return ERRORBOX, ui_text(lang, "needName")
    try:
        record = lookup_taxon(name, fetch) if fetch else lookup_taxon(name)
    except LookupError_:
        return ERRORBOX, ui_text(lang, "network")
    return INFOBOX, format_record(record, "both", lang, limit=40)


class BotanicalSynonyms(unohelper.Base, XJobExecutor):
    def __init__(self, ctx):
        self.ctx = ctx
        self.last_message = None

    def trigger(self, args):
        desktop = self.ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", self.ctx)
        doc = desktop.getCurrentComponent()
        if doc is None:
            return
        lang = ui_language(self.ctx)
        kind, message = build_message(selected_name(doc), lang)
        self.last_message = message
        if isinstance(args, str) and args.startswith("selftest:"):
            # Used by the automated test suite only: write the dialog text to a file instead of showing it.
            with open(args[len("selftest:"):], "w", encoding="utf-8") as handle:
                handle.write(message)
            return
        window = doc.getCurrentController().getFrame().getContainerWindow()
        box = window.getToolkit().createMessageBox(window, kind, BUTTONS_OK, TITLE, message)
        box.execute()


g_ImplementationHelper = unohelper.ImplementationHelper()
g_ImplementationHelper.addImplementation(BotanicalSynonyms, IMPLEMENTATION_NAME, ("com.sun.star.task.Job",))
