#!/usr/bin/env python3
"""Check the static site before it ships.

Verifies every internal href and src resolves to a file, and that each page
carries a title, a description and exactly one h1. Exit 1 on a failure.

Usage:
  python3 tools/check-site.py [site directory]
"""

import os
import sys
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:", "javascript:")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.description = ""
        self.h1 = 0
        self.links = []
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "title":
            self._in_title = True
        if tag == "meta" and values.get("name") == "description":
            self.description = values.get("content", "")
        if tag == "h1":
            self.h1 += 1
        for key in ("href", "src"):
            if key in values:
                self.links.append((tag, values[key] or ""))

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def pages(site_dir):
    for base, dirs, names in os.walk(site_dir):
        dirs[:] = [name for name in dirs if name != ".git"]
        for name in sorted(names):
            if name.endswith(".html"):
                yield os.path.join(base, name)


def main():
    site_dir = os.path.abspath(sys.argv[1] if len(sys.argv) > 1
                               else os.path.join(ROOT, "site"))
    failures = []
    count = 0

    for path in pages(site_dir):
        count += 1
        rel = os.path.relpath(path, site_dir)
        parser = Page()
        with open(path, encoding="utf-8", errors="ignore") as handle:
            parser.feed(handle.read())

        if not parser.title.strip():
            failures.append("%s: no title" % rel)
        if not parser.description.strip():
            failures.append("%s: no meta description" % rel)
        if parser.h1 != 1:
            failures.append("%s: %d h1 elements, expected 1" % (rel, parser.h1))

        for tag, link in parser.links:
            link = link.strip()
            if not link or link.startswith("#") or link.startswith(SKIP_SCHEMES):
                continue
            target = unquote(urlsplit(link).path)
            if not target:
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(path), target))
            if not os.path.exists(resolved):
                failures.append("%s: %s -> %s missing" % (rel, tag, link))

    print("%d pages checked in %s" % (count, os.path.relpath(site_dir, ROOT)))
    if failures:
        for failure in failures:
            print("FAIL " + failure)
        return 1

    print("all internal links resolve, every page has a title, a description and one h1")
    return 0


if __name__ == "__main__":
    sys.exit(main())
