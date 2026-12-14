#!/bin/zsh
# Nucci round 4 freeze: SHA-256 manifest, FreeTSA stamp of the manifest hash only, openssl verification. Claude Opus 5.5, 29 Nov 2026.
set -e
cd "${0:A:h}/.."
CERTS="../../murray1798_rework_2026-11-28/freetsa_certs"
{
  echo "# Nucci round-4 freeze manifest, $(date '+%d %b %Y %H:%M %Z'), Claude Opus 5.5. sha256  path (relative to output/florence_ciphers_2026-11-28/nucci_round4/)"
  for f in PROTOCOL_round4.md TRANSCRIBE_BRIEF_round4.md READ_BRIEF_round4.md table_r4.json reading_401_178.txt \
           transcripts/*.txt settle_*.txt scripts/*.py scripts/freeze.sh \
           ../nucci_round3/table_r3_frozen.json ../nucci/scripts/nucci_test.py ../nucci/scripts/nucci_lib.py; do
    shasum -a 256 "$f"
  done
} > MANIFEST_round4.txt
openssl ts -query -data MANIFEST_round4.txt -sha256 -cert -out freeze_round4.tsq
curl -s -S -H "Content-Type: application/timestamp-query" --data-binary @freeze_round4.tsq https://freetsa.org/tsr -o freeze_round4.tsr
openssl ts -reply -in freeze_round4.tsr -text | grep -E "Time stamp|Message data" -A1
openssl ts -verify -in freeze_round4.tsr -queryfile freeze_round4.tsq -CAfile "$CERTS/cacert.pem" -untrusted "$CERTS/tsa.crt"
openssl ts -verify -in freeze_round4.tsr -data MANIFEST_round4.txt -CAfile "$CERTS/cacert.pem" -untrusted "$CERTS/tsa.crt"
shasum -a 256 MANIFEST_round4.txt
