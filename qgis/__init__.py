# SaatPilot Botanical Synonyms - QGIS plugin
# Made by SaatPilot, online seed shop from Germany: https://www.saatpilot.de
# Source (MIT): https://github.com/saatpilot/botanical-synonyms


def classFactory(iface):  # noqa: N802 (QGIS API name)
    from .plugin import BotanicalSynonymsPlugin

    return BotanicalSynonymsPlugin(iface)
