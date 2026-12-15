#!/bin/sh
# timestamp_pdf_embed.sh -- embed an RFC 3161 timestamp INSIDE a PDF.
#
#   scripts/timestamp_pdf_embed.sh <file.pdf> [out.pdf]   embed  (default out: <file>.ts.pdf)
#   scripts/timestamp_pdf_embed.sh --verify <file.pdf>    verify an embedded timestamp
#
# Companion to timestamp_pdf.sh, which produces a DETACHED token (<file>.tsr).
# A detached token is useless once separated from the bytes it covers, so it
# cannot travel with a PDF uploaded on its own -- to Zenodo, to arXiv, to a
# referee. This script instead writes a PAdES document timestamp into the PDF
# as an incremental update: /Type /DocTimeStamp, /SubFilter /ETSI.RFC3161.
#
# How it escapes the circularity of hashing a file into itself: the signature
# dictionary declares a /ByteRange covering the whole file EXCEPT the hole the
# token occupies, so the token hashes everything but itself. The original bytes
# are untouched -- the timestamp is appended, and the PDF still opens anywhere.
#
# No signing certificate and no identity are involved. A document timestamp
# asserts only that these bytes existed; it does not assert who made them.
#
# pyHanko lives in an isolated directory rather than a venv (python3.10-venv is
# not installed and needs root) or ~/.local/lib (which would shadow the system
# cryptography 3.4.8 for every other user script).

set -u

LIB=${PYHANKO_LIB:-/home/john/.local/share/pyhanko-lib}
TSA=${TSA_URL:-http://timestamp.digicert.com}
CAFILE=${TSA_CAFILE:-/etc/ssl/certs/ca-certificates.crt}

[ -d "$LIB" ] || { echo "embed: pyHanko not found at $LIB" >&2; exit 1; }
run() { PYTHONPATH="$LIB" python3 -W ignore -m pyhanko "$@" 2>&1 \
        | grep -viE 'cryptographydeprecation|^ *from cryptography|deprecated and will be removed|trust roots'; }

if [ "${1:-}" = "--verify" ]; then
    PDF=${2:?usage: timestamp_pdf_embed.sh --verify <file.pdf>}
    [ -f "$PDF" ] || { echo "embed: no such file: $PDF" >&2; exit 1; }
    PYTHONPATH="$LIB" python3 -W ignore - "$PDF" <<'PY' 2>/dev/null
import sys
from pyhanko.pdf_utils.reader import PdfFileReader
from pyhanko.sign.validation import SignatureCoverageLevel
path = sys.argv[1]
try:
    r = PdfFileReader(open(path, 'rb'))
    sigs = list(getattr(r, 'embedded_timestamp_signatures', []) or [])
except Exception as e:
    print(f"{path}\n  UNREADABLE as a signed PDF: {e}")
    raise SystemExit(2)
if not sigs:
    print(f"{path}\n  NO embedded timestamp")
    raise SystemExit(1)
ok = True
print(path)
for s in sigs:
    cov = s.evaluate_signature_coverage()
    whole = cov == SignatureCoverageLevel.ENTIRE_REVISION
    # The decisive test: the digest over the declared ByteRange must equal the
    # messageImprint the authority signed. Coverage alone does NOT detect edits
    # inside the range -- a flipped byte leaves coverage reading ENTIRE_REVISION.
    computed = s.compute_digest()
    tst = s.signed_data['encap_content_info']['content'].native
    imprint = tst['message_imprint']['hashed_message']
    intact = computed == imprint
    ok = ok and whole and intact
    print(f"  type       {s.sig_object.get('/Type')}  subfilter {s.sig_object.get('/SubFilter')}")
    print(f"  timestamp  {tst['gen_time']}")
    print(f"  coverage   {cov.name}" + ("" if whole else "   <-- NOT the whole revision"))
    print(f"  digest     {'MATCHES the signed imprint' if intact else 'MISMATCH -- the bytes have changed since stamping'}")
print("  VERDICT    " + ("intact and timestamped" if ok else "FAILED"))
raise SystemExit(0 if ok else 1)
PY
    exit $?
fi

PDF=${1:?usage: timestamp_pdf_embed.sh <file.pdf> [out.pdf]}
[ -f "$PDF" ] || { echo "embed: no such file: $PDF" >&2; exit 1; }
OUT=${2:-"${PDF%.pdf}.ts.pdf"}
[ "$OUT" = "$PDF" ] && { echo "embed: refusing to write over the input" >&2; exit 1; }

before=$(stat -c%s "$PDF")
run sign timestamp --timestamp-url "$TSA" --trust-replace --trust "$CAFILE" "$PDF" "$OUT" || true

[ -f "$OUT" ] || { echo "embed: FAILED, no output written" >&2; exit 1; }
after=$(stat -c%s "$OUT")
echo "embed: $OUT  (+$((after - before)) bytes appended to a $before byte original)"
exec "$0" --verify "$OUT"
