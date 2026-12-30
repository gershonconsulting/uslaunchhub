# Publishing articles on uslaunchhub.com

Articles live in `/articles/<lang>/<slug>.html` (lang = en, fr, es, de, it, pt).
The hub is `/articles/index.html`; the page template is `/articles/_template.html`.

## To publish an article
1. Copy `articles/_template.html` to `articles/<lang>/<slug>.html`.
2. Replace every `{{PLACEHOLDER}}`: LANG, SLUG, TITLE, DESCRIPTION, DATE (YYYY-MM-DD),
   BODY_HTML (plain p / h2 / ul / ol / table / strong / em / a), CTA_HEADING, CTA_TEXT, CTA_BUTTON.
   Every article must link to https://www.gershonconsulting.com and the calendar CTA (already in the template).
   For translations, add one `<link rel="alternate" hreflang=...>` line per language version.
3. Run `python3 build/build.py`. It adds the article to `articles/index.html`, the home page, `sitemap.xml` and `llms.txt`.
   If you cannot run it, add a card by hand between `<!-- ARTICLES:<lang>:START -->` and `<!-- ARTICLES:<lang>:END -->`
   (newest first): `<li><a href="<lang>/<slug>.html"><strong>TITLE</strong>One-line summary</a></li>`
4. Check that the URL is in `sitemap.xml`.
5. Commit to `main`. Deployment is automatic: GitHub Pages serves main directly (CNAME file in repo).
6. Check the live URL returns 200.

Topic rule (2026-12-30): this site is for people who want to move to the US. Articles about US sales for companies do not belong here.
