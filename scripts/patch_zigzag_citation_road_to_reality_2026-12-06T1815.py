#!/usr/bin/env python3
"""Retarget the zigzag citation from Shadows of the Mind to The Road to Reality.

\\autocite[628--632]{Penrose1994} appears twice, for Penrose's zigzag picture
of the electron: in the right-handed-singlets paragraph of the quantum-numbers
section and at the Higgs vertex in the interactions section.  The library's
Penrose1994 is Shadows of the Mind (1994), which has no such pages.  The zigzag
picture is section 25.2 of The Road to Reality (2004), "The zigzag picture of
the electron", beginning on p. 628 (confirmed 2026-12-06 from a
table-of-contents listing; the end page 632 is unconfirmed).  The item was
imported into self-ref-2026-cited as penrose2004road on 2026-12-06.

The two other Penrose1994 citations, both in
spacetime_from_non-computability.tex ([382] and unpaginated, for the tipping
of the light cone), are NOT touched: they are meant for Shadows of the Mind.

Per file: the anchor is matched whitespace-insensitively and must match
exactly once; the braced key must occur exactly once inside it; a .bak is
written; an "% EDITED" header is prepended; the header's presence makes the
script refuse to run twice.  A VERIFY-CITE comment is added on its own line
after the paragraph line that holds the citation.

Usage (from paper1/):  python3 ../scripts/patch_zigzag_citation_road_to_reality_2026-12-06T1815.py [--check]
"""
import re
import shutil
import sys

DATE = "2026-12-06"
SCRIPT = "scripts/patch_zigzag_citation_road_to_reality_2026-12-06T1815.py"
HEADER = "% EDITED " + DATE + " " + SCRIPT + "\n"
OLD = r"\autocite[628--632]{Penrose1994}"
NEW = r"\autocite[628--632]{penrose2004road}"
COMMENT = ("%% VERIFY-CITE 2026-12-06: penrose2004road is The Road to Reality (2004), sec. 25.2,\n"
           "%% \"The zigzag picture of the electron\"; first page 628 confirmed from a contents listing,\n"
           "%% last page 632 and any quoted wording unconfirmed; the book was not opened. Was Penrose1994.\n")

TARGETS = [
    ("quantum_numbers_section_2026-06-08.tex",
     r"approach he himself calls ``slightly non-standard'' \autocite[628--632]{Penrose1994}, adopted here"),
    ("interactions_circuits_section_2026-06-08.tex",
     r"\emph{Zitterbewegung} turnaround \autocite[628--632]{Penrose1994}: in circuit terms a gate connecting the doublet and singlet"),
]


def ws_insensitive(anchor):
    return r"\s+".join(re.escape(p) for p in anchor.split())


def plan(fname, anchor):
    orig = open(fname, encoding="utf-8").read()
    if HEADER.strip() in orig:
        sys.exit("REFUSING: %s already patched by %s" % (fname, SCRIPT))
    pat = re.compile(ws_insensitive(anchor))
    n = len(pat.findall(orig))
    if n != 1:
        sys.exit("REFUSING: %s: anchor matched %d times, expected 1" % (fname, n))
    if orig.count(OLD) != 1:
        sys.exit("REFUSING: %s: %s occurs %d times, expected 1" % (fname, OLD, orig.count(OLD)))
    if "penrose2004road" in orig:
        sys.exit("REFUSING: %s: new key already present" % fname)
    m = pat.search(orig)
    span = m.group(0)
    if span.count(OLD) != 1:
        sys.exit("REFUSING: %s: citation not inside the matched anchor" % fname)
    new_span = span.replace(OLD, NEW)
    # the comment goes after the end of the line on which the anchor ends
    eol = orig.index("\n", m.end()) + 1
    text = orig[:m.start()] + new_span + orig[m.end():eol] + COMMENT + orig[eol:]
    before = sum(1 for c in orig if ord(c) > 127)
    after = sum(1 for c in text if ord(c) > 127)
    if after != before:
        sys.exit("REFUSING: %s: non-ASCII count changed %d -> %d" % (fname, before, after))
    return orig, HEADER + text


def main():
    check = "--check" in sys.argv[1:]
    plans = [(f, *plan(f, a)) for f, a in TARGETS]      # all validated before any write
    for fname, orig, text in plans:
        print("%s: anchor matched exactly once; 1 key to change" % fname)
        if check:
            continue
        shutil.copy2(fname, fname + ".bak")
        with open(fname, "w", encoding="utf-8") as fh:
            fh.write(text)
        print("  wrote %s (backup %s.bak)" % (fname, fname))
    print("CHECK ONLY, nothing written" if check else "done: {Penrose1994} -> {penrose2004road} in 2 files")


if __name__ == "__main__":
    main()
