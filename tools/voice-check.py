#!/usr/bin/env python3
"""The voice check.

Fails on an em dash, a word from the AI lexicon, or a banned sentence shape.
Scans the site, the docs, and the root pages. Exit 1 on a failure.

Usage:
  python3 tools/voice-check.py [paths...]
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_PATHS = ["site", "docs", "ventures", "README.md", "STATUS.md", "EXPERTS.md", "RUN.md"]
SKIP_DIRS = {".git", "node_modules", "assets"}
# The voice doc quotes every banned word on purpose, so it is never scanned.
SKIP_FILES = {"VOICE.md"}

LEXICON = [
    "deliver", "tapestry", "testament to", "seamless", "robust", "leverage",
    "unlock", "elevate", "foster", "navigate", "landscape", "realm", "harness",
    "cutting-edge", "game-chang", "revolutioniz", "empower", "holistic",
    "myriad", "synergy", "paradigm",
]

SHAPES = [
    r"it'?s not just\b.{0,80}\bit'?s\b",
    r"\bmore than just\b",
    r"\bwhen it comes to\b",
    r"\bat the end of the day\b",
    r"\bin today'?s fast-paced\b",
    r"let'?s dive in",
    r"the possibilities are endless",
    r"\bnot only\b.{0,60}\bbut also\b",
]

TAGS = re.compile(r"<(script|style)[^>]*>.*?</\1>|<[^>]+>", re.S | re.I)


def visible(text):
    return re.sub(r"\s+", " ", TAGS.sub(" ", text))


def files(paths):
    for entry in paths:
        path = entry if os.path.isabs(entry) else os.path.join(ROOT, entry)
        if os.path.isfile(path):
            if os.path.basename(path) not in SKIP_FILES:
                yield path
            continue
        for base, dirs, names in os.walk(path):
            dirs[:] = [name for name in dirs if name not in SKIP_DIRS]
            for name in sorted(names):
                if name in SKIP_FILES:
                    continue
                if name.endswith((".html", ".htm", ".md")):
                    yield os.path.join(base, name)


def scan(path):
    with open(path, encoding="utf-8", errors="ignore") as handle:
        raw = handle.read()

    text = visible(raw)
    low = text.lower()
    failures = []

    if "\u2014" in raw:
        failures.append("%d em dash(es)" % raw.count("\u2014"))

    hits = []
    for word in LEXICON:
        tail = "" if word.endswith(("chang", "revolutioniz")) else r"\b"
        if re.search(r"\b" + re.escape(word) + tail, low):
            hits.append(word)
    if hits:
        failures.append("AI lexicon: " + ", ".join(sorted(set(hits))))

    for shape in SHAPES:
        match = re.search(shape, low)
        if match:
            failures.append('shape: "%s"' % match.group(0)[:60])

    return failures, text


def main():
    paths = sys.argv[1:] or DEFAULT_PATHS
    checked = 0
    failed = 0

    for path in files(paths):
        checked += 1
        problems, _ = scan(path)
        if problems:
            failed += 1
            print("FAIL %s" % os.path.relpath(path, ROOT))
            for problem in problems:
                print("     %s" % problem)

    print()
    print("%d files checked. %d with voice failures." % (checked, failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
