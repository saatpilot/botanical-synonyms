# SaatPilot Botanical Synonyms (Drupal module)

*English | [Deutsch](README.de.md)*

Drupal 10.3+ / 11 module with a block that shows the **accepted name, status, family, synonyms** (Catalogue of Life) and **English common names** (GBIF) of scientific plant names.

## Install

```bash
composer require drupal/saatpilot_synonyms
drush en saatpilot_synonyms
```

Then place **"Botanical synonyms lookup (SaatPilot)"** under *Structure > Block layout*. In the block settings choose what to show, limit the number of synonyms, set the label language or fix a plant name so that the result is shown directly instead of a search form. Results are cached in the cache bin `saatpilot_synonyms` (30 days). The service `saatpilot_synonyms.lookup` can be used from your own code.

Requires the PHP library [saatpilot/botanical-synonyms](https://packagist.org/packages/saatpilot/botanical-synonyms), which Composer installs automatically.

Made by [SaatPilot](https://www.saatpilot.de), online seed shop from Germany. Source: [https://github.com/saatpilot/botanical-synonyms](https://github.com/saatpilot/botanical-synonyms). Author: Steffen Bauer.

## Data sources and privacy

* Catalogue of Life checklist (dataset `3LR`), `https://api.catalogueoflife.org`: accepted names and synonyms. [Terms](https://www.catalogueoflife.org/about/termsofuse)
* GBIF backbone, `https://api.gbif.org`: English common names and fallback matching. [Terms](https://www.gbif.org/terms)

Only the plant name that is looked up is sent to these two APIs. Plant name detection in text runs offline with a bundled list of about 41,500 plant genera from the Catalogue of Life.

## License

GPL-2.0-or-later (required for projects hosted on drupal.org). © 2026 SaatPilot (Steffen Bauer). The Composer dependency saatpilot/botanical-synonyms is MIT licensed.
