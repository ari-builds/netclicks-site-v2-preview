# Giving Back Page: Test and Source Report

Page: https://ari-builds.github.io/netclicks-site-v2-preview/giving-back.html
Checked: 2026-12-20. Live returned HTTP 200.

## Site gate

Command run from the site repo root: `npx playwright test --reporter=line`
Result: 8 passed, 4 skipped (15.1s). Each viewport test is guarded to its matching project so the WebKit capture runs in real WebKit and the Chromium capture in Chromium; the other project records a skip. Reveal replay runs in both projects.

Giving Back checks:
- WebKit 390px and Chromium 1440px: no console errors (ignored CSP warning from the Google News publisher script), no page errors.
- Hero, Three programs, program cards, Local sponsors, Westford, Tyngsborough and Academy of Notre Dame are visible.
- Program links return 200: free-filipino-business-sites, local-sponsor-sites, mailto nonprofit request.
- Apply section and "Nonprofits: email" text are visible; Nonprofit apply button has a working mailto href.
- Icon kit: every `svg.ic use` resolves to a defined `symbol` in the inline sprite (more than 15 icons); no emoji characters anywhere in the file.
- Mobile menu opens via `.nc-burger` and closes via `.nc-menu__close`.
- Under reduced motion, every `.rv` element renders at opacity 1 (no blank sections).
- Reveal animation replay test: `.apply.rv` gains `in` in view, loses `in` when scrolled fully out, and regains `in` on re-entry.
- No em dash or en dash in the page source.

Screenshots (full page, under the 16000px limit):
- `jobs-dec10/giving-back-webkit-390.png` (390 x 6824, real WebKit, scale css)
- `jobs-dec10/giving-back-chromium-1440.png` (1440 x 4336)

## Sources checked with curl

- https://ari-builds.github.io/free-filipino-business-sites/ (200): free sites for Filipino-owned businesses in the US and Canada; $0 to build; domain about $12 a year paid to the domain company in the owner's name; bakery, store, salon, kitchen or contracting crew; hosting free while the site is up; optional Local SEO, AI search visibility and review requests by text; no contract; owner owns the site.
- https://ari-builds.github.io/local-sponsor-sites/ (200): Scott's Tree & Landscape, Turf King Landscaping, MacCo Services, Jamesco Development; local businesses that support Westford and Tyngsboro.
- https://www.notredameacademy.org/ (200): Academy of Notre Dame, Tyngsborough, MA.
- Program scope (Filipino-owned, Massachusetts businesses, MA/Asian-led/high-school-led nonprofits) comes from the task brief and the prior version of this page in the site repo history.

## Link check

All href/src links on both tested pages returned HTTP 200 with curl (see siteV2finish-report.md for the full list). The two exceptions are the intentionally skipped bare preconnect hints (fonts.googleapis.com, fonts.gstatic.com) and mailto links, which open a mail client.
