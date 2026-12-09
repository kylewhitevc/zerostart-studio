# ZEROStart Studio

Direct booking sites for luxury short-stay hosts.

**Tagline:** Book the host. Skip the fees.

**Live:** https://kylewhitevc.github.io/zerostart-studio/

## What is in here

| Path | What it is |
|---|---|
| `site/` | The public site. Static pages, no build step, no trackers. |
| `docs/` | How the studio runs: model, offer, voice, launch, measurement, decisions. |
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

`voice-check.py` and `check-site.py` must exit 0. `score.py` prints the ranked search list. The same three run in the publish workflow, so a push that fails them does not reach the site.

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

- The site is the shop window. A page carries the studio name, the tagline, and the property's own name. It carries no person's name, face, family name, employer, or personal account.
- A guest never meets the studio. A guest meets the property.
- No em dashes, no triads, no AI lexicon. `tools/voice-check.py` must exit 0.
- Nothing publishes, sends, or spends without the owner's yes.
- One owner, one deadline, one proof. "Worked on" is not a status.
- Do not invent market data, prices, quotes, testimonials, or press.
- No key, token, or password sits in this repo. The site has no server and needs none.

## Publish

Push to `main`. The workflow checks the voice and the links, then publishes `site/` to Pages. A change is live about a minute later.
