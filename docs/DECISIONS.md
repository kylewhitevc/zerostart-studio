# Decisions

Newest last. Each entry says what was decided, why, and what it costs to undo.

## D1. The first product is a build, not a template pack

29 November 2026. The studio sells one direct booking site for one property. A template pack would be cheaper to make and impossible to show. A build can be shown on the studio's own site, priced at checkout, and handed over.

Undo cost: low. The page is copy and one checkout link.

## D2. No price on the page until the floor exists

29 November 2026. The page says "quoted per property, fixed before work starts". The number lives at checkout. Publishing a made-up price would break the rule against invented numbers, and a price below the floor is the owner's call.

Undo cost: none. One copy block changes.

## D3. One conversion path

29 November 2026. Page, then checkout. No newsletter, no form that goes nowhere, no lead magnet.

Undo cost: low, but adding a second path needs a reason from the four counts.

## D4. No trackers at launch

29 November 2026. The site ships with no analytics, no pixels, and no cookie banner. If the owner wants numbers, one tool is added and named on the privacy page.

Undo cost: low. Adding one script and one paragraph.

## D5. Fonts served from Google Fonts

29 November 2026. The kit's two OFL faces are linked from the public CDN rather than self-hosted, because the first host may not serve binary files cleanly. The privacy page names the request. Self-host at the permanent host.

Undo cost: low. Two files and four `@font-face` lines.

## D6. The site publishes from this repo, on GitHub Pages

9 December 2026. `site/` is published by `.github/workflows/pages.yml` on every push to `main`, and the repo is public so Pages can run on the free plan. The build is reproducible, the address costs nothing, and a studio domain later is one DNS record and one file.

The address carries the account handle. Read it as the workshop address: the place the work is made, not the shop window. The site itself stays anonymous, and nothing on a page names a person.

Undo cost: low. Serve `site/` from any static host, or point a domain at Pages, and the address changes with the files.

## D7. The bench works in branches

29 November 2026. One branch per seat, one deliverable per branch, named `desk/<seat>`. A reader opens a branch and sees one seat's work next to the base. `main` carries the integrated site.

Undo cost: none. Branches are deleted with one command.

## D8. Checkout and inbox are two strings in one file

29 November 2026. `site/assets/js/config.js` holds `checkoutUrl` and `email`. Everything else is written. Two edits make the site take money.

Undo cost: none.

## D9. The anonymity rule lives in the copy, not in a separate file

9 December 2026. A repo that publishes its own pages should not carry a note about people. The rule that keeps the studio anonymous is written in `README.md` under Rules, and the CISO seat holds it at the gate. A reader gets the rule. The repo holds nothing else.

Undo cost: none.
