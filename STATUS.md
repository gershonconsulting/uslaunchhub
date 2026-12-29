# uslaunchhub.com status
Last updated: 2026-12-29

**What it is:** lead site of Gershon Consulting for international companies (over $1M sales, under 20 people) that want US customers. Plain HTML, no framework.
**Build:** edit `build/content.py` (guides, articles, DE/IT/ES pages) or `build/countries.json`, then `python3 build/build.py`. Never edit a generated page by hand, except new files in `articles/<lang>/`.
**Deploy:** merge to `main` = GitHub Pages. `uslaunchhub.com` must point to GitHub Pages at Tierra.net for this to be public.
**MCP:** `mcp/` = Supabase edge function `uslaunchhub-mcp` (project radar), no sign-in, read only. Test: `sh mcp/test.sh <address>`. Redeploy it when `mcp/data.json` changes.

## Done
- ✅ 2026-12-29 New design, logo, 10 focus-country guides, 3 articles, DE/IT/ES pages, readiness check, partners page
- ✅ SEO: titles, descriptions, canonicals, structured data, sitemap, robots.txt, llms.txt, share image
- ✅ MCP server live and tested
- ✅ Demo pages with an invented client, unverified "98% success" claims and unverifiable testimonials removed; old addresses redirect

## Open
- ❌ DNS: the domain still points to the old Genspark copy. Needs A records 185.199.108.153, .109.153, .110.153, .111.153 and www CNAME gershonconsulting.github.io, then "Enforce HTTPS" in GitHub Pages
- ❌ hello@uslaunchhub.com cannot receive mail: the domain has no mail record. The site uses olivier@gershonconsulting.com
- ❌ After DNS: Google Search Console and Bing, submit the sitemap
- ❌ Social posts written, waiting for Olivier's OK

## Country focus (from GC Pipeline, 2026-12-29)
UK, Germany, Netherlands, Canada, Italy, Spain, Switzerland, South Korea, Israel, Slovakia. France, Poland, Ukraine: page kept, not promoted. Russia: removed.
