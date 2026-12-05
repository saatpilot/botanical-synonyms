# Packagist (saatpilot/botanical-synonyms)

* **Name check (5 Dec 2026):** `saatpilot/botanical-synonyms`, `saatpilot/typo3-botanical-synonyms`: free; vendor `saatpilot` does not exist yet (first submit claims it).
* **Account:** https://packagist.org/register/ (email + password) or "Log in with GitHub". GitHub login also gives the auto-update webhook. 2FA optional (TOTP).
* **Submit:** https://packagist.org/packages/submit, paste the Git URL. **Packagist reads `composer.json` from the repository root; sub-folders of a monorepo are not supported.** So create a dedicated repo, e.g. `https://github.com/saatpilot/botanical-synonyms-php` (content of this folder; `composer.json` `support.source` currently points to `.../botanical-synonyms/tree/main/php`) and a second one for the TYPO3 extension (`saatpilot/typo3-botanical-synonyms`).
* **Review:** none, live in a minute. Tag a release (`v1.0.0`); Packagist then shows version 1.0.0.
* **Tests:** `composer install && vendor/bin/phpunit` (15 tests, passing; `SAATPILOT_LIVE=1` adds a live API test).
