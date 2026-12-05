# SaatPilot Botanical Synonyms for TYPO3 (saatpilot_synonyms)

*[English](README.md) | Deutsch*

TYPO3-12.4-/13.4-Erweiterung, die **akzeptierten Namen, Status, Familie, Synonyme** (Catalogue of Life) und **englische Trivialnamen** (GBIF) wissenschaftlicher Pflanzennamen anzeigt.

* **Plugin „Botanical synonyms lookup (SaatPilot)“**: als Inhaltselement (Reiter „Plug-Ins“) einfügen. Besucher erhalten ein Suchformular; in den Plugin-Einstellungen lassen sich Anzeige, Synonym-Limit und Sprache der Beschriftungen wählen oder ein fester Pflanzenname vorgeben, dessen Ergebnis direkt erscheint.
* **Fluid-ViewHelper** (globaler Namespace `sp`): `<sp:synonyms name="Nepeta cataria" mode="both" limit="10" lang="de" />`, z. B. für Produktseiten mit dem lateinischen Namen einer Pflanze.
* Ergebnisse werden im TYPO3-Cache `saatpilot_synonyms` zwischengespeichert (30 Tage).

## Installation

```bash
composer require saatpilot/typo3-botanical-synonyms
```

Klassische Installation (ohne Composer): `saatpilot_synonyms` aus dem TYPO3 Extension Repository installieren; die PHP-Bibliothek ist enthalten. Das Plugin braucht eine TypoScript-Rendering-Definition für Inhaltselemente, also das statische Template *Fluid Styled Content* (oder ein eigenes `lib.contentElement`).

Von [SaatPilot](https://www.saatpilot.de), Online-Saatgutshop aus Deutschland. Quellcode: [https://github.com/saatpilot/botanical-synonyms](https://github.com/saatpilot/botanical-synonyms). Autor: Steffen Bauer.

## Datenquellen und Datenschutz

* Catalogue of Life (Datensatz `3LR`), `https://api.catalogueoflife.org`: akzeptierte Namen und Synonyme. [Nutzungsbedingungen](https://www.catalogueoflife.org/about/termsofuse)
* GBIF Backbone, `https://api.gbif.org`: englische Trivialnamen und Ersatz-Abgleich. [Nutzungsbedingungen](https://www.gbif.org/terms)

An diese beiden Schnittstellen wird nur der nachgeschlagene Pflanzenname gesendet. Die Erkennung von Pflanzennamen im Text läuft offline mit einer mitgelieferten Liste von rund 41.500 Pflanzengattungen aus dem Catalogue of Life.

## Lizenz

MIT-Lizenz, siehe `LICENSE`. © 2026 SaatPilot (Steffen Bauer), https://www.saatpilot.de
