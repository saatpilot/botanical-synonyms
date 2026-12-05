# SaatPilot Botanical Synonyms (Joomla 4/5/6 module)

*[English](README.md) | Deutsch*

Joomla-4.4-/5-/6-Modul, das **akzeptierten Namen, Status, Familie, Synonyme** (Catalogue of Life) und **englische Trivialnamen** (GBIF) wissenschaftlicher Pflanzennamen anzeigt.

## Installation

*System > Installieren > Erweiterungen > Paketdatei hochladen*, `mod_saatpilot_synonyms-1.0.0.zip` wählen. Danach ein Modul vom Typ **Botanical Synonyms (SaatPilot)** anlegen (*Inhalt > Module (Seite)*), Position und Menüzuweisung wählen. Optionen: fester Pflanzenname (sonst erhalten Besucher ein Suchformular mit CSRF-Schutz), Anzeige, Sprache der Beschriftungen, maximale Anzahl Synonyme. Ergebnisse werden 30 Tage im Joomla-Cache gehalten. Updates kommen über das Joomla-Update-System.

Landingpage für das Joomla Extensions Directory: siehe `../landing/index.html`.

Von [SaatPilot](https://www.saatpilot.de), Online-Saatgutshop aus Deutschland. Quellcode: [https://github.com/saatpilot/botanical-synonyms](https://github.com/saatpilot/botanical-synonyms). Autor: Steffen Bauer.

## Datenquellen und Datenschutz

* Catalogue of Life (Datensatz `3LR`), `https://api.catalogueoflife.org`: akzeptierte Namen und Synonyme. [Nutzungsbedingungen](https://www.catalogueoflife.org/about/termsofuse)
* GBIF Backbone, `https://api.gbif.org`: englische Trivialnamen und Ersatz-Abgleich. [Nutzungsbedingungen](https://www.gbif.org/terms)

An diese beiden Schnittstellen wird nur der nachgeschlagene Pflanzenname gesendet. Die Erkennung von Pflanzennamen im Text läuft offline mit einer mitgelieferten Liste von rund 41.500 Pflanzengattungen aus dem Catalogue of Life.

## Lizenz

GPL-2.0-or-later (vom Joomla Extensions Directory vorgeschrieben), siehe `LICENSE.txt`. © 2026 SaatPilot (Steffen Bauer). Die mitgelieferte Bibliothek in `lib/` steht unter MIT-Lizenz.
