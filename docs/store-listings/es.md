# Store listings (Español)

Paste these texts into each store dashboard. English is the default listing. Other languages: [English](en.md), [Deutsch](de.md), [Français](fr.md), [Italiano](it.md), [Nederlands](nl.md).

Keep the brand name **SaatPilot** untranslated. The website is always [https://www.saatpilot.de](https://www.saatpilot.de).

Catalogue of Life: cite [https://www.catalogueoflife.org/howto/cite](https://www.catalogueoflife.org/howto/cite) (CC BY 4.0, [https://creativecommons.org/licenses/by/4.0/](https://creativecommons.org/licenses/by/4.0/)). Contact: [https://www.catalogueoflife.org/howto/contact](https://www.catalogueoflife.org/howto/contact).

## Short description

Use this where the limit is about 132 characters (Chrome Web Store, Edge, Opera). 87 characters.

Detecta nombres científicos de plantas y muestra sinónimos y nombres comunes en inglés.

## Summary

Use this for Firefox, Thunderbird and other stores that allow a longer summary. 220 characters.

Haga clic en un nombre científico de planta para ver el nombre aceptado, la familia, los sinónimos del Catalogue of Life o los nombres comunes en inglés de GBIF. La detección permanece en el dispositivo. Sin seguimiento.

## Long description

Use this for the full listing on Chrome, Edge, Opera, Firefox AMO, Thunderbird, the WordPress plugin directory, Joomla Extensions Directory, Drupal.org, QGIS plugins, LibreOffice extensions, the VS Code Marketplace, npm, PyPI, Packagist, the TYPO3 Extension Repository, Greasy Fork, and the Obsidian community directory.

SaatPilot sinónimos botánicos encuentra nombres científicos de plantas como Nepeta cataria, Psophocarpus tetragonolobus o Mentha × piperita y muestra:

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

### Where to paste it

| Store | Field |
| --- | --- |
| Chrome Web Store | Short description + detailed description. Name: SaatPilot sinónimos botánicos |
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

SaatPilot sinónimos botánicos
