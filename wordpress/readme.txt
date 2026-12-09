=== SaatPilot Botanical Synonyms ===
Contributors: saatpilot
Tags: botany, plants, gardening, taxonomy, glossary
Requires at least: 6.0
Tested up to: 7.1
Requires PHP: 7.4
Stable tag: 1.1.0
License: GPLv2 or later
License URI: https://www.gnu.org/licenses/gpl-2.0.html

Click any scientific plant name in your posts to see its accepted name, family, synonyms or English common names.

== Description ==

SaatPilot Botanical Synonyms finds scientific plant names such as *Nepeta cataria*, *Psophocarpus tetragonolobus* or *Mentha × piperita* in your posts and pages and marks them with a subtle dotted underline. When a visitor clicks or taps a name, a small popover shows:

* the accepted scientific name and taxonomic status (accepted, synonym, provisionally accepted),
* the plant family,
* all known synonyms (homotypic synonyms first), or
* the English common names,
* links to the Catalogue of Life and GBIF entries.

Ideal for gardening blogs, seed shops, herb and plant databases, botanical gardens, nurseries and anyone who writes about plants.

**Features**

* Automatic detection based on a built-in list of about 41,500 plant genera from the Catalogue of Life. Detection runs in the visitor's browser, no server load.
* Shortcode `[saatpilot_plant name="Nepeta cataria"]catnip[/saatpilot_plant]` for manual markup, also when automatic markup is off.
* Choose what the popover shows: synonyms, English common names or both. Visitors can switch inside the popover.
* Popover in English, German, French, Spanish, Italian or Dutch (automatic by site language, English fallback).
* Keyboard accessible (Tab, Enter, Escape).
* No account, no API key, no tracking, no cookies. Lookups are cached in the visitor's browser for 30 days.

The plugin is made by [SaatPilot](https://www.saatpilot.de), an online seed shop from Bad Liebenzell, Germany. The same tool is available as a browser extension for Chrome, Firefox, Edge, Opera and Thunderbird. Source code: [github.com/saatpilot/botanical-synonyms](https://github.com/saatpilot/botanical-synonyms).

== External services ==

This plugin connects to two public, free biodiversity APIs to show plant information. No API key is needed.

**Catalogue of Life API** (api.catalogueoflife.org), operated by Catalogue of Life / Species 2000. It is used to match a plant name and to load its accepted name, status, family and synonyms.
Data sent: only the plant name the visitor clicked (for example "Nepeta cataria"). The request is sent from the visitor's browser when the visitor clicks a marked plant name, so the visitor's IP address and browser user agent are visible to the service, as with any web request. Nothing is sent on page load.
How to cite (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/): https://www.catalogueoflife.org/howto/cite
Contact: https://www.catalogueoflife.org/howto/contact

**GBIF API** (api.gbif.org), operated by the Global Biodiversity Information Facility. It is used to load English common (vernacular) names and as a fallback when a name is not in the Catalogue of Life.
Data sent: only the plant name (or the GBIF id of that name) after a visitor clicks a marked plant name, from the visitor's browser, so the visitor's IP address and user agent are visible to GBIF.
Terms of use: https://www.gbif.org/terms
Privacy policy: https://www.gbif.org/privacy-policy

The plugin itself stores no personal data. Lookup results are cached in the visitor's browser (localStorage) for up to 30 days. Please mention these services in your site's privacy policy.

== Installation ==

1. Install the plugin from Plugins → Add New (search for "SaatPilot Botanical Synonyms") or upload the ZIP file.
2. Activate it.
3. Optional: open Settings → Botanical Synonyms to change the content area selector, the popover content, the language or to turn off automatic markup.

== Frequently Asked Questions ==

= Which plant names are detected? =

Binomial names (genus + species epithet), optionally with hybrid sign, subspecies, variety or form and author abbreviations, for example "Brassica oleracea var. capitata L.". The genus must be a known plant genus.

= A name is not detected. What can I do? =

Wrap it in the shortcode: `[saatpilot_plant]Genus species[/saatpilot_plant]`.

= Does it slow down my site? =

The genus list (about 500 KB, cached by the browser) is only loaded on single posts and pages when automatic markup is on. Detection runs after page load and in small chunks. With automatic markup off, only the small popover script is loaded where the shortcode is used.

= Does it work with page builders and block themes? =

Yes. Adjust the CSS selector in the settings if your theme uses a different content container.

= Can I limit automatic markup to some post types? =

Use the filter `spbs_auto_markup_enabled`, for example `add_filter( 'spbs_auto_markup_enabled', function ( $on ) { return $on && is_singular( 'post' ); } );`

== Screenshots ==

1. Plant names are marked with a dotted underline.
2. Popover with accepted name, family and synonyms.
3. Popover with English common names.

== Changelog ==

= 1.1.0 =
* Popover and settings in English, German, French, Spanish, Italian and Dutch. English is the fallback.
* Catalogue of Life citation and contact links updated.

= 1.0.0 =
* First release.

== Upgrade Notice ==

= 1.1.0 =
Adds French, Spanish, Italian and Dutch, and updates the Catalogue of Life links.

= 1.0.0 =
First release.
