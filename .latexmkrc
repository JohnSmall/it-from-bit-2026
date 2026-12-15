$pdf_mode = 1;
$pdflatex = 'pdflatex -synctex=1 %O %S';
$biber = 'biber %O %S';
$bibtex_use = 2;
$clean_ext = 'bbl bcf run.xml synctex.gz';

# Each paper lives in its own directory and is built there. $do_cd makes
# latexmk chdir to the document before running, so \input paths inside a
# paper stay relative to that paper and need no rewriting; it also keeps
# build artefacts beside their source instead of in the shared root.
$do_cd = 1;

# Both papers are default targets: a bare `latexmk` builds both, and
# `latexmk -C` cleans both. Name one explicitly to work on it alone.
@default_files = ('paper1/main.tex', 'paper2/paper2_main_2026-07-07.tex');

# PDF viewer: zathura. Used by `latexmk -pv` (open once after the build) and
# `latexmk -pvc` (watch and rebuild). A plain `latexmk` stays silent.
# zathura watches the file itself and reloads on change, so latexmk needs to
# do nothing to refresh it: update method 0 = "no update action required".
$pdf_previewer = 'zathura %O %S';
$pdf_update_method = 0;

# --- RFC 3161 timestamping -------------------------------------------
# After every successful build, obtain a signed timestamp token proving that
# the exact bytes of the PDF existed at that moment, write it beside the PDF
# as <name>.pdf.tsr, and append a line to <name>.pdf.timestamps.tsv.
#
# Only a SHA-256 hash is sent to the authority -- about 70 bytes, no part of
# the document. The script is deliberately soft: if no authority answers it
# warns and lets the build succeed, because an unstamped paper beats a failed
# one. Set TSA_STRICT=1 to make an unreachable authority an error, or
# TSA_URL=... to choose a different one.
#
# $do_cd above puts latexmk in the document's own directory, so the script is
# one level up. Both papers sit one level down, so this works for each.
$success_cmd = 'sh ../scripts/timestamp_pdf.sh %R.pdf';
