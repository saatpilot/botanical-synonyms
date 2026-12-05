# SaatPilot Botanical Synonyms (Drupal module)

*[English](README.md) | Deutsch*

Drupal-10.3+/-11-Modul mit einem Block, der **akzeptierten Namen, Status, Familie, Synonyme** (Catalogue of Life) und **englische Trivialnamen** (GBIF) wissenschaftlicher Pflanzennamen anzeigt.

## Installation

```bash
composer require drupal/saatpilot_synonyms
drush en saatpilot_synonyms
```

Anschließend den Block **„Botanical synonyms lookup (SaatPilot)“** unter *Struktur > Block-Layout* platzieren. In den Blockeinstellungen lassen sich Anzeige, Synonym-Limit und Sprache der Beschriftungen wählen oder ein fester Pflanzenname vorgeben, dessen Ergebnis statt des Suchformulars direkt erscheint. Ergebnisse werden im Cache-Bin `saatpilot_synonyms` zwischengespeichert (30 Tage). Der Dienst `saatpilot_synonyms.lookup` lässt sich im eigenen Code verwenden.

Benötigt die PHP-Bibliothek [saatpilot/botanical-synonyms](https://packagist.org/packages/saatpilot/botanical-synonyms), die Composer automatisch installiert.

Von [SaatPilot](https://www.saatpilot.de), Online-Saatgutshop aus Deutschland. Quellcode: [https://github.com/saatpilot/botanical-synonyms](https://github.com/saatpilot/botanical-synonyms). Autor: Steffen Bauer.

## Datenquellen und Datenschutz

* Catalogue of Life (Datensatz `3LR`), `https://api.catalogueoflife.org`: akzeptierte Namen und Synonyme. [Nutzungsbedingungen](https://www.catalogueoflife.org/about/termsofuse)
* GBIF Backbone, `https://api.gbif.org`: englische Trivialnamen und Ersatz-Abgleich. [Nutzungsbedingungen](https://www.gbif.org/terms)

An diese beiden Schnittstellen wird nur der nachgeschlagene Pflanzenname gesendet. Die Erkennung von Pflanzennamen im Text läuft offline mit einer mitgelieferten Liste von rund 41.500 Pflanzengattungen aus dem Catalogue of Life.

## Lizenz

GPL-2.0-or-later (für Projekte auf drupal.org vorgeschrieben). © 2026 SaatPilot (Steffen Bauer). Die Composer-Abhängigkeit saatpilot/botanical-synonyms steht unter MIT-Lizenz.
