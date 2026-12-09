# Launch

The site is built. This is the order in which it goes public, and the things that must be true first.

## Gates

A gate is passed or it is not. Nothing on this list is a nice-to-have.

| Gate | Owner | Done when |
|---|---|---|
| Host | CTO | A URL resolves to the site over HTTPS |
| Checkout | owner | `checkoutUrl` in `site/assets/js/config.js` is a real product page |
| Inbox | owner | `email` in the same file is a real address that a person reads |
| Legal | CLO | Terms, privacy and refunds match the checkout |
| Copy | CISO | No page names a person, an employer, or another property |
| Voice | CMO | `tools/voice-check.py` exits 0 |
| Links | CTO | `tools/check-site.py` exits 0 |

Until the host and checkout gates pass, the booking buttons render disabled with a visible note. That is deliberate. A button that takes a host nowhere is worse than a button that says it is not ready.

## Order of work on the day

1. Set the two values in `site/assets/js/config.js`. One commit.
2. Run the three checks. One command.
3. Publish. Check the live URL in a browser, on a phone, with the network throttled.
4. Send the first ten messages. Not a list. Ten properties read by a person, one message each.
5. Write the launch line in `STATUS.md`: the URL, the time, the count sent.

## The first ten

Ten hand-picked hosts, not a list of a thousand. Pick properties that already have a name, a photograph style, and a rate that suggests they can pay for a site. The register in `ops/opportunities.csv` holds the surfaces. The names go in the Monday line, not in this file.

## What to say

The message a host reads first, in the voice rules, no attachments:

> You run a house with a name. The booking page should carry it.
>
> I build direct booking sites for stays like yours. The guest picks dates on your page, pays a deposit to you, and the date closes in your calendar. No marketplace in the middle.
>
> If it is useful, I can send the page plan for your property. One page, no call needed.

Then stop. A second message is sent only after a reply, or after a week with no reply, once.

## The community post

Where a surface allows a post rather than a message, use the same body, plus one line about what the studio is:

> ZEROStart Studio builds direct booking sites for luxury stays. One property at a time.

No link drops into a group that has not asked for one. No "check out my site" post. Answer a question about direct booking with something useful first. The link is in the profile for whoever wants it.

## After launch

- Day 1: check the form end to end with a test booking. Log the confirmation.
- Day 7: read the four counts. If no conversation is open, the message was the problem, not the market.
- Day 30: decide on one paid surface, with the owner, or none.

## What is not launched

The store, the newsletter, and the dev.to drafts stay where they are until this page has one paying host. One channel at a time is the whole strategy.
