# VS Code extension (saatpilot.botanical-synonyms)

* **Name check (5 Dec 2026):** publisher id `saatpilot` is free (marketplace API 404; also free on Open VSX); extension id `saatpilot.botanical-synonyms` free.
* **Account:** Microsoft account (any, can be new) at https://marketplace.visualstudio.com/manage/publishers/ -> "Create publisher", ID `saatpilot`, name "SaatPilot", website https://www.saatpilot.de. The marketplace may ask for an Azure DevOps organisation to be created once (same Microsoft account, free, https://dev.azure.com).
* **Important:** global Azure DevOps PATs were retired on 1 Dec 2026, so `vsce login`/`vsce publish` with a classic PAT no longer works. Two ways:
  1. **Manual upload (simplest):** publisher page -> "New extension" -> "Visual Studio Code" -> upload `release/1.1.0/botanical-synonyms-1.1.0.vsix`. No token needed.
  2. **Automated:** GitHub Actions with Marketplace Trusted Publishing (OIDC policy for the repo/workflow).
* **2FA:** follows the Microsoft account (strongly recommended; sign-in may prompt).
* **Review:** automated malware/secret scan, usually minutes to a few hours. Verified-publisher badge is optional (needs domain verification of saatpilot.de via DNS TXT).
* **Optional second store:** Open VSX (used by VSCodium, Cursor, Gitpod): Eclipse account (https://accounts.eclipse.org, links a GitHub username) + publisher agreement, claim namespace `saatpilot`, `npx ovsx publish botanical-synonyms-1.1.0.vsix -p <token>`.
* **Build/tests:** `npm run package` (vsce, no errors/warnings except the 450 KB data-file note), `npm test` (unit + mocked-vscode), `npm run test:e2e` (real VS Code 1.149 under xvfb with live lookup, passed).
