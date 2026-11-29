# Identity

The studio is an anonymous back office. Guests meet each property under the property's own name. Nothing public ties the studio to the owner.

**This file is internal.** If this repository is ever made public, delete it first, along with any other internal file that names the owner. Making the repo public is one of the hosting options in `STATUS.md`, and it publishes every file in here.

## What may appear in public

- The studio name, ZEROStart Studio.
- The tagline: Book the host. Skip the fees.
- The property's own name, on that property's site.
- A public inbox or form that is not a personal address.

## What may never appear in public

- The owner's name, face, family names, or employer.
- A personal username in a public URL, a commit author line on a public repo, or a social handle.
- A link from this studio to any named property or brand in the estate, in either direction.
- Shared analytics, a shared footer, a shared inbox, or a shared tracking pixel.
- A credit line, a portfolio entry, or a case study that names another project.

## The URL problem

A public site needs a public address, and the address is part of the identity.

A `github.io` address built from the owner's account carries the owner's handle. A `hf.space` address carries the owner's name, and the page behind it lists the owner's organisations. Both break the rule above, so neither is acceptable, even though both are free.

The clean answers, in order of preference:

1. A domain owned by the studio, pointed at a static host. Neutral, portable, and the only one a host will remember.
2. A host account in the studio's name, on a subdomain the host gives away for free.
3. A repo made public to reach free Pages, accepted only with the URL risk written down and approved.

Option 3 is the weakest. It publishes the source, it publishes this file, and the address still carries the handle.

## The leak check

Run before any publish:

```sh
python3 tools/voice-check.py
grep -rniE "eredo|mahoning|kyle" site/ && echo "LEAK" || echo "site clear"
```

The grep must print `site clear`. A hit in `site/` is a stop, not a note.

Then check by eye, because a script cannot see these:

- Every photograph on the site is licensed for public use, or is a placeholder that is not shipped.
- No page links to a named property.
- The checkout confirms who receives the money, in the studio's or the host's name, never a personal one.
- The domain's WHOIS privacy is on before the domain is registered.
- No analytics on the page unless the owner asked for one, and then exactly one.

## Secrets

No key, token, or password sits in a file in this repo. The site has no server and needs none. If a payment key is ever needed, it lives in the host's environment settings, never in `site/`.
