# Search loop

The studio needs three qualified conversations open at all times, so that a build is always next. This is the loop that keeps them there. It runs every week, whether or not there is work in the shop.

## Where work comes from

Four sources. Each one goes in the register with the exact surface, so the next person does not have to rediscover it.

1. **Owned.** The store list, the site, anyone who has already paid for something. Cheapest conversation to open, and the only one with no gate.
2. **Host communities.** Forums and groups where hosts talk about fees, calendars and bookings. Free to read, gated to post.
3. **Partner directories.** Tools a host already runs, and the agencies and consultants listed beside them.
4. **Local tourism.** Regional boards, destination marketing lists, and the people who run them.

Paid channels go in the register too, marked as spend. They are not used without the owner's yes.

## The weekly loop

Ninety minutes, Monday, in this order.

| Step | What | Minutes | Output |
|---|---|---|---|
| 1 | Refresh the register: check every entry, add two new ones | 15 | `ops/opportunities.csv` updated |
| 2 | Score it | 2 | `python3 tools/score.py` |
| 3 | Pick the top three that are not gated | 8 | Three names on the Monday line |
| 4 | Act: one message per name, in the host's language, no pitch deck | 50 | Three sent, logged |
| 5 | Log the outcome and the gate | 15 | Register status moved |

The loop is done when three messages exist that did not exist before. Reading is not the loop.

## Gates

Every surface has a gate. The gate decides who can open it.

| Gate | Meaning | Who acts |
|---|---|---|
| `none` | Public, no account | Any seat |
| `account` | Needs a login that already exists | Any seat, with the owner's existing account |
| `captcha` | Signup is captcha gated | Nobody retries. Mark it and move on |
| `spend` | Costs money | Owner |
| `application` | Requires an application or a call | Growth drafts, owner sends |

A gate is not a reason to stop searching. It is a reason to route the row to the right person and take the next row.

## Scoring

Four inputs, one to five each, weighted:

| Input | Weight | The question |
|---|---|---|
| Fit | 35% | Is this a host with a property worth a site? |
| Cash speed | 30% | How fast can this become a deposit? |
| Proof | 20% | Can we show the work to this host without inventing anything? |
| Risk | 15% | Identity, legal, or reputational exposure. Five is worst |

`score = fit*0.35 + cash*0.30 + proof*0.20 + (6-risk)*0.15`

Verdicts:

- **4.0 and up:** pursue this week.
- **3.2 to 3.9:** queue for next week.
- **Below 3.2:** park, or drop after two cycles at that score.

The numbers are judgments, not market data. They are written by the seat that owns the row and they are allowed to be wrong. What is not allowed is a row with no URL and no date.

## Every fourth week

The review, not the loop.

- Drop every channel that produced no reply in three cycles.
- Add two surfaces nobody has tried.
- Read the four counts in `docs/MEASUREMENT.md` and cut the channel that produced the most work for the least reply.

The register is allowed to shrink. A short list of live surfaces beats a long list of dead ones.

## What the loop is not

It is not a scraper, and it does not mass-send. Three messages a week, written by a person who read the property page first. That is the whole advantage a studio has over a mail merge.
