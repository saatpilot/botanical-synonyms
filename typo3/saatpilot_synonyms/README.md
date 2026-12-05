# SaatPilot Botanical Synonyms for TYPO3 (saatpilot_synonyms)

*English | [Deutsch](README.de.md)*

TYPO3 12.4 / 13.4 extension that shows the **accepted name, status, family, synonyms** (Catalogue of Life) and **English common names** (GBIF) of scientific plant names.

* **Plugin "Botanical synonyms lookup (SaatPilot)"**: add it as a content element ("Plugins" tab). Visitors get a search form; in the plugin settings you can choose what to show, limit the synonyms, set the label language, or fix a plant name so that the result is shown directly.
* **Fluid ViewHelper** (global namespace `sp`): `<sp:synonyms name="Nepeta cataria" mode="both" limit="10" lang="en" />`, e.g. for product pages with the Latin name of a plant.
* Results are cached in the TYPO3 cache `saatpilot_synonyms` (30 days).

## Install

```bash
composer require saatpilot/typo3-botanical-synonyms
```

Classic (non-Composer) installation: install `saatpilot_synonyms` from the TYPO3 Extension Repository; the PHP library is bundled. The plugin needs a TypoScript rendering definition for content elements, i.e. the *Fluid Styled Content* static template (or your own `lib.contentElement`).

Made by [SaatPilot](https://www.saatpilot.de), online seed shop from Germany. Source: [https://github.com/saatpilot/botanical-synonyms](https://github.com/saatpilot/botanical-synonyms). Author: Steffen Bauer.

## Data sources and privacy

* Catalogue of Life checklist (dataset `3LR`), `https://api.catalogueoflife.org`: accepted names and synonyms. [Terms](https://www.catalogueoflife.org/about/termsofuse)
* GBIF backbone, `https://api.gbif.org`: English common names and fallback matching. [Terms](https://www.gbif.org/terms)

Only the plant name that is looked up is sent to these two APIs. Plant name detection in text runs offline with a bundled list of about 41,500 plant genera from the Catalogue of Life.

## License

MIT License, see `LICENSE`. © 2026 SaatPilot (Steffen Bauer), https://www.saatpilot.de
