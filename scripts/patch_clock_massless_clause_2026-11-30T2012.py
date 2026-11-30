#!/usr/bin/env python3
"""patch_clock_massless_clause_2026-11-30T2012.py

paper1/spacetime_from_non-computability.tex, sec:comp-distance, the clock
paragraph written by patch_clock_cycle_record_2026-11-30T2010.py: add one
sentence on massless particles (JS, 2026-11-30).  The Compton grounding gives
a photon no clock; the paragraph now says so.  An insertion after the
sentence ending "when it is recorded."  No new key.
`--check` verifies and writes nothing.
"""
import re, shutil, sys
from pathlib import Path

DATE = "2026-11-30"; SCRIPT = Path(__file__).name; STAMP = "2026-11-30T2012"
HEADER = "%% EDITED %s scripts/%s\n" % (DATE, SCRIPT)
CHECK = "--check" in sys.argv
ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "paper1/spacetime_from_non-computability.tex"

def ws(s): return r"\s+".join(re.escape(t) for t in s.split())

ANCHOR = r"""the phase accumulates reversibly, and a cycle of it becomes a step of
the computation when it is recorded."""
ADD = r""" A massless particle has no such phase: its worldline is null,
its proper time is zero, and it keeps no clock of its own, entering the count only through the
records written where it is emitted and absorbed."""

def main():
    text = TARGET.read_text()
    if HEADER in text: sys.exit("refusing to run twice")
    hits = list(re.finditer(ws(ANCHOR), text))
    if len(hits) != 1: sys.exit("anchor matched %d times" % len(hits))
    m = hits[0]
    new = text[:m.end()] + ADD + text[m.end():]
    print("verified: %s" % TARGET.relative_to(ROOT))
    if CHECK: print("--check: nothing written"); return
    shutil.copyfile(TARGET, TARGET.with_name(TARGET.name + "." + STAMP + ".bak"))
    TARGET.write_text(HEADER + new); print("patched")

if __name__ == "__main__": main()
