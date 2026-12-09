# Store listings (Deutsch)

Paste these texts into each store dashboard. English is the default listing. Other languages: [English](en.md), [Français](fr.md), [Español](es.md), [Italiano](it.md), [Nederlands](nl.md).

Keep the brand name **SaatPilot** untranslated. The website is always [https://www.saatpilot.de](https://www.saatpilot.de).

Catalogue of Life: cite [https://www.catalogueoflife.org/howto/cite](https://www.catalogueoflife.org/howto/cite) (CC BY 4.0, [https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/)). Contact: [https://www.catalogueoflife.org/howto/contact](https://www.catalogueoflife.org/howto/contact).

## Short description

Use this where the limit is about 132 characters (Chrome Web Store, Edge, Opera). 88 characters.

Erkennt wissenschaftliche Pflanzennamen und zeigt Synonyme sowie englische Trivialnamen.

## Summary

Use this for Firefox, Thunderbird and other stores that allow a longer summary. 219 characters.

Ein Klick auf einen wissenschaftlichen Pflanzennamen zeigt den akzeptierten Namen, die Familie, Synonyme aus dem Catalogue of Life oder englische Trivialnamen von GBIF. Die Erkennung bleibt auf dem Gerät. Kein Tracking.

## Long description

Use this for the full listing on Chrome, Edge, Opera, Firefox AMO, Thunderbird, the WordPress plugin directory, Joomla Extensions Directory, Drupal.org, QGIS plugins, LibreOffice extensions, the VS Code Marketplace, npm, PyPI, Packagist, the TYPO3 Extension Repository, Greasy Fork, and the Obsidian community directory.

SaatPilot botanische Synonyme findet wissenschaftliche Pflanzennamen wie Nepeta cataria, Psophocarpus tetragonolobus oder Mentha × piperita und zeigt:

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

### Where to paste it

| Store | Field |
| --- | --- |
| Chrome Web Store | Short description + detailed description. Name: SaatPilot botanische Synonyme |
| Microsoft Edge Add-ons | Same package and the same texts as Chrome. |
| Opera add-ons | Same Chromium package and the same texts as Chrome. |
| Firefox AMO | Summary + description. Add-on id `botanical-synonyms@saatpilot.de`. |
| addons.thunderbird.net | Summary + description. English (`en`) is the default locale. Add-on id `botanical-synonyms-tb@saatpilot.de`. |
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

SaatPilot botanische Synonyme
