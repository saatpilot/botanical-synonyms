# SaatPilot Botanical Synonyms for VS Code

*[English](README.md) | Deutsch*

Schlagen Sie **botanische Synonyme** direkt im Editor nach und ersetzen Sie sie. Cursor in einen wissenschaftlichen Pflanzennamen setzen (oder markieren), `Strg+Alt+S` (`Cmd+Alt+S` auf macOS) drücken und den akzeptierten Namen, ein Synonym oder einen englischen Trivialnamen wählen. Die Daten stammen aus dem [Catalogue of Life](https://www.catalogueoflife.org) und von [GBIF](https://www.gbif.org).

## Befehle (Befehlspalette, Präfix „SaatPilot“)

| Befehl | Funktion |
|---|---|
| **Look up botanical synonyms** | Zeigt akzeptierten Namen, Status, Familie, Synonyme und englische Namen. Ein Klick auf einen Namen ersetzt den Pflanzennamen im Text. |
| **Replace plant name with accepted name** | Ersetzt den Namen am Cursor in einem Schritt durch den aktuell akzeptierten Namen. |
| **List plant names in this document** | Erkennt Pflanzennamen (offline, rund 41.500 Gattungen) und springt dorthin. |
| **Show synonym report for plant name** | Öffnet den vollständigen Bericht in einem Editor daneben. |

## Einstellungen

* `saatpilot.language`: `auto` (Anzeigesprache von VS Code), `en` oder `de`.
* `saatpilot.replacement.includeAuthor`: Autorenzitat (z. B. „L.“) beim Ersetzen mitschreiben. Standard: aus.

Funktioniert in nicht vertrauenswürdigen und virtuellen Arbeitsbereichen. Internetzugang wird nur für die Abfragen benötigt.

Von [SaatPilot](https://www.saatpilot.de), Online-Saatgutshop aus Deutschland. Quellcode: [https://github.com/saatpilot/botanical-synonyms](https://github.com/saatpilot/botanical-synonyms). Autor: Steffen Bauer.

## Datenquellen und Datenschutz

* Catalogue of Life (Datensatz `3LR`), `https://api.catalogueoflife.org`: akzeptierte Namen und Synonyme. [Nutzungsbedingungen](https://www.catalogueoflife.org/about/termsofuse)
* GBIF Backbone, `https://api.gbif.org`: englische Trivialnamen und Ersatz-Abgleich. [Nutzungsbedingungen](https://www.gbif.org/terms)

An diese beiden Schnittstellen wird nur der nachgeschlagene Pflanzenname gesendet. Die Erkennung von Pflanzennamen im Text läuft offline mit einer mitgelieferten Liste von rund 41.500 Pflanzengattungen aus dem Catalogue of Life.

## Lizenz

MIT-Lizenz, siehe `LICENSE`. © 2026 SaatPilot (Steffen Bauer), https://www.saatpilot.de
