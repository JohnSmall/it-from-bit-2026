#!/bin/sh
# timestamp_pdf.sh -- RFC 3161 timestamp for a built PDF.
#
# Usage: scripts/timestamp_pdf.sh <file.pdf>
#
# Obtains a signed timestamp token proving the exact bytes of <file.pdf>
# existed at a given time, writes it to <file.pdf>.tsr, verifies it, and
# appends one line to <file.pdf>.timestamps.tsv as a durable record.
#
# The request sent to the authority is a SHA-256 hash and nothing else --
# about 70 bytes. No part of the document leaves the machine.
#
# Never fails the build: if the network or every authority is unreachable it
# warns and exits 0, because an unstamped paper is better than a failed one.
# Override the authority with TSA_URL=... ; set TSA_STRICT=1 to exit non-zero
# on failure instead.

set -u

PDF=${1:?usage: timestamp_pdf.sh <file.pdf>}
[ -f "$PDF" ] || { echo "timestamp: no such file: $PDF" >&2; exit 1; }

TSR="$PDF.tsr"
TSQ="$PDF.tsq"
LEDGER="$PDF.timestamps.tsv"
CAFILE=${TSA_CAFILE:-/etc/ssl/certs/ca-certificates.crt}
STRICT=${TSA_STRICT:-0}

# Authorities tried in order. DigiCert and Sectigo chain to roots already in
# the system CA store, so verification needs no extra files; FreeTSA uses its
# own CA and is the fallback only.
TSAS=${TSA_URL:-"http://timestamp.digicert.com http://timestamp.sectigo.com"}

SHA=$(sha256sum "$PDF" | cut -d' ' -f1)

# Idempotent: if the existing token already covers these exact bytes, stop.
if [ -f "$TSR" ] && openssl ts -verify -in "$TSR" -data "$PDF" \
        -CAfile "$CAFILE" >/dev/null 2>&1; then
    echo "timestamp: $TSR already covers $PDF (sha256 ${SHA%"${SHA#????????}"}...), unchanged"
    exit 0
fi

openssl ts -query -data "$PDF" -sha256 -cert -out "$TSQ" >/dev/null 2>&1 || {
    echo "timestamp: could not build the request" >&2
    rm -f "$TSQ"; [ "$STRICT" = 1 ] && exit 1; exit 0
}

got=""
for url in $TSAS; do
    if curl -sS -m 30 -H "Content-Type: application/timestamp-query" \
            --data-binary "@$TSQ" "$url" -o "$TSR" 2>/dev/null \
       && openssl ts -reply -in "$TSR" -text 2>/dev/null | grep -q 'Status: Granted'; then
        got=$url
        break
    fi
done
rm -f "$TSQ"

if [ -z "$got" ]; then
    rm -f "$TSR"
    echo "timestamp: WARNING -- no authority answered; $PDF is NOT timestamped" >&2
    [ "$STRICT" = 1 ] && exit 1
    exit 0
fi

if ! openssl ts -verify -in "$TSR" -data "$PDF" -CAfile "$CAFILE" >/dev/null 2>&1; then
    echo "timestamp: WARNING -- token from $got did not verify; keeping it for inspection" >&2
    [ "$STRICT" = 1 ] && exit 1
    exit 0
fi

STAMPED=$(openssl ts -reply -in "$TSR" -text 2>/dev/null \
          | sed -n 's/^Time stamp: *//p')

[ -f "$LEDGER" ] || printf 'utc_recorded\ttsa_time\tsha256\tauthority\n' > "$LEDGER"
printf '%s\t%s\t%s\t%s\n' \
    "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$STAMPED" "$SHA" "$got" >> "$LEDGER"

echo "timestamp: $PDF stamped $STAMPED by $got, verified"
echo "timestamp:   token  $TSR"
echo "timestamp:   ledger $LEDGER"
