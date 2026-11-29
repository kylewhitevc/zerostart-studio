#!/usr/bin/env python3
"""Rank the search register.

Usage:
  python3 tools/score.py [path/to/opportunities.csv]

Reads the register, applies the weights in docs/SEARCH-LOOP.md, and prints
the ranked list plus every row that needs the owner. No dependencies.
"""

import csv
import os
import sys

WEIGHTS = {"fit": 0.35, "cash": 0.30, "proof": 0.20, "risk": 0.15}
GATES_FOR_OWNER = {"captcha", "spend", "application"}
SHIPPED_FROM = {"queued", "active"}

DEFAULT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "ops", "opportunities.csv")


def score(row):
    fit = int(row["fit"])
    cash = int(row["cash"])
    proof = int(row["proof"])
    risk = int(row["risk"])
    return (fit * WEIGHTS["fit"]
            + cash * WEIGHTS["cash"]
            + proof * WEIGHTS["proof"]
            + (6 - risk) * WEIGHTS["risk"])


def verdict(value, status):
    if status == "blocked":
        return "blocked"
    if status == "parked":
        return "parked"
    if status == "done":
        return "done"
    if value >= 4.0:
        return "pursue"
    if value >= 3.2:
        return "queue"
    return "drop"


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT

    try:
        with open(path, newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
    except OSError as error:
        print("cannot read register: %s" % error)
        return 1

    if not rows:
        print("register is empty: %s" % path)
        return 1

    ranked = sorted(rows, key=lambda row: score(row), reverse=True)

    print("%-5s %-9s %-5s %-20s %-34s %s"
          % ("id", "verdict", "score", "surface", "gate", "next"))
    print("-" * 104)

    for row in ranked:
        value = score(row)
        print("%-5s %-9s %-5.2f %-20s %-34s %s"
              % (row["id"],
                 verdict(value, row["status"]),
                 value,
                 row["surface"][:20],
                 row["gate"][:34],
                 row["next_action"][:44]))

    owner_rows = [row for row in ranked
                  if row["status"] == "blocked"
                  or (row["gate"] in GATES_FOR_OWNER
                      and row["status"] in SHIPPED_FROM)]

    print()
    print("%d rows. %d need the owner before a seat can act." % (len(ranked), len(owner_rows)))

    for row in owner_rows:
        print("  owner: %s (%s), %s" % (row["surface"], row["gate"], row["next_action"]))

    stale = [row for row in ranked if not row["last_checked"]]
    if stale:
        print()
        print("%d rows have no check date and cannot be trusted:" % len(stale))
        for row in stale:
            print("  %s %s" % (row["id"], row["surface"]))

    return 0


if __name__ == "__main__":
    sys.exit(main())
