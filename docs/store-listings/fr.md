# Store listings (Français)

Paste these texts into each store dashboard. English is the default listing. Other languages: [English](en.md), [Deutsch](de.md), [Español](es.md), [Italiano](it.md), [Nederlands](nl.md).

Keep the brand name **SaatPilot** untranslated. The website is always [https://www.saatpilot.de](https://www.saatpilot.de).

Catalogue of Life: cite [https://www.catalogueoflife.org/howto/cite](https://www.catalogueoflife.org/howto/cite) (CC BY 4.0, [https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/)). Contact: [https://www.catalogueoflife.org/howto/contact](https://www.catalogueoflife.org/howto/contact).

## Short description

Use this where the limit is about 132 characters (Chrome Web Store, Edge, Opera). 86 characters.

Repère les noms scientifiques de plantes et affiche synonymes et noms communs anglais.

## Summary

Use this for Firefox, Thunderbird and other stores that allow a longer summary. 199 characters.

Cliquez sur un nom scientifique de plante pour voir le nom accepté, la famille, les synonymes du Catalogue of Life ou les noms communs anglais de GBIF. La détection reste sur l'appareil. Aucun suivi.

## Long description

Use this for the full listing on Chrome, Edge, Opera, Firefox AMO, Thunderbird, the WordPress plugin directory, Joomla Extensions Directory, Drupal.org, QGIS plugins, LibreOffice extensions, the VS Code Marketplace, npm, PyPI, Packagist, the TYPO3 Extension Repository, Greasy Fork, and the Obsidian community directory.

SaatPilot synonymes botaniques repère les noms scientifiques de plantes tels que Nepeta cataria, Psophocarpus tetragonolobus ou Mentha × piperita et affiche :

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

### Where to paste it

| Store | Field |
| --- | --- |
| Chrome Web Store | Short description + detailed description. Name: SaatPilot synonymes botaniques |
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

SaatPilot synonymes botaniques
