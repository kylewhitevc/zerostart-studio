# Status: ZEROStart Studio

Recorded state: **LIVE. First build available.**

The site: https://kylewhitevc.github.io/zerostart-studio/

## What is live

- The home page, the build page, the studio page, the terms, the privacy page, the refunds page, and a 404.
- One design system, two OFL faces, no trackers, no cookie banner.
- Seven pages, every internal link resolves, one h1 each.

## What runs behind it

- `docs/`: the operating model, the search loop, the offer, the voice, the launch order, the measurement, the decisions.
- `ops/opportunities.csv`: the search register, seeded with twelve real surfaces and the gate on each.
- `tools/`: the voice check, the site check, the scorer.
- `.github/workflows/pages.yml`: checks, then publishes `site/` on every push to `main`.
- `.github/workflows/weekly-loop.yml`: opens the Monday loop issue at 13:00 UTC.

## Proof

Run on `main` at the commit below. Copy the block to re-run it.

```
python3 tools/voice-check.py   -> 16 files checked, 0 failures, exit 0
python3 tools/check-site.py    -> 7 pages, all links resolve, exit 0
python3 tools/score.py         -> 12 rows ranked, exit 0
```

On the public address, 9 December 2026: the seven routes, the stylesheet, both scripts, the favicon and `robots.txt` answer 200. A missing path answers 404 with the studio page. Port 80 answers 301 to HTTPS.

## The one open item

`site/assets/js/config.js` holds two strings, `checkoutUrl` and `email`. When they are set, the booking buttons take a host to the store and the footer answers mail. Until then the buttons render disabled and say the link is pending.

## Next action

Set the two strings in `site/assets/js/config.js`. One commit publishes the change through the workflow.

## The Friday line

```
Week      Conversations  Calls  Deposits  Builds  Spend  Note
```

One row a week. Written in `docs/MEASUREMENT.md` format. The first row lands after the first ten messages.
