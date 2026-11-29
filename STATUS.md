# Status: ZEROStart Studio

Recorded state: **BUILT, NOT PUBLISHED.**

## What was built

- `site/`: home, the build, studio, terms, privacy, refunds, 404. One design system, two OFL faces, no trackers, no cookie banner.
- `docs/`: operating model, search loop, offer, voice, identity, launch, measurement, decisions.
- `ops/opportunities.csv`: the search register, seeded with real channels and their gates.
- `tools/`: voice check, site check, score.

## Proof

- Site serves locally and every page returns 200. See the run line in this repo.
- `python3 tools/check-site.py` resolves every internal link and image.
- `python3 tools/voice-check.py` exits 0 on the shipped copy.

## What blocks the public URL

The site is finished. The host is not, and the choice of host is an owner call.

| Route | State | Consequence |
|---|---|---|
| GitHub Pages, this repo | Blocked: current plan does not support Pages for a private repository | Needs the repo made public, or a paid plan |
| GitHub Pages, public repo | Available on the free plan | URL would carry the owner's handle, which the identity rule forbids |
| Cloudflare Pages | No account or zone on the connected credentials | Needs an account |
| Hugging Face Space | Available | Publishes under the owner's own name and orgs, which breaks the anonymity rule |
| A new host account | Not created | A new account is an owner decision |

## What blocks checkout

`site/assets/js/config.js` holds two empty strings: `checkoutUrl` and `email`. Until the store link is supplied, the booking buttons render as disabled with a visible "Checkout link pending" note. Nothing else on the site is waiting.

## Next action

One decision from the owner: which host, and the store link. Everything else is ready.
