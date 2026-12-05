# saatpilot-botanical-synonyms (npm)

*[English](README.md) | Deutsch*

Schlägt **botanische Synonyme**, den **akzeptierten Namen**, den **taxonomischen Status** und die **Familie** wissenschaftlicher Pflanzennamen nach (über den [Catalogue of Life](https://www.catalogueoflife.org)), dazu **englische Trivialnamen** (über [GBIF](https://www.gbif.org)), und **erkennt wissenschaftliche Pflanzennamen in Fließtext**. ESM- und CommonJS-Build mit TypeScript-Typen, Node.js 18+, keine Laufzeit-Abhängigkeiten. Mit Kommandozeilen-Werkzeug.

## Installation

```bash
npm install saatpilot-botanical-synonyms
```

## Bibliothek

```js
import { lookupTaxon, findPlantNames, formatRecord } from "saatpilot-botanical-synonyms";

const record = await lookupTaxon("Lycopersicon esculentum");
console.log(record.acceptedName, record.family);   // Solanum lycopersicum L. Solanaceae
console.log(formatRecord(record, { lang: "de", limit: 10 }));

for (const hit of findPlantNames("Wir säen Nepeta cataria L. aus.")) {
  console.log(hit.lookupName, "|", hit.displayName);
}
```

`lookupTaxon()` liefert ein Objekt mit `found`, `acceptedName`, `acceptedStatus`, `matchedName`, `matchedStatus`, `rank`, `family`, `synonyms` (homotypische zuerst), `englishNames`, `links` und `source` (`col` oder `gbif` als Ersatz). Sind beide Dienste nicht erreichbar, wird die Promise abgelehnt. Für Caching oder Tests lässt sich als zweites Argument eine eigene `fetch`-ähnliche Funktion übergeben.

## Kommandozeile

```bash
npx saatpilot-synonyms "Nepeta cataria"
npx saatpilot-synonyms "Lycopersicon esculentum" --mode synonyms --lang de
npx saatpilot-synonyms --find notizen.txt --lookup-found
```

Von [SaatPilot](https://www.saatpilot.de), Online-Saatgutshop aus Deutschland. Quellcode: [https://github.com/saatpilot/botanical-synonyms](https://github.com/saatpilot/botanical-synonyms). Autor: Steffen Bauer.

## Datenquellen und Datenschutz

* Catalogue of Life (Datensatz `3LR`), `https://api.catalogueoflife.org`: akzeptierte Namen und Synonyme. [Nutzungsbedingungen](https://www.catalogueoflife.org/about/termsofuse)
* GBIF Backbone, `https://api.gbif.org`: englische Trivialnamen und Ersatz-Abgleich. [Nutzungsbedingungen](https://www.gbif.org/terms)

An diese beiden Schnittstellen wird nur der nachgeschlagene Pflanzenname gesendet. Die Erkennung von Pflanzennamen im Text läuft offline mit einer mitgelieferten Liste von rund 41.500 Pflanzengattungen aus dem Catalogue of Life.

## Lizenz

MIT-Lizenz, siehe `LICENSE`. © 2026 SaatPilot (Steffen Bauer), https://www.saatpilot.de
