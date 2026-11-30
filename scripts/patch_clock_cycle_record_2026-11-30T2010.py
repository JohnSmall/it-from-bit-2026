#!/usr/bin/env python3
"""patch_clock_cycle_record_2026-11-30T2010.py

paper1/spacetime_from_non-computability.tex, sec:comp-distance, first
paragraph: replace the sentence "A physical clock counts completed
irreversible loops, so proper time literally counts loop completions ..."
(JS, 2026-11-30: "a big logical jump which is easily questioned") by a
paragraph that states the operational stance, splits a clock into a periodic
process and a register, puts the irreversibility in the register with the
entropy cost per tick (Pearson et al. 2021, read in full 2026-09-18), grounds
the cycle count in the action of a free particle, and keeps "irreversible
loop" as the name for a recorded cycle so that later uses in the section
still refer.  A replacement, not an insertion.

Keys: pearson2021timekeeping (bib/clock_thermodynamics_refs_2026-09-18T1100.bib;
NOT yet in references.bib, import and re-export owed, so the citation is
undefined until then); lan2013compton and toffoli_2003 (in references.bib).
`--check` verifies and writes nothing.
"""
import re, shutil, sys
from pathlib import Path

DATE = "2026-11-30"; SCRIPT = Path(__file__).name; STAMP = "2026-11-30T2010"
HEADER = "%% EDITED %s scripts/%s\n" % (DATE, SCRIPT)
CHECK = "--check" in sys.argv
ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "paper1/spacetime_from_non-computability.tex"

def ws(s): return r"\s+".join(re.escape(t) for t in s.split())

OLD = r"""A
physical clock counts completed irreversible loops, so proper time literally
counts loop completions and the metric $\mathrm{d}\tau^{2}=g_{\mu\nu}\,
\mathrm{d}x^{\mu}\mathrm{d}x^{\nu}$ is a loop-density tensor, the conversion from
coordinate intervals to loop counts; Toffoli's reading of the Lagrangian as a
count of action quanta is the same statement \autocite{toffoli_2003}."""

NEW = r"""To
see what the steps are, take time operationally, as what a clock reads, and ask what a clock is.
It is two things: a periodic process and a register. The process returns to its state and is
reversible; the register does not return, because each completed cycle is copied into a record,
and a record is what \textsc{fanout} cannot unwrite (\S\ref{sec:fanout-boundary}). The
irreversibility of timekeeping therefore lies in the counting and not in the oscillation, and it
has a measurable price: each recorded tick produces entropy, and the accuracy of a clock is
bounded by the entropy it produces per tick, a relation derived for an autonomous quantum clock
and measured on a driven membrane \autocite{pearson2021timekeeping}.
%% VERIFY-SUPPORT 2026-11-30: pearson2021timekeeping was read in full on 2026-09-18 and supports
%% the clockwork/register split (their Fig. 1), accuracy linear in entropy per tick (measured for
%% the membrane clock) and the register as the irreversible part (their Sec. V). It does not
%% prove that every clock must pay; the sentence above claims no more than it shows. The quantum
%% relation N = Delta S_tick / 2 k_B is Erker et al. 2017, taken from Pearson et al.'s use of it.
%% lan2013compton is cited below for the Compton frequency as a clock; metadata verified
%% 2026-09-20, support from the title and abstract only.
A tick is thus a cycle closed in the clock's own state space and left open in the world --- a
turn of a helix, not a closed curve --- and we call a cycle so recorded an irreversible loop. The
elementary periodic process needs no mechanism. The action of a free particle is
$-mc^{2}\!\int\!\mathrm{d}\tau$, so its rest-frame phase advances by one cycle for each
$h/mc^{2}$ of proper time, and proper time along a worldline is a count of cycles
\autocite{lan2013compton}; the phase accumulates reversibly, and a cycle of it becomes a step of
the computation when it is recorded. Proper time is in this sense a count of completed
irreversible loops, and the metric $\mathrm{d}\tau^{2}=g_{\mu\nu}\,
\mathrm{d}x^{\mu}\mathrm{d}x^{\nu}$ is the conversion from coordinate intervals to that count;
Toffoli's reading of the Lagrangian as a count of action quanta is the same statement
\autocite{toffoli_2003}."""

def main():
    text = TARGET.read_text()
    if HEADER in text: sys.exit("refusing to run twice")
    hits = list(re.finditer(ws(OLD), text))
    if len(hits) != 1: sys.exit("anchor matched %d times" % len(hits))
    m = hits[0]
    new = text[:m.start()] + NEW + text[m.end():]
    print("verified: %s" % TARGET.relative_to(ROOT))
    if CHECK: print("--check: nothing written"); return
    shutil.copyfile(TARGET, TARGET.with_name(TARGET.name + "." + STAMP + ".bak"))
    TARGET.write_text(HEADER + new); print("patched")

if __name__ == "__main__": main()
