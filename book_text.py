#!/usr/bin/env python3
"""Get a public-domain book and compare a plain-English version with it (see procedures/book-study.md).

  book_text.py fetch URL OUT        save a classics.mit.edu book page as "Chapter N" text, word for word
  book_text.py compare ORIG PLAIN [--chapter N ...]
                                    per chapter: length kept, reading ease, sentence length, notes,
                                    and names in the original that the plain version never mentions
"""
import argparse, html, re, sys, urllib.request
from pathlib import Path

ROMAN = {r: i for i, r in enumerate("I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX".split(), 1)}
HEAD = re.compile(r"^Chapter (\d+)\b.*$", re.M)


def fetch(url: str, out: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    by = re.search(r"Translated by ([^<\n]+)", page)
    start = page.find('<A NAME="start">')
    if start < 0:
        sys.exit("This page isn't laid out like a classics.mit.edu book page. Save the text by hand instead.")
    body = page[start:].split("<TABLE", 1)[0].split("<DIV", 1)[0]
    # a chapter number is alone on its line; the site doesn't always leave a blank line before it
    body = re.sub(r"(?im)^((?:<[^>]+>)*\s*(?:(?:part|chapter)\s+)?(?:\d{1,2}|[IVX]+)(?:<[^>]+>)*)\s*$", r"<BR><BR>\1<BR><BR>", body)
    body = re.sub(r"<BR>\s*(?:<A [^>]*>\s*</A>\s*)?<BR>", "\n\n", body.replace("\n", " "), flags=re.I)
    body = html.unescape(re.sub(r"<[^>]+>", " ", body))
    paras = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", body)]
    text, n, found = [], 0, []
    for p in filter(None, paras):
        m = re.fullmatch(r"(?:(?:Part|Chapter)\s+)?(\d{1,2}|[IVX]+)\.?", p) or re.match(r"(\d{1,2}) (?=[A-Z])", p)
        num = m and (int(m[1]) if m[1].isdigit() else ROMAN.get(m[1]))
        if num and (num == n + 1 or not n):
            n = num
            found.append(n)
            text.append(f"Chapter {n}")
            if p[m.end():].strip():
                text.append(p[m.end():].strip())
        else:
            text.append(p)
    if not n:
        sys.exit("No chapter numbers found on the page. Check it by hand.")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"# Source: {url}\n# Translator: {by[1].strip() if by else 'not stated on the page'}\n\n" + "\n\n".join(text) + "\n")
    stray = [p for p in text if re.fullmatch(r"(?:Part )?(\d{1,2}|[IVX]+)", p)]
    if stray:
        print(f"! numbers that weren't recognised as chapters, check these: {stray}")
    print(f"{out}: {len(found)} chapters ({found[0]}-{found[-1]}), {sum(len(t.split()) for t in text) - 2 * len(found):,} words, translator: {by[1].strip() if by else '?'}")


def chapters(path: Path) -> dict[int, str]:
    parts = HEAD.split(path.read_text())
    return {int(k): v.strip() for k, v in zip(parts[1::2], parts[2::2])}


def names(text: str) -> set[str]:
    """Capitalised words that aren't only capitalised because they start a sentence."""
    lower = set(re.findall(r"\b[a-z]+\b", text))
    return {w for w in re.findall(r"(?<=[a-z,;(] )[A-Z][a-z]{3,}\b", text) if w.lower() not in lower}


def compare(orig: Path, plain: Path, only: list[int]) -> None:
    from textstat import flesch_reading_ease as fre
    a, b = chapters(orig), chapters(plain)
    if not only and set(a) != set(b):
        print(f"! chapters differ: original {sorted(a)}, plain {sorted(b)}")
    ta = tb = 0
    print("ch  original  plain  kept   FRE  words/sentence  over 25  notes")
    for c in only or sorted(set(a) & set(b)):
        if c not in a or c not in b:
            sys.exit(f"Chapter {c} is missing from {orig if c not in a else plain}")
        opening, _, rest = b[c].partition("\n\n")     # our added summary doesn't count as text kept
        wa, wb = len(a[c].split()), len((rest if opening.startswith("The main point:") else b[c]).split())
        ta, tb = ta + wa, tb + wb
        lens = [len(s.split()) for s in re.split(r"(?<=[.!?:;])\s+", b[c]) if s.strip()]
        ease, kept = fre(b[c]), wb / wa
        flags = []
        if not b[c].startswith("The main point:"):
            flags.append('no "The main point:" opening')
        if round(kept, 2) < .80:
            flags.append("short: look for dropped ideas")
        if kept > 1.15:
            flags.append("long: look for added ideas")
        if not 72 <= round(ease) <= 87:
            flags.append("reading ease outside 72-87")
        gone = sorted(n for n in names(a[c]) if n[:5].lower() not in b[c].lower())
        if gone:
            flags.append("names not mentioned: " + ", ".join(gone))
        print(f"{c:2} {wa:8,} {wb:6,}  {kept:4.0%} {ease:5.1f} {sum(lens) / len(lens):11.1f} {sum(n > 25 for n in lens):10} {b[c].count('['):6}"
              + ("   ! " + "; ".join(flags) if flags else ""))
    print(f"all {ta:7,} {tb:6,}  {tb / ta:4.0%}\nThe plain count leaves out the \"The main point:\" paragraph. This finds likely gaps. It can't prove the meaning is right: read the two side by side as well.")


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
sub = ap.add_subparsers(dest="cmd", required=True)
p = sub.add_parser("fetch"); p.add_argument("url"); p.add_argument("out", type=Path)
p = sub.add_parser("compare"); p.add_argument("orig", type=Path); p.add_argument("plain", type=Path)
p.add_argument("--chapter", type=int, nargs="*", default=[])
args = ap.parse_args()
fetch(args.url, args.out) if args.cmd == "fetch" else compare(args.orig, args.plain, args.chapter)
