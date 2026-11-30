#!/usr/bin/env python3
"""Add a table of contents to the front matter of Paper 1.

Splices \\tableofcontents into paper1/main.tex between the abstract's closing
rule and \\section{Introduction}, which is the conventional place for it in an
article-class paper.

Depth is set to 2 (sections and subsections, 36 + 212 = 248 entries).  The ten
\\subsubsection headings in the corpus are excluded: they occur in only a few
places, so including them would make the depth uneven across the paper.  To
include them, change the tocdepth counter from 2 to 3.

No package is needed.  hyperref is already loaded, so every entry becomes a
clickable link; the appendix package is already loaded with its 'toc' option,
so the Appendices get their own heading; and tocbibind is already loaded with
'nottoc', which puts the bibliography in the contents without listing the
contents itself -- that option only makes sense alongside a \\tableofcontents,
so the preamble was evidently written in anticipation of this.

Asserts its anchor matches exactly once (whitespace-insensitive), writes a
.bak, stamps an "% EDITED" header, and refuses to run twice.
Usage: patch_add_toc_2026-11-25T0900.py [--check]
"""

import re
import shutil
import sys
from pathlib import Path

DATE = "2026-11-25"
TARGET = Path(__file__).resolve().parent.parent / "paper1" / "main.tex"
STAMP = (f"% EDITED {DATE}: table of contents added to the front matter "
         f"(scripts/patch_add_toc_{DATE}T0900.py)\n")

ANCHOR = r"""\end{abstract}
\noindent\rule{\textwidth}{0.4pt}

\section{Introduction}"""

REPLACEMENT = r"""\end{abstract}
\noindent\rule{\textwidth}{0.4pt}

\clearpage
\setcounter{tocdepth}{2}   % sections and subsections; 3 would add subsubsections
\tableofcontents
\clearpage

\section{Introduction}"""

check = "--check" in sys.argv

text = TARGET.read_text(encoding="utf-8")

if text.startswith("% EDITED") and "table of contents" in text.split("\n")[0]:
    sys.exit("REFUSED: main.tex already carries this script's header")
if re.search(r"\\tableofcontents", text):
    sys.exit("REFUSED: main.tex already contains \\tableofcontents")

# whitespace-insensitive match, so a reflowed anchor is still found exactly once
pattern = re.compile(r"\s+".join(re.escape(tok) for tok in ANCHOR.split()))
hits = pattern.findall(text)
if len(hits) != 1:
    sys.exit(f"REFUSED: anchor matched {len(hits)} times, need exactly 1")

new = pattern.sub(lambda _: REPLACEMENT, text, count=1)
if new == text:
    sys.exit("REFUSED: substitution changed nothing")

if check:
    print("DRY RUN -- would insert, after the abstract rule:\n")
    for line in REPLACEMENT.split("\n")[2:7]:
        print("  + " + line)
    print(f"\n  anchor matched exactly once in {TARGET.name}")
    sys.exit(0)

shutil.copy2(TARGET, TARGET.with_suffix(TARGET.suffix + f".bak-{DATE}"))
TARGET.write_text(STAMP + new, encoding="utf-8")
print(f"APPLIED to {TARGET}")
print(f"backup   {TARGET.with_suffix(TARGET.suffix + f'.bak-{DATE}').name}")
for line in REPLACEMENT.split("\n")[2:7]:
    print("  + " + line)
