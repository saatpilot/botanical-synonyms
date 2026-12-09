# SaatPilot botanical synonyms

Click any scientific plant name on a web page to see its botanical synonyms or English common names.

The extension detects scientific names locally, using a snapshot of about **41,500 plant genera**. A dotted green underline marks each name without changing the page text. A click then loads synonyms from the [Catalogue of Life](https://www.catalogueoflife.org/) or English common names from [GBIF](https://www.gbif.org/). Results stay in a **30-day cache** on the device (3 days when nothing was found). There is **no tracking**, no account, and no analytics.

Nothing is sent to a server until a name is clicked, and then only that scientific name.

![Dotted underlines on scientific names](docs/screenshots/highlights.png)

![Popover with synonyms from Catalogue of Life](docs/screenshots/popover-synonyms.png)

![The same popover switched to English common names](docs/screenshots/popover-english.png)

## Made by SaatPilot

**Made by [SaatPilot](https://www.saatpilot.de).**

SaatPilot is an online seed shop in Bad Liebenzell, Germany: vegetable, herb, and flower seeds, with sowing guidance and plant knowledge. This extension is published so gardeners and readers can look up the older and accepted botanical names they meet on the web.

- Shop: [https://www.saatpilot.de](https://www.saatpilot.de)
- Extension source: [https://github.com/saatpilot/botanical-synonyms](https://github.com/saatpilot/botanical-synonyms)

## Install

Store listings are **pending review** until each store approves the package. The links below are the listing pages.

| Browser | Listing | Status |
| --- | --- | --- |
| Firefox | [addons.mozilla.org/firefox/addon/saatpilot-botanical-synonyms](https://addons.mozilla.org/firefox/addon/saatpilot-botanical-synonyms/) | Pending review |
| Chrome | [chromewebstore.google.com/detail/ejjpabgdabnohmgabalehdhbiakjdeoa](https://chromewebstore.google.com/detail/ejjpabgdabnohmgabalehdhbiakjdeoa) | Pending review |
| Opera | [addons.opera.com/extensions/details/saatpilot-botanical-synonyms](https://addons.opera.com/extensions/details/saatpilot-botanical-synonyms/) | Pending review |
| Edge | — | Coming soon |
| Brave | Use the Chrome package | Same Chromium build |

Firefox 140 or newer is required, and Firefox for Android 142 or newer. The Firefox add-on id is `botanical-synonyms@saatpilot.de`. The Thunderbird add-on id is `botanical-synonyms-tb@saatpilot.de`.

### Load an unpacked build

```bash
npm install
npm test
npm run build
```

**Chrome, Edge, Brave, and Opera**

1. Open `chrome://extensions` (Edge: `edge://extensions`, Opera: `opera://extensions`).
2. Turn on developer mode.
3. Choose **Load unpacked** and select `dist/chrome`. Edge can load `dist/edge`; it is the same extension.

**Firefox**

1. Open `about:debugging#/runtime/this-firefox`.
2. Click **Load Temporary Add-on** and choose `dist/firefox/manifest.json`.

Temporary Firefox add-ons are removed when Firefox closes. The Firefox package uses `background.scripts` and `browser_specific_settings.gecko.id` because Firefox MV3 still runs a background page more reliably than a service worker. Chromium packages use a service worker.

Open `demo/seed-page.html` through a local web server. Extensions do not run on `file://` pages unless that access is enabled separately.

## Kurz auf Deutsch

Die Erweiterung erkennt wissenschaftliche Pflanzennamen auf Webseiten. Die Erkennung läuft lokal über etwa 41.500 Gattungen. Ein Klick zeigt Synonyme aus dem [Catalogue of Life](https://www.catalogueoflife.org/) oder englische Trivialnamen aus [GBIF](https://www.gbif.org/). Ergebnisse bleiben 30 Tage im lokalen Speicher. Es gibt kein Tracking. Entwickelt von [SaatPilot](https://www.saatpilot.de), dem Online-Saatgutshop aus Bad Liebenzell.

## Other platforms / Weitere Plattformen

The same tool is published for other platforms. Each folder is one port. Shop: [https://www.saatpilot.de](https://www.saatpilot.de).

| Platform | In this repository | Listing |
| --- | --- | --- |
| QGIS | [qgis/](qgis/) | QGIS plugin manager. See [qgis/README.md](qgis/README.md). |
| WordPress | [wordpress/](wordpress/) | WordPress plugin upload. See [wordpress/README.md](wordpress/README.md). |
| LibreOffice | [libreoffice/](libreoffice/) | LibreOffice Extension Manager. See [libreoffice/README.md](libreoffice/README.md). |
| Python | [python/](python/) | [PyPI: saatpilot-botanical-synonyms](https://pypi.org/project/saatpilot-botanical-synonyms/) (`pip install saatpilot-botanical-synonyms`) |
| Userscript | [userscript/](userscript/) | [Greasy Fork: SaatPilot botanical synonyms](https://greasyfork.org/en/scripts/609268-saatpilot-botanical-synonyms) (Tampermonkey, Violentmonkey, or Greasemonkey) |
| PHP | [php/](php/) | Composer library `saatpilot/botanical-synonyms`. Also [github.com/saatpilot/botanical-synonyms-php](https://github.com/saatpilot/botanical-synonyms-php). See [php/README.md](php/README.md). |
| TYPO3 | [typo3/](typo3/) | TYPO3 extension `saatpilot_synonyms`. Also [github.com/saatpilot/typo3-botanical-synonyms](https://github.com/saatpilot/typo3-botanical-synonyms). See [typo3/saatpilot_synonyms/README.md](typo3/saatpilot_synonyms/README.md). |
| Drupal | [drupal/](drupal/) | Drupal 10/11 module `saatpilot_synonyms`. See [drupal/saatpilot_synonyms/README.md](drupal/saatpilot_synonyms/README.md). |
| Joomla | [joomla/](joomla/) | Joomla 4/5/6 module `mod_saatpilot_synonyms`. See [joomla/mod_saatpilot_synonyms/README.md](joomla/mod_saatpilot_synonyms/README.md). |
| npm | [npm/](npm/) | npm package `saatpilot-botanical-synonyms`. See [npm/README.md](npm/README.md). |
| VS Code | [vscode/](vscode/) | VS Code extension. See [vscode/README.md](vscode/README.md). |
| Obsidian | separate repository | [github.com/saatpilot/obsidian-botanical-synonyms](https://github.com/saatpilot/obsidian-botanical-synonyms) |

Gleiche Funktion für QGIS, WordPress, LibreOffice, Python, als Userscript sowie für PHP, TYPO3, Drupal, Joomla, npm und VS Code. Entwickelt von [SaatPilot](https://www.saatpilot.de).

## Privacy

- Name detection runs entirely in the browser. It uses the local genus list and a stopword list. The page address and the page text are not uploaded.
- A click sends the scientific name to:
  - `https://api.catalogueoflife.org` for name matching, the accepted name, and synonyms (checklist `3LR`)
  - `https://api.gbif.org` for English vernacular names, and as a fallback name match if Catalogue of Life has no species-level plant record
- Responses are cached in the browser's local extension storage for 30 days (3 days when nothing was found).
- Settings stay on the device. There is no analytics, no account, and no tracking cookie.
- The only host permissions are those two taxonomy APIs. The content script reads pages locally and does not forward them.
- Firefox declares `data_collection_permissions.required` as `["none"]`.

Catalogue of Life data is CC BY. GBIF records keep their own dataset licenses. Genus names in `extension/data/plant-genera.js` are a snapshot of plant genera from Catalogue of Life; see `extension/data/plant-genera.meta.json`.

## Settings

The toolbar button turns highlighting on or off and excludes the current site. The options page follows the browser language when that language is English, German, French, Spanish, Italian or Dutch, and otherwise uses English. It sets:

- display mode: synonyms, English common names, or both
- highlighting on or off
- a list of hostnames with highlighting disabled
- UI language: English, German, French, Spanish, Italian or Dutch

The popover has the same three-way switch, so one click can show the other list without leaving the page. The choice is saved.

## Build

`npm run build` writes:

| Path | Use |
| --- | --- |
| `dist/saatpilot-botanical-synonyms-chrome.zip` | Chrome Web Store, Brave |
| `dist/saatpilot-botanical-synonyms-edge.zip` | Microsoft Edge Add-ons |
| `dist/saatpilot-botanical-synonyms-opera.zip` | Opera add-ons (same Chromium package as Chrome) |
| `dist/saatpilot-botanical-synonyms-firefox.zip` | Firefox AMO |
| `dist/saatpilot-botanical-synonyms-firefox.xpi` | Firefox AMO, same bytes as the zip |
| `dist/saatpilot-botanical-synonyms-thunderbird.xpi` | Thunderbird Add-ons |
| `dist/safari/` | Input for the Safari converter (not a store zip) |
| `dist/chrome`, `dist/edge`, `dist/firefox` | Unpacked folders |

The Edge zip matches the Chrome zip. Store rules differ, so each archive is produced separately. Build output and `node_modules/` are gitignored.

Refresh the committed genus snapshot with `npm run refresh-genera` (Catalogue of Life, keyless). Replace the placeholder icons by editing `extension/icons/icon16.png`, `icon32.png`, `icon48.png` and `icon128.png`, then build again. `npm run icons` redraws the green placeholder.

### Tests

```bash
npm test
```

Tests cover binomial and trinomial detection, author citations, hybrids, false positives (`Google Chrome`, `Rosa parks`, `Click here`), DOM marking that does not change the page text, and the mutation observer. API tests use recorded responses, not the network.

## Store submission

Do not upload a package until a person has reviewed the listing. This repository does not publish to any store.

### Chrome Web Store

1. Sign in to the [Chrome Web Store developer console](https://chrome.google.com/webstore/devconsole).
2. Upload `dist/saatpilot-botanical-synonyms-chrome.zip`.
3. Use the name **SaatPilot botanical synonyms**. The short description comes from `_locales`. English is `default_locale`. German, French, Spanish, Italian and Dutch are included. Paste the listing texts from `docs/store-listings/`.
4. On the privacy form, state that the extension reads page text locally to find scientific names, and that a click sends only that scientific name to `api.catalogueoflife.org` and `api.gbif.org`. It is not used for advertising and it is not sold. There is no user account.
5. Justify the host permissions with those two API calls. Justify the content script with local name detection on `http` and `https` pages.
6. Add screenshots from `docs/screenshots/` if you want them on the listing.

### Edge Add-ons

1. Sign in to [Microsoft Partner Center](https://partner.microsoft.com/dashboard/microsoftedge/overview).
2. Create a new extension and upload `dist/saatpilot-botanical-synonyms-edge.zip`.
3. Answer the same privacy questions as for Chrome. Edge uses the Chromium manifest. A public listing is coming soon.

### Firefox AMO

1. Sign in to [addons.mozilla.org](https://addons.mozilla.org/developers/).
2. Submit `dist/saatpilot-botanical-synonyms-firefox.zip`.
3. The extension id is `botanical-synonyms@saatpilot.de`.
4. For the data-collection questions: page text is processed on the device; the scientific name is sent to Catalogue of Life and GBIF only after a click; results are cached in `storage.local`. The extension does not collect telemetry. The Firefox manifest sets `browser_specific_settings.gecko.data_collection_permissions.required` to `["none"]`, `strict_min_version` to `140.0`, and `gecko_android.strict_min_version` to `142.0`.

### Thunderbird

1. Sign in to [addons.thunderbird.net](https://addons.thunderbird.net/developers/).
2. Submit `dist/saatpilot-botanical-synonyms-thunderbird.xpi` (also copied to `release/1.1.0/`).
3. The add-on id is `botanical-synonyms-tb@saatpilot.de`. It is not the Firefox id.

### Opera

Opera uses the Chromium package (`dist/saatpilot-botanical-synonyms-chrome.zip`) in the [Opera add-ons](https://addons.opera.com/) submission flow.

### Safari

Safari needs macOS with Xcode. The converter wraps `dist/safari` (the Chromium MV3 package) in an app:

```bash
npm run build
xcrun safari-web-extension-converter dist/safari \
  --project-location Safari \
  --app-name "SaatPilot botanical synonyms" \
  --bundle-identifier de.saatpilot.botanical-synonyms \
  --swift \
  --no-open \
  --no-prompt
```

Open the generated Xcode project and run the macOS app. In Safari, enable unsigned extensions from the Develop menu while testing, then turn the extension on. App Store distribution needs an Apple Developer account and the wrapper app. After conversion, confirm the host permissions for `api.catalogueoflife.org` and `api.gbif.org` are still present.

## Why these sources

Catalogue of Life resolves older names to the current accepted name. `Lycopersicon esculentum` comes back as a synonym of `Solanum lycopersicum`, with the synonym list. GBIF's name matcher often stops at the genus for that same name, so it is not the primary synonym source. GBIF's vernacular-name list is the better one for English common names (`Tomato`, `Catnip`, `Winged bean`), so the extension uses both. Plants of the World Online was not used: the Kew site is behind a bot wall and does not offer a stable keyless API. World Flora Online's public site is a name-matching page, not a small keyless JSON API; Catalogue of Life already carries that plant backbone.

A variety such as `Solanum lycopersicum var. cerasiforme` may be treated as a synonym of the species. The popover shows that accepted name and its status.

## Limits

- The genus must be in the snapshot, and the epithet must be a lowercase Latin-style word. All-caps names are ignored.
- Names split across inline tags are detected. Names split by a block boundary are not.
- Iframes are not scanned, so a large page does not parse the genus list once per frame.
- Some English words that are also epithets (`major`, `album`, `officinalis`) are still highlighted when the genus is a real plant genus.
- New content is picked up with a `MutationObserver`, and scanning yields so large pages stay usable.

## License

The extension code is MIT. See `LICENSE`. Taxonomy data stays under the licenses of Catalogue of Life and GBIF.
