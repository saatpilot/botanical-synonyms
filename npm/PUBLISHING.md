# npm (saatpilot-botanical-synonyms)

* **Name check (5 Dec 2026):** `saatpilot-botanical-synonyms` is free (registry 404). Scope `@saatpilot` also unused.
* **Account:** https://www.npmjs.com/signup (username, email, password; email verification). No GitHub sign-up.
* **2FA:** required to publish a new package, either account 2FA (TOTP app or passkey) with `npm publish` asking for the one-time code, or a granular access token with "Bypass 2FA". For CI use trusted publishing (GitHub Actions OIDC) after the first publish.
* **Publish:** `npm login && npm publish --access public` in this folder (`prepack` builds `dist/`). Built tarball for this release: `release/1.1.0/saatpilot-botanical-synonyms-1.1.0.tgz`. Do not publish it to npm from this task.
* **Review:** none, live immediately. The npm profile/package page shows homepage `https://www.saatpilot.de`.
* **Tests:** `npm test` (node:test, 6 tests incl. ESM + CJS; `SAATPILOT_LIVE=1` adds a live API test).
