# TYPO3 extension (saatpilot_synonyms)

* **Name check (5 Dec 2026):** extension key `saatpilot_synonyms` (page/API 404 on extensions.typo3.org, so apparently free; the key is only reserved once registered), composer name `saatpilot/typo3-botanical-synonyms` free on Packagist.
* **Account:** TYPO3.org account (https://my.typo3.org -> register, email confirmation). No GitHub login. Then https://extensions.typo3.org -> log in -> "My extensions" -> register key `saatpilot_synonyms`.
* **Upload:** `typo3_tailor` (CLI) with an access token (https://extensions.typo3.org/my-access-tokens/create, scope `extension:write`) or the web upload ("Upload" next to the key) using `saatpilot_synonyms_1.1.0.zip`. A TER upload needs a comment ("release notes").
* **Review:** none for TER upload (automated checks only, live in minutes). Composer users should additionally get the extension from Packagist (needs its own repo, see packagist/PUBLISHING.md); TER is the listing + classic-mode channel and carries the author backlink.
* **Rebuild zip:** `typo3/saatpilot_synonyms/build.sh` (bundles the `php/` library). The 1.1.0 archive committed for upload is `release/1.1.0/saatpilot_synonyms_1.1.0.zip`.
* **Tests done:** installed into real TYPO3 13.4 (SQLite) and 12.4.45: extension setup OK, plugin form (POST, Extbase), fixed-name plugin via FlexForm, `<sp:synonyms>` ViewHelper, live results.
* **License:** MIT in `composer.json` / `LICENSE` (TER accepts MIT; TYPO3 core itself is GPL, MIT is compatible).
