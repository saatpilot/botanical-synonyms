# Store listings (Italiano)

Paste these texts into each store dashboard. English is the default listing. Other languages: [English](en.md), [Deutsch](de.md), [Français](fr.md), [Español](es.md), [Nederlands](nl.md).

Keep the brand name **SaatPilot** untranslated. The website is always [https://www.saatpilot.de](https://www.saatpilot.de).

Catalogue of Life: cite [https://www.catalogueoflife.org/howto/cite](https://www.catalogueoflife.org/howto/cite) (CC BY 4.0, [https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/)). Contact: [https://www.catalogueoflife.org/howto/contact](https://www.catalogueoflife.org/howto/contact).

## Short description

Use this where the limit is about 132 characters (Chrome Web Store, Edge, Opera). 82 characters.

Riconosce i nomi scientifici delle piante e mostra sinonimi e nomi comuni inglesi.

## Summary

Use this for Firefox, Thunderbird and other stores that allow a longer summary. 213 characters.

Fate clic su un nome scientifico di pianta per vedere il nome accettato, la famiglia, i sinonimi del Catalogue of Life o i nomi comuni inglesi di GBIF. Il riconoscimento resta sul dispositivo. Nessun tracciamento.

## Long description

Use this for the full listing on Chrome, Edge, Opera, Firefox AMO, Thunderbird, the WordPress plugin directory, Joomla Extensions Directory, Drupal.org, QGIS plugins, LibreOffice extensions, the VS Code Marketplace, npm, PyPI, Packagist, the TYPO3 Extension Repository, Greasy Fork, and the Obsidian community directory.

SaatPilot sinonimi botanici riconosce i nomi scientifici delle piante come Nepeta cataria, Psophocarpus tetragonolobus o Mentha × piperita e mostra:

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

### Where to paste it

| Store | Field |
| --- | --- |
| Chrome Web Store | Short description + detailed description. Name: SaatPilot sinonimi botanici |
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

SaatPilot sinonimi botanici
