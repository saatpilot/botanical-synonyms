# SaatPilot Botanical Synonyms (Joomla 4/5/6 module)

*English | [Deutsch](README.de.md)*

Joomla 4.4 / 5 / 6 module that shows the **accepted name, status, family, synonyms** (Catalogue of Life) and **English common names** (GBIF) of scientific plant names.

## Install

*System > Install > Extensions > Upload Package File*, choose `mod_saatpilot_synonyms-1.0.0.zip`. Then create a module of type **Botanical Synonyms (SaatPilot)** (*Content > Site Modules*), pick a position and menu assignment. Options: fixed plant name (otherwise visitors get a search form with CSRF protection), what to show, label language, maximum number of synonyms. Results are cached with the Joomla cache for 30 days. Updates arrive through the Joomla update system.

Landing page for the Joomla Extensions Directory: see `../landing/index.html`.

Made by [SaatPilot](https://www.saatpilot.de), online seed shop from Germany. Source: [https://github.com/saatpilot/botanical-synonyms](https://github.com/saatpilot/botanical-synonyms). Author: Steffen Bauer.

## Data sources and privacy

* Catalogue of Life checklist (dataset `3LR`), `https://api.catalogueoflife.org`: accepted names and synonyms. [Terms](https://www.catalogueoflife.org/about/termsofuse)
* GBIF backbone, `https://api.gbif.org`: English common names and fallback matching. [Terms](https://www.gbif.org/terms)

Only the plant name that is looked up is sent to these two APIs. Plant name detection in text runs offline with a bundled list of about 41,500 plant genera from the Catalogue of Life.

## License

GPL-2.0-or-later (required by the Joomla Extensions Directory), see `LICENSE.txt`. © 2026 SaatPilot (Steffen Bauer). The bundled library in `lib/` is MIT licensed.
