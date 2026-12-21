#!/usr/bin/env python3
"""Fetch one page and print a plain-text SEO report. Python 3.9, stdlib only."""
import json
import re
import sys
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

UA = "landing-preflight/0.1 (+local SEO check)"


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.meta = {}      # name or property -> content
        self.canonical = None
        self.outline = []   # (tag, text)
        self.links = []
        self.imgs_total = 0
        self.imgs_no_alt = []
        self.jsonld = []
        self._buf = None    # tag currently collecting text
        self._text = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("title", "h1", "h2", "h3", "script") and self._buf is None:
            if tag != "script" or a.get("type") == "application/ld+json":
                self._buf, self._text = tag, []
        elif tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.meta[key.lower()] = a.get("content", "")
        elif tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            self.canonical = a.get("href")
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "img":
            self.imgs_total += 1
            if a.get("alt") is None:
                self.imgs_no_alt.append(a.get("src", "(no src)"))

    def handle_data(self, data):
        if self._buf:
            self._text.append(data)

    def handle_endtag(self, tag):
        if tag != self._buf:
            return
        text = " ".join("".join(self._text).split())
        if tag == "title":
            self.title = text
        elif tag == "script":
            self.jsonld.append(text)
        else:
            self.outline.append((tag, text))
        self._buf = None


def jsonld_types(raw):
    try:
        data = json.loads(raw)
    except ValueError:
        return ["INVALID JSON"]
    items = data if isinstance(data, list) else data.get("@graph", [data])
    return [str(i.get("@type", "?")) for i in items if isinstance(i, dict)]


def main(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as resp:
        final = resp.geturl()
        html = resp.read().decode(resp.headers.get_content_charset() or "utf-8", "replace")
    p = PageParser()
    p.feed(html)
    host = urlparse(final).netloc
    internal = external = 0
    for href in p.links:
        if href.startswith(("#", "mailto:", "tel:", "javascript:")):
            continue
        if urlparse(urljoin(final, href)).netloc == host:
            internal += 1
        else:
            external += 1
    desc = p.meta.get("description", "")
    print("URL: " + url)
    print("Final URL: " + final)
    print("Title: %s (%d chars)" % (p.title or "MISSING", len(p.title)))
    print("Meta description: %s (%d chars)" % (desc or "MISSING", len(desc)))
    print("Canonical: " + (p.canonical or "MISSING"))
    print("Robots meta: " + p.meta.get("robots", "none set"))
    print("\nHeading outline:")
    for tag, text in p.outline:
        print("  %s%s %s" % ("  " * (int(tag[1]) - 1), tag, text or "(empty)"))
    if not p.outline:
        print("  none found")
    print("\nOpen Graph / Twitter:")
    social = {k: v for k, v in p.meta.items() if k.startswith(("og:", "twitter:"))}
    for k in sorted(social):
        print("  %s = %s" % (k, social[k]))
    if not social:
        print("  none found")
    print("\nJSON-LD blocks: %d" % len(p.jsonld))
    for i, raw in enumerate(p.jsonld, 1):
        print("  block %d types: %s" % (i, ", ".join(jsonld_types(raw))))
    print("\nLinks: %d internal, %d external" % (internal, external))
    print("Images: %d total, %d missing alt" % (p.imgs_total, len(p.imgs_no_alt)))
    for src in p.imgs_no_alt:
        print("  no alt: " + src)


if __name__ == "__main__":
    if len(sys.argv) != 2 or not re.match(r"https?://", sys.argv[1]):
        sys.exit("usage: fetch_page.py https://example.com/page")
    try:
        main(sys.argv[1])
    except Exception as exc:  # report fetch problems plainly, exit non-zero
        sys.exit("fetch failed: %s" % exc)
