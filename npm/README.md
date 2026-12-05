# saatpilot-botanical-synonyms (npm)

*English | [Deutsch](README.de.md)*

Look up **botanical synonyms**, the **accepted name**, **taxonomic status** and **family** of any scientific plant name (via the [Catalogue of Life](https://www.catalogueoflife.org)), plus **English common names** (via [GBIF](https://www.gbif.org)), and **detect scientific plant names in plain text**. ESM and CommonJS builds with TypeScript types, Node.js 18+, zero runtime dependencies. Includes a command line tool.

## Install

```bash
npm install saatpilot-botanical-synonyms
```

## Library

```js
import { lookupTaxon, findPlantNames, formatRecord } from "saatpilot-botanical-synonyms";
// CommonJS: const { lookupTaxon } = require("saatpilot-botanical-synonyms");

const record = await lookupTaxon("Lycopersicon esculentum");
console.log(record.acceptedName, record.family);   // Solanum lycopersicum L. Solanaceae
console.log(record.synonyms.map((s) => s.label).slice(0, 5));
console.log(record.englishNames);                  // [ 'Garden Tomato', 'Tomato' ]
console.log(formatRecord(record, { lang: "de", limit: 10 }));

for (const hit of findPlantNames("We sowed Nepeta cataria L. and Mentha x piperita.")) {
  console.log(hit.lookupName, "|", hit.displayName);
}
```

`lookupTaxon()` resolves to an object with `found`, `acceptedName`, `acceptedStatus`, `matchedName`, `matchedStatus`, `rank`, `family`, `synonyms` (homotypic first), `englishNames`, `links` and `source` (`col` or `gbif` fallback). It rejects if both services are unreachable. Pass your own `fetch`-like function as second argument for caching or tests.

## Command line

```bash
npx saatpilot-synonyms "Nepeta cataria"
npx saatpilot-synonyms "Lycopersicon esculentum" --mode synonyms --lang de
npx saatpilot-synonyms --find notes.txt --lookup-found
```

Made by [SaatPilot](https://www.saatpilot.de), online seed shop from Germany. Source: [https://github.com/saatpilot/botanical-synonyms](https://github.com/saatpilot/botanical-synonyms). Author: Steffen Bauer.

## Data sources and privacy

* Catalogue of Life checklist (dataset `3LR`), `https://api.catalogueoflife.org`: accepted names and synonyms. [Terms](https://www.catalogueoflife.org/about/termsofuse)
* GBIF backbone, `https://api.gbif.org`: English common names and fallback matching. [Terms](https://www.gbif.org/terms)

Only the plant name that is looked up is sent to these two APIs. Plant name detection in text runs offline with a bundled list of about 41,500 plant genera from the Catalogue of Life.

## License

MIT License, see `LICENSE`. © 2026 SaatPilot (Steffen Bauer), https://www.saatpilot.de
