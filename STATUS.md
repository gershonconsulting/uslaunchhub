# uslaunchhub.com status
Last updated: 2026-12-30

**What it is:** a free guide for PEOPLE who want to move to the US: their options, the best places, help from local authorities, everyday life. It is not a Gershon sales site (Olivier, 2026-12-30). Gershon appears only as publisher in the footer.
**Build:** text in `build/visas.py`, `places.py`, `help.py`, `people.py`, `life.py`; then `python3 build/build.py`. Logo: `build/logo.py`. Images: `build/images.py`. Option rules: `assets/routes.js` (shared with the MCP server).
**Data:** `data/metros.json` and `data/origins.json` from US Census (ACS 2025, 2020-2024) and BEA (2025) through `build/data.py`. Refresh each December.
**Deploy:** merge to `main` = GitHub Pages. Public only once the domain points there.
**MCP:** `mcp/` = Supabase function `uslaunchhub-mcp` (project radar). Test: `python3 mcp/test.py <address>`. It reads `mcp/data.json` from `main` (refreshed hourly), so a merge updates it. Redeploy only when `index.ts` or `routes.js` changes.

## Done
- ✅ 2026-12-30 Rebuilt for people: 9 routes, option finder, 30 places with official data, 20 state and city offices, 14 countries, 12 everyday guides, 3 articles, pages in DE/ES/FR/IT
- ✅ 2026-12-30 Design chosen by Olivier (option 1, "Real America"): real photos, house-with-star logo, Archivo type, new icons, share image, posters. Photos: Carol M. Highsmith, Library of Congress; add more in `assets/photos` + `build/photos.py`
- ✅ MCP server 2.0 with 8 tools

## Open
- ❌ Olivier approved going live on 2026-12-30. DNS at Tierra.net: A records 185.199.108.153, .109.153, .110.153, .111.153, www CNAME gershonconsulting.github.io, then "Enforce HTTPS" in GitHub Pages
- ❌ hello@uslaunchhub.com cannot receive mail (no mail record). The site uses olivier@gershonconsulting.com
- ❌ Search Console and Bing after DNS
- ❌ Social posts wait for Olivier's OK
- ❌ Rules change fast: re-check `build/visas.py` monthly. Next: green card lottery (16 January 2027), consular interview pause, H-1B 2027 dates
- ❌ An immigration attorney should review the option pages before heavy promotion
