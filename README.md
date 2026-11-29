# ZEROStart Studio

Direct booking sites for luxury short-stay hosts.

**Tagline:** Book the host. Skip the fees.

**State:** site built, public URL not yet published. $0 earned.

## What is in here

| Path | What it is |
|---|---|
| `site/` | The public site. Static pages, no build step, no trackers. |
| `docs/` | How the studio runs: model, offer, voice, identity, launch, measurement, decisions. |
| `ops/` | The search register and its scoring tool. |
| `tools/` | The checks that gate a push. |

## Run the site

```sh
python3 -m http.server 3000 --directory site
```

Then open `http://localhost:3000`.

## Check before a push

```sh
python3 tools/voice-check.py
python3 tools/check-site.py
python3 tools/score.py
```

`voice-check.py` and `check-site.py` must exit 0. `score.py` prints the ranked search list.

## Read next

`STATUS.md`, then `docs/OPERATING-MODEL.md`, then `docs/SEARCH-LOOP.md`.

## Branches

Each seat works on its own branch. One branch, one deliverable, easy to review.

| Branch | Seat | What it carries |
|---|---|---|
| `desk/ceo` | Chair | Operating model, decisions, status |
| `desk/cmo` | CMO | Voice, design system, home and studio pages |
| `desk/cro` | CRO | Offer, price framing, checkout path |
| `desk/data` | Chief Data | Search register, scoring, measurement |
| `desk/cto` | CTO | Site build, deploy workflow, link checks |
| `desk/clo` | CLO | Terms, privacy, refunds |
| `desk/ciso` | CISO | Identity rules, leak check, voice check |
| `desk/growth` | Head of Growth | Channels, launch, the weekly loop |

## Rules

- Anonymous brand. No owner name, face, family name, employer, or personal account in public copy or a public URL.
- No em dashes, no triads, no AI lexicon. `tools/voice-check.py` must exit 0.
- Nothing publishes, sends, or spends without the owner's yes.
- One owner, one deadline, one proof. "Worked on" is not a status.
- Do not invent market data, prices, quotes, testimonials, or press.

## Links

The public URL goes here the day it is approved.
