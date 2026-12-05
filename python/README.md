# saatpilot-botanical-synonyms

Look up **botanical synonyms**, the **accepted name**, **taxonomic status** and **family** of any scientific plant name (via the [Catalogue of Life](https://www.catalogueoflife.org)), plus **English common names** (via [GBIF](https://www.gbif.org)), and **detect scientific plant names in plain text**. Python library and command line tool, no dependencies.

Made by [SaatPilot](https://www.saatpilot.de), online seed shop from Germany. Also available as a browser extension for Chrome, Firefox, Edge, Opera and Thunderbird: [github.com/saatpilot/botanical-synonyms](https://github.com/saatpilot/botanical-synonyms).

## Install

```bash
pip install saatpilot-botanical-synonyms
```

## Command line

```bash
saatpilot-synonyms "Nepeta cataria"
saatpilot-synonyms "Lycopersicon esculentum" --mode synonyms --lang de
saatpilot-synonyms --json "Mentha x piperita"
saatpilot-synonyms --find notes.txt                 # list detected plant names
saatpilot-synonyms --find notes.txt --lookup-found  # detect and look them all up
```

Example output:

```
Accepted name: Nepeta cataria L.
Status: accepted
Family: Lamiaceae

Synonyms (…):
  - Calamintha albiflora (Benth.) Vis.
  …
English common names (…):
  catmint, catnip, …
```

## Library

```python
from saatpilot_botanical_synonyms import lookup_taxon, find_plant_names

record = lookup_taxon("Nepeta cataria")
print(record["acceptedName"], record["family"])
print([s["label"] for s in record["synonyms"]][:5])
print(record["englishNames"])

for hit in find_plant_names("We sowed Psophocarpus tetragonolobus (L.) DC. and Nepeta cataria."):
    print(hit["lookupName"], hit["displayName"])
```

`lookup_taxon()` returns a dict with `found`, `acceptedName`, `acceptedStatus`, `matchedName`, `matchedStatus`, `rank`, `family`, `synonyms` (homotypic first), `englishNames`, `links` and `source` (`col` or `gbif` fallback). You can pass your own `fetch(url) -> dict` callable, e.g. for caching.

## Data sources and privacy

* Catalogue of Life checklist (dataset `3LR`), `https://api.catalogueoflife.org` – accepted names and synonyms. [Terms](https://www.catalogueoflife.org/about/termsofuse)
* GBIF backbone, `https://api.gbif.org` – English vernacular names and fallback matching. [Terms](https://www.gbif.org/terms)

Only the plant name you look up is sent to these APIs. Name detection (`find_plant_names`) runs fully offline using a bundled list of ~41,500 plant genera from the Catalogue of Life.

## License

MIT © [SaatPilot](https://www.saatpilot.de) – seeds for vegetables, herbs, flowers and rarities.

Made by SaatPilot – https://www.saatpilot.de
