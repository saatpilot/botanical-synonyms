# SaatPilot Botanical Synonyms for VS Code

*English | [Deutsch](README.de.md)*

Look up and replace **botanical synonyms** right in the editor. Put the cursor in a scientific plant name (or select it), press `Ctrl+Alt+S` (`Cmd+Alt+S` on macOS) and pick the accepted name, a synonym or an English common name. Data comes from the [Catalogue of Life](https://www.catalogueoflife.org) and [GBIF](https://www.gbif.org).

## Commands (Command Palette, prefix "SaatPilot")

| Command | What it does |
|---|---|
| **Look up botanical synonyms** | Shows accepted name, status, family, synonyms and English names. Picking a name replaces the plant name in the text. |
| **Replace plant name with accepted name** | One step: replaces the name at the cursor with its currently accepted name. |
| **List plant names in this document** | Detects plant names (offline, about 41,500 genera) and jumps to them. |
| **Show synonym report for plant name** | Opens the full report in a side editor. |

## Settings

* `saatpilot.language`: `auto` (VS Code display language), `en` or `de`.
* `saatpilot.replacement.includeAuthor`: include the author citation (e.g. "L.") when replacing. Default off.

Works in untrusted and virtual workspaces. Needs internet access for lookups only.

Made by [SaatPilot](https://www.saatpilot.de), online seed shop from Germany. Source: [https://github.com/saatpilot/botanical-synonyms](https://github.com/saatpilot/botanical-synonyms). Author: Steffen Bauer.

## Data sources and privacy

* Catalogue of Life checklist (dataset `3LR`), `https://api.catalogueoflife.org`: accepted names and synonyms. [Terms](https://www.catalogueoflife.org/about/termsofuse)
* GBIF backbone, `https://api.gbif.org`: English common names and fallback matching. [Terms](https://www.gbif.org/terms)

Only the plant name that is looked up is sent to these two APIs. Plant name detection in text runs offline with a bundled list of about 41,500 plant genera from the Catalogue of Life.

## License

MIT License, see `LICENSE`. © 2026 SaatPilot (Steffen Bauer), https://www.saatpilot.de
