# Voice

Short, plain, upbeat, pro-builder. Written for a host who has run a property for years and can smell a brochure at ten paces.

## The rules

1. No em dashes. Use a comma, a colon, or a full stop.
2. No triads. Two examples are enough. Three is a tell.
3. No AI lexicon: deliver, tapestry, testament, seamless, robust, leverage, unlock, elevate, foster, navigate, landscape, realm, harness, cutting-edge, game-changing, revolutionise, empower, holistic, myriad, synergy, paradigm.
4. No "it's not just X, it's Y", "more than just", "when it comes to", "at the end of the day", "in today's fast-paced".
5. One concrete specific beats three adjectives. Names, dates, places, numbers, prices, sources.
6. If a fact is not verified, it does not go on the page. A dagger and a source line, or nothing.
7. Read it aloud. If no person would say it, cut it.

## The mechanical check

```sh
python3 tools/voice-check.py
```

It fails on an em dash, a lexicon hit, or one of the banned shapes. It scans `site/`, `docs/`, and the root pages. It cannot see a triad, so a person reads the page before it ships.

## Before and after

**Before:** We deliver a seamless, robust booking experience that unlocks your property's potential.

**After:** Guests pick dates, pay a deposit, and the booking lands with you.

**Before:** It is not just a website, it is a growth engine for your rental business.

**After:** The site takes bookings. That is the job.

**Before:** In today's fast-paced rental landscape, hosts must navigate myriad platforms to stay competitive.

**After:** Most hosts pay a marketplace for every booking. A direct site pays once.

**Before:** Our holistic approach elevates every touchpoint of the guest journey.

**After:** The arrival note, the house rules, and the directions are on the page, so the questions stop arriving at midnight.

## Words this studio uses

host, property, stay, booking, deposit, calendar, rate, page, build, launch, handover, calendar, photograph, guest.

## Words this studio does not use

platform, solution, ecosystem, journey, experience (as a noun for a website), content (as a noun for writing), brand activation, funnel.

## Case

Sentence case for headings. No title case. No all caps except the wordmark and a small label.

## Numbers

A number goes on the page only when it is measured or agreed. No "trusted by hundreds", no "save up to 40%", no invented occupancy figures. The fee a host pays to a marketplace is the host's number to say out loud, not ours.

## Tone on a bad day

If a date moves, say it on the day it is known, in one sentence, with the new date. No apology paragraph. No passive voice. "The launch moves to 14 December. The photography arrived late. Everything else is on track."
