# SaatPilot Botanical Synonyms for WordPress

WordPress plugin that detects scientific plant names in posts and pages and shows the accepted name, family, synonyms ([Catalogue of Life](https://www.catalogueoflife.org/)), or English common names ([GBIF](https://www.gbif.org/)) in a popover. It also provides the `[saatpilot_plant]` shortcode.

Detection runs in the visitor's browser. A click sends only that scientific name to the two public taxonomy APIs. WordPress 6.0 and PHP 7.4 or newer are required.

## Install

1. Copy this folder to `wp-content/plugins/saatpilot-botanical-synonyms` (that directory name is the plugin slug).
2. In **Plugins**, activate **SaatPilot Botanical Synonyms**.

Or zip this folder so the archive contains `saatpilot-botanical-synonyms/` at the top level, then use **Plugins → Add New → Upload Plugin**.

Optional: **Settings → Botanical Synonyms** changes the content selector, popover mode, language, and automatic markup.

Made by SaatPilot – https://www.saatpilot.de
