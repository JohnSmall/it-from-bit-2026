#!/usr/bin/env python3
"""Point Paper 1's title page at the living Zenodo DOI and re-date it.

Three edits to paper1/main.tex, all in the front matter:

1.  The colophon DOI.  It read ``10.5281/zenodo.22755871``, which is a
    *reserved* DOI on an unpublished Zenodo draft: doi.org returns 404 for it,
    and it can never become the archive's DOI, because Zenodo mints its own
    concept DOI on first publication.  The live archive was created by the
    GitHub webhook on 2026-11-24; its concept DOI is
    ``10.5281/zenodo.24493051`` and always resolves to the newest release.
    That is the one a paper should cite -- a version DOI would freeze the
    colophon to one deposit.  This is step 3 of the Zenodo release sequence in
    notes/todo.md, the half of it that lives in the paper; the other half is
    the ``small2026itfrombit`` item in Zotero, done the same day by hand
    through the local API (DOI and versionNumber), with references.bib
    re-exported by Better BibTeX rather than edited.

2.  The date, 31 October 2026 to 15 December 2026.

3.  The title-page version, 0.6 to 0.7.  The maintainer's rule, recorded in
    scripts/patch_version_0_6_2026-10-31T1619.py, is that the number moves with
    the date; he confirmed it again on 2026-12-15.  README keeps the
    title-page number equal to the arXiv revision and lets the Zenodo ordinal
    float, so 0.7 is free: there is no arXiv submission yet, and the GitHub
    tag v0.7.0 agrees with it by coincidence rather than by rule.

The DRAFT watermark and the work-in-progress note stay: this is still a draft.

Each anchor is asserted to match exactly once, whitespace-insensitively.  A
dated .bak is written, an "% EDITED" header prepended, and the header plus a
check for the new DOI make the script refuse to run twice.

Usage: patch_title_page_doi_date_2026-12-15T1420.py [--check]
"""

import re
import shutil
import sys
from pathlib import Path

DATE = "2026-12-15"
SCRIPT = f"scripts/patch_title_page_doi_date_{DATE}T1420.py"
HEADER = f"% EDITED {DATE}: title-page DOI, date and version (" + SCRIPT + ")\n"
TARGET = Path(__file__).resolve().parent.parent / "paper1" / "main.tex"
BAK = TARGET.with_name(TARGET.name + f".bak-{DATE}T1420")

OLD_DOI = "10.5281/zenodo.22755871"
NEW_DOI = "10.5281/zenodo.24493051"

EDITS = [
    (
        r"\href{https://doi.org/" + OLD_DOI + r"}{\texttt{doi:" + OLD_DOI + r"}}",
        r"\href{https://doi.org/" + NEW_DOI + r"}{\texttt{doi:" + NEW_DOI + r"}}",
    ),
    (
        r"\date{31 October 2026}",
        r"\date{15 December 2026}",
    ),
    (
        r"\large\normalfont Version 0.6}",
        r"\large\normalfont Version 0.7}",
    ),
]


def ws(s):
    """Whitespace-insensitive pattern, so a reflowed anchor is still found."""
    return re.compile(r"\s+".join(re.escape(tok) for tok in s.split()))


def main():
    check = "--check" in sys.argv
    text = TARGET.read_text(encoding="utf-8")

    if SCRIPT in text.split("\n", 1)[0]:
        sys.exit(f"REFUSED: {TARGET.name} already carries this script's header")
    if NEW_DOI in text:
        sys.exit(f"REFUSED: {NEW_DOI} is already present in {TARGET.name}")

    new = text
    for old, repl in EDITS:
        pattern = ws(old)
        hits = pattern.findall(new)
        if len(hits) != 1:
            sys.exit(f"REFUSED: anchor matched {len(hits)} times, need exactly 1:\n  {old}")
        new = pattern.sub(lambda _: repl, new, count=1)

    if new == text:
        sys.exit("REFUSED: substitution changed nothing")

    for old, repl in EDITS:
        print(f"  - {old}\n  + {repl}")

    if check:
        print(f"\nDRY RUN -- {len(EDITS)} anchors each matched exactly once in {TARGET.name}")
        return

    shutil.copy2(TARGET, BAK)
    TARGET.write_text(HEADER + new, encoding="utf-8")
    print(f"\nAPPLIED to {TARGET}")
    print(f"backup   {BAK.name}")


if __name__ == "__main__":
    main()
