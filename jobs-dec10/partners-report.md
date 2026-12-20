# Partners Page: Test and Source Report

Page: https://ari-builds.github.io/netclicks-site-v2-preview/partners.html
Checked: 2026-12-20. Live returned HTTP 200.

## Offer terms

Per the task brief and the written-agreement requirement on the page:
- 20% of the client's setup fee.
- 20% of NetClicks' share of closed leads for months 1 to 12.
- 10% of NetClicks' share of closed leads after month 12.
- Every rate set in a written agreement before any work starts.

The illustrative example uses the site's published offer numbers, verified in `revshare.html` (200 on the preview site): $1,500 setup and 7.5% of jobs the client closes. Arithmetic: $1,500 x 20% = $300; $12,000 x 7.5% = $900; $900 x 20% = $180; total $480. The page labels it as an example for illustration.

## Site gate

Command run from the site repo root: `npx playwright test --reporter=line`
Result: 8 passed, 4 skipped (15.1s). Each viewport test is guarded to its matching project so the WebKit capture runs in real WebKit and the Chromium capture in Chromium; the other project records a skip. Reveal replay runs in both projects.

Partners checks:
- WebKit 390px and Chromium 1440px: no console errors, no page errors.
- Hero, Three steps, each step heading, offer terms (20% setup, 20% first 12 months, 10% after month 12), written-agreement section, Example month, Questions and FAQ visible.
- Icon kit: every `svg.ic use` resolves to a defined `symbol` (more than 8 icons); no emoji characters in the file.
- Nav highlights Partners (`a.on`).
- Mobile menu opens and closes.
- Under reduced motion, every `.rv` element renders at opacity 1 (no blank sections).
- Reveal animation replay test: `.faq.rv` gains `in` in view, loses `in` when scrolled fully out, and regains `in` on re-entry.
- Mobile partner CTA stacks at 390px (no squeezed heading next to the button); verified in the fresh screenshot.
- No em dash or en dash in the page source.

Screenshots (full page, under the 16000px limit):
- `jobs-dec10/partners-webkit-390.png` (390 x 7335, real WebKit, scale css)
- `jobs-dec10/partners-chromium-1440.png` (1440 x 4792)

## Link check

All href/src links returned HTTP 200 with curl (see siteV2finish-report.md for the full list). mailto links open a mail client; the two bare preconnect hints are not fetched by browsers.
