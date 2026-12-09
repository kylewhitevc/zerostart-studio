# Desk Cover: the second venture

The first venture sells one site and gets paid once. This one gets paid every month for work the studio already does well: writing in a property's own voice, to a short deadline, under a measure.

The case below is written to be attacked. Every number is either cited or marked as a placeholder that the owner must replace.

## The opportunity in one line

A small stay loses bookings because the reply comes late, and the host cannot watch an inbox all day. We watch it, we answer as the property, and we get paid per property per month.

## Why the door is open

- Airbnb counts the share of new inquiries answered within 24 hours over the last 30 days. Superhost needs 90% of new messages answered within 24 hours. Source: Airbnb help articles 430 and 2414, read 9 December 2026.
- Airbnb expects a reply within one hour near check-in and during a stay, and within 12 hours for other stay messages. Source: Airbnb help article 2895, read 9 December 2026.
- Vrbo treats a reply after 24 hours as no reply, and a booking request that gets no reply is declined automatically. Source: Vrbo help, responsiveness metrics, read 9 December 2026.
- The alternative costs more than we ever will. Airbnb's single fee is 15.5% for most hosts, and Vrbo charges 12% from 29 October 2026. Source: Booked News platform fee comparison, 9 October 2026. Booking.com publishes no standard rate.

Read those together and the buyer's problem is not "a nicer inbox". It is a ranked number with a booking attached to it, and a request that dies on its own if nobody answers. One saved booking pays for months of cover.

## The buyer

One owner. Two to six properties. No staff on the desk, or one cleaner who also takes messages. The rate is high enough that a lost week matters.

We do not need a new channel to find them. The register already holds the surfaces:

| Row | Surface | Why it fits this venture |
|---|---|---|
| `o03` | Airbnb host community | Hosts already asking about response rate and late messages |
| `o04` | r/AirBnBHosts | Owners naming the inbox as the job they hate |
| `o06` | Host accounts, shortlisted by eye | Small set of properties with a voice worth keeping |
| `o07` | Lodgify partner list | Hosts who already pay for software, so they pay for service |
| `o08` | OwnerRez marketplace | Owners running real money through one system |
| `o09` | Hospitable partner list | Hosts who tried automation and still need a person |

The first fifty buyers come from two of those rows, counted by hand. That count is the market size until a real one exists.

## What we sell

| Item | What the host gets |
|---|---|
| Cover window | Every guest message answered within 30 minutes, 07:00 to 21:00 property time, every day |
| The answer book | A written set of answers for the property: arrival, access, house rules, parking, the local questions guests always ask. Built in week one |
| Voice | Replies in the property's own words. The studio is never named to a guest |
| Escalation | Anything about money, damage, refunds, safety or a complaint goes to the host within 15 minutes, with a suggested reply |
| The record | A weekly table of first reply times and messages handled |

Not in scope: rate changes, refunds, damage claims, phone calls, cleaner dispatch, and any hour outside the window. A service that says what it does not do is the only service that can hold a reply time.

## The numbers

Nothing here is a market price. The table holds the inputs, and the owner sets the ones marked owner.

| Input | Symbol | Placeholder | Who sets it |
|---|---|---|---|
| Guest messages per property per month | M | 60 | Measure from a pilot inbox in week one |
| Minutes per message | T | 3 | Measure in week one (one message in five takes longer) |
| Hours per property per month | H | M x T / 60 = 3.0 | Calculated |
| Responder cost per hour | R | 25 | Owner |
| Price per property per month | P | 225 | Owner, and never below 3 x C |
| Cost per property per month | C | H x R = 75 | Calculated |
| Fixed cost per month | F | 600 | Owner (tooling, bookkeeping, oversight) |

Then:

```
gross margin per property = P - C        = 150   (67%)
break-even properties      = F / (P - C) = 4
```

Price sensitivity, same cost:

| Price | Margin per property | Properties to break even |
|---|---|---|
| 149 | 74 | 9 |
| 225 | 150 | 4 |
| 299 | 224 | 3 |

Capacity is the real constraint. One responder at 120 hours a month covers 40 properties. At 225 that is 9,000 a month of revenue, 3,000 of cost, and 6,000 of contribution. The studio adds a responder before it adds a channel.

The case turns on three measured facts, and none of them is known yet: M, T and the price a host will say yes to. Week one exists to measure the first two. The first ten conversations exist to find the third.

## Why this holds

- The answer book is the asset. Week one costs us the most, and every week after it the property is cheaper to run and harder to leave.
- The record is the proof. A host can see first reply times instead of trusting a claim.
- Voice is the difference from software. A tool sends a template. We send the answer this guest asked for, in the property's words.
- The same words sell the first venture. A host who trusts us with the inbox trusts us with the booking page.

## Risks, and the rule that answers each

| Risk | Rule |
|---|---|
| Guest data in our hands: names, dates, door codes | A written agreement names who is responsible for what, and the door codes stay with the host. No guest data leaves the tools the host already uses |
| A missed check-in message costs the client a stay | Two missed windows in a month means a service credit, given without an argument |
| Platform access | The host invites the studio as a co-host. No shared passwords, ever |
| Winter, and a host who pauses | Pause, not cancel. One message, and the answer book stays on file |
| A price the buyer will not pay | Cut scope to the answer book plus the evening window, and test again. Do not cut the reply time |
| It reads as a call centre | One responder per property group, the same person every week, named to the host |

Kill rule: ten hosts say no at the floor price, and the venture goes back to this file before another message is sent.

## The first fourteen days

| Day | Work | Proof at the end |
|---|---|---|
| 1 to 2 | Count named properties in `o03` and `o08`. Fifty names, with a URL each | The list exists |
| 3 to 5 | Pick one property. Write the answer book for free, and cover its inbox for fourteen days | A signed pilot, no money |
| 6 to 9 | Log every first reply time. Answer in the property's voice | A table of real reply times |
| 10 to 12 | Show the host the table. Ask for the price | One yes or one no, written |
| 13 to 14 | Write the result here, and the next unit into `EXPERTS.md` | Cause, change, proof, risk, next |

The pilot is the whole test. If the reply time does not beat the host's own, there is no venture, and the file says so.

## What forks from here

One branch per seat, the same way the first venture works.

| Branch | Carries |
|---|---|
| `venture/desk-cover` | This case, and the decision line |
| `cover/cro` | The offer sheet, the price floor, the pilot agreement |
| `cover/cto` | The answer book format and the reply-time record |
| `cover/clo` | The data agreement and the privacy line for a guest |
| `cover/growth` | The first fifty names, and the first ten messages |

The seat that wins is Head of Growth, with CLO second, because the data agreement is the gate that decides whether the pilot can start.

## The decision this asks for

One yes or one no: run the fourteen-day pilot on one property, at no charge to the host, inside the studio's own tools.

The spend is zero. The exposure is one responder's hours and one written agreement. Everything else waits for the reply-time table.
