# SaatPilot Botanical Synonyms for LibreOffice

LibreOffice extension for Writer, Calc, Impress, and Draw. Select a scientific plant name, or place the cursor on one in Writer, then choose **Tools → Botanical Synonyms (SaatPilot)**. The dialog shows the accepted name, taxonomic status, family, synonyms from the [Catalogue of Life](https://www.catalogueoflife.org/), and English common names from [GBIF](https://www.gbif.org/).

Only the selected name is sent to the public APIs. LibreOffice 7.0 or newer is required. The extension id is `de.saatpilot.botanical-synonyms`.

## Install

This folder is the extension root. An `.oxt` file is a zip of these files, not a zip of the folder itself.

```bash
cd libreoffice
zip -r ../saatpilot-botanical-synonyms.oxt .
```

In LibreOffice, open **Tools → Extension Manager**, choose **Add**, and select `saatpilot-botanical-synonyms.oxt`. Restart LibreOffice and accept the license if asked.

Made by SaatPilot – https://www.saatpilot.de
