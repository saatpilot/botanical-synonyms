# SaatPilot botanical synonyms for QGIS

QGIS plugin that looks up the accepted name, taxonomic status, family, and synonyms of a scientific plant name from the [Catalogue of Life](https://www.catalogueoflife.org/), and English common names from [GBIF](https://www.gbif.org/). Type a name, or take it from an attribute of the selected feature on the active vector layer.

Only the looked-up name is sent to `api.catalogueoflife.org` and `api.gbif.org`. QGIS 3.22 or newer is required. The plugin id is `saatpilot_synonyms`.

## Install

These files are the contents of the plugin folder. QGIS loads a plugin by its folder name, so install them as `saatpilot_synonyms`.

**From ZIP**

1. Put this folder's files inside a directory named `saatpilot_synonyms` and zip that directory.
2. In QGIS, open **Plugins → Manage and Install Plugins → Install from ZIP** and choose the zip.
3. Enable **Botanical Synonyms (SaatPilot)** on the **Installed** tab.

**Copy into the profile**

Copy this folder to the QGIS profile plugins directory and name the copy `saatpilot_synonyms`:

- Linux: `~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/saatpilot_synonyms`
- macOS: `~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins/saatpilot_synonyms`
- Windows: `%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins\saatpilot_synonyms`

Restart QGIS and enable **Botanical Synonyms (SaatPilot)** under **Plugins → Manage and Install Plugins → Installed**.

Open it from the **Plugins** menu or the toolbar. The dialog accepts a scientific name such as `Nepeta cataria`.

Made by SaatPilot – https://www.saatpilot.de
