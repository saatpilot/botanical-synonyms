# Joomla Extensions Directory (JED) – assessment only

## Result: possible, but not worth doing now
A Joomla port would be cheap technically: a content plugin (`plg_content_saatpilotsynonyms`) that loads the same JS as the WordPress plugin (`core.js`, `plant-genera.js`, `frontend.js` with a small config). That is roughly 1–2 hours of work. **The JED listing rules are the real hurdle:**

1. **GPL only.** JED lists only extensions licensed GPLv2+ (or compatible). We can reuse the WordPress code, which is already GPL. That is OK.
2. **Download and info page on our own website.** JED needs a dedicated extension page on the developer's site (not just the homepage) with a description, a download link (or a link to GitHub releases), documentation and a support channel. So a page like `https://www.saatpilot.de/joomla-botanical-synonyms` would have to be created in the shop. That is extra work in the shop CMS, but it also gives a strong, followed backlink from JED to a deep URL.
3. **Joomla account + JED profile.** A joomla.org account (https://identity.joomla.org) and a JED developer profile with company data, website and support email.
4. **Joomla 4/5/6 compatibility.** It needs a manifest with an update server (`<updateservers>`). JED requires a working update server. A static XML in the GitHub repo is fine.
5. **Naming.** "Joomla" may not be at the start of the name. "SaatPilot Botanical Synonyms" is fine.
6. **Review.** JED volunteers check listings manually. Waiting times are often 2–8 weeks, and listings get rejected for missing documentation or support links.

## Recommendation
Do Joomla only once there is a landing page on www.saatpilot.de for the tool. One "Botanical Synonyms" page that links all versions (browser, WordPress, Obsidian, QGIS, LibreOffice, Python) would serve Joomla, the LibreOffice "website" field and others at the same time. If Steffen wants that, the content plugin and the JED texts can be built quickly.

## Submission URL (for later)
https://extensions.joomla.org: log in, then go to "Submit Extension" and fill in the listing form (name, category "Site Search / Glossary" or "Content - Glossary", description, links, images, GPL license, Joomla versions).
