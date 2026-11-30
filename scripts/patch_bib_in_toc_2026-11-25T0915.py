#!/usr/bin/env python3
"""Put Paper 1's bibliography into the table of contents.

The preamble loads tocbibind with the 'nottoc' option, whose sole purpose is
to list the bibliography in the contents while keeping the contents itself out
of them.  But tocbibind patches the classic \\bibliography / thebibliography
mechanism, and this paper uses biblatex (\\addbibresource + \\printbibliography),
which tocbibind does not touch.  The result is that the option has no effect:
the 2026-11-25 build produced a 258-entry contents with no References line.

biblatex's own idiom for this is the heading option, so the fix is to ask
\\printbibliography for the 'bibintoc' heading rather than the default.
tocbibind is left loaded and harmless; removing it is a separate decision.

Asserts its anchor matches exactly once, writes a .bak, stamps an "% EDITED"
header, and refuses to run twice.
Usage: patch_bib_in_toc_2026-11-25T0915.py [--check]
"""

import shutil
import sys
from pathlib import Path

DATE = "2026-11-25"
TARGET = Path(__file__).resolve().parent.parent / "paper1" / "main.tex"
STAMP = (f"% EDITED {DATE}: bibliography added to the table of contents "
         f"(scripts/patch_bib_in_toc_{DATE}T0915.py)\n")

OLD = "\\printbibliography"
NEW = "\\printbibliography[heading=bibintoc]"

check = "--check" in sys.argv
text = TARGET.read_text(encoding="utf-8")

if "heading=bibintoc" in text:
    sys.exit("REFUSED: main.tex already asks for the bibintoc heading")

n = text.count(OLD)
if n != 1:
    sys.exit(f"REFUSED: '{OLD}' matched {n} times, need exactly 1")

new = text.replace(OLD, NEW, 1)

if check:
    print(f"DRY RUN -- would change, once, in {TARGET.name}:")
    print(f"  - {OLD}")
    print(f"  + {NEW}")
    sys.exit(0)

shutil.copy2(TARGET, TARGET.with_suffix(TARGET.suffix + f".bak-{DATE}T0915"))
TARGET.write_text(STAMP + new, encoding="utf-8")
print(f"APPLIED to {TARGET}")
print(f"  - {OLD}")
print(f"  + {NEW}")
