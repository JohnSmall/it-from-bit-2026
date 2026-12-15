#!/usr/bin/env python3
"""Add Open Problem op:negativity-indistinguishability to the FANOUT appendix.

Two splices in paper1/appendices/fanout_boundary_section_2026-07-06.tex,
approved by JS on 2026-12-12 ("make the addition as you suggested"):

  1. an openproblem environment directly after the identity corollary (the
     paragraph ending "it is the pre-firing face of the same fact.") and
     before \\subsection{Three more faces of the same boundary};
  2. one clause in the closing "Owed, and numbered" list.

The corollary's own wording is NOT touched (finding F1 of the session note
knowledge/sessions/indistinguishability_mind_projection_2026-12-11T0715.md
is still with JS).

Each anchor is matched whitespace-insensitively and must match exactly once;
a .bak is written; an "% EDITED" header is prepended; the header's presence
makes the script refuse to run twice.

The new text cites debarros2020indistinguishability, which is in the batch
bib/indistinguishability_mind_projection_refs_2026-12-11T0725.bib and must
be imported into self-ref-2026-cited and re-exported before the build.

Usage (from paper1/appendices/):
  python3 ../../scripts/patch_fanout_open_problem_negativity_indistinguishability_2026-12-12T2159.py [--check]
"""
import re
import shutil
import sys

DATE = "2026-12-12"
SCRIPT = "scripts/patch_fanout_open_problem_negativity_indistinguishability_2026-12-12T2159.py"
HEADER = "% EDITED " + DATE + " " + SCRIPT + "\n"
FNAME = "fanout_boundary_section_2026-07-06.tex"

ANCHOR1 = (r"postulate here: it is the pre-firing face of the same fact. "
           r"\subsection{Three more faces of the same boundary}")
SPLIT1 = r"\subsection{Three more faces of the same boundary}"

BLOCK = r"""% BEGIN op:negativity-indistinguishability (added 2026-12-12)
% Support: debarros2020indistinguishability read in full 2026-12-11; the chain
% "Indistinguishability => No-signal => Negative probabilities" is their sec. 4, and the
% conclusion states no converse. The singlet and beam-splitter statements are the framework's
% own (scripts/indistinguishability_mind_projection_2026-12-11T0715.py and
% scripts/negativity_to_indistinguishability_2026-12-11T1157.py).
\begin{openproblem}[Negativity as the witness of an unrecorded label]
\label{op:negativity-indistinguishability}
The corollary runs from the absence of a record to the absence of a fact about which particle is
which. The converse is not established. De Barros and Holik argue from indistinguishability to a
signed probability space and not back \autocite{debarros2020indistinguishability}, and the naive
converse is false: an electron and a proton in a spin singlet violate the CHSH inequality and are
perfectly distinguishable. What can be asked is narrower. Let a label, of a particle or of a
measurement context, have record states with Gram matrix $G$ in everything outside the measured
sector, and let $N(G)$ be the largest negative mass that the Kirkwood--Dirac values of the labelled
histories attain over all boundary conditions. Show that $N(G) = 0$ exactly when the record is
complete, that $N$ increases with the moduli of the off-diagonal entries of $G$, and that $N$ is
maximal exactly when no record exists, the state then spanning a one-dimensional representation of
the permutation group; or exhibit a circuit for which one of these fails. The first two statements
hold for two bosons at a beam splitter, where the value assigned to ``the particles were
exchanged'' is negative exactly when $|\gamma|^2 > R/T$, for record overlap $\gamma$ and reflection
and transmission probabilities $R$ and $T$. For two fermions the same value is a probability at
every overlap, so any resolution must say what the sign of the exchange does to the witness.
\end{openproblem}
% END op:negativity-indistinguishability

"""

ANCHOR2 = (r"of the selection (Open Problem~\ref{op:fanout-selection}); the functorial completion and the")
OLD2 = r"(Open Problem~\ref{op:fanout-selection}); the functorial"
NEW2 = ("(Open Problem~\\ref{op:fanout-selection}); the converse of the identity corollary\n"
        "(Open Problem~\\ref{op:negativity-indistinguishability}); the functorial")


def ws_insensitive(anchor):
    return r"\s+".join(re.escape(p) for p in anchor.split())


def once(pattern, text, what):
    hits = list(re.finditer(pattern, text))
    if len(hits) != 1:
        sys.exit("REFUSING: %s matched %d times, expected 1" % (what, len(hits)))
    return hits[0]


def plan():
    orig = open(FNAME, encoding="utf-8").read()
    if HEADER.strip() in orig:
        sys.exit("REFUSING: %s already patched by %s" % (FNAME, SCRIPT))
    if "op:negativity-indistinguishability" in orig:
        sys.exit("REFUSING: label already present in %s" % FNAME)
    m1 = once(ws_insensitive(ANCHOR1), orig, "anchor 1")
    cut = m1.start() + m1.group(0).index(SPLIT1)
    text = orig[:cut] + BLOCK + orig[cut:]
    m2 = once(ws_insensitive(ANCHOR2), text, "anchor 2")
    span = m2.group(0)
    if span.count(OLD2) != 1:
        sys.exit("REFUSING: clause not inside anchor 2")
    text = text[:m2.start()] + span.replace(OLD2, NEW2) + text[m2.end():]
    before = sum(1 for c in orig if ord(c) > 127)
    after = sum(1 for c in text if ord(c) > 127)
    if after != before:
        sys.exit("REFUSING: non-ASCII count changed %d -> %d" % (before, after))
    return HEADER + text


def main():
    check = "--check" in sys.argv[1:]
    text = plan()
    print("%s: both anchors matched exactly once" % FNAME)
    if check:
        print("CHECK ONLY, nothing written")
        return
    shutil.copy2(FNAME, FNAME + ".bak")
    with open(FNAME, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("  wrote %s (backup %s.bak)" % (FNAME, FNAME))
    print("done: openproblem inserted after the identity corollary; one clause added to the closing list")


if __name__ == "__main__":
    main()
