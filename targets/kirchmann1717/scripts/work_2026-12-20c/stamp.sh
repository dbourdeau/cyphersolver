#!/bin/zsh
# stamp.sh FILE NAME : RFC 3161 time stamp of FILE's SHA-256 from FreeTSA (only the hash leaves the machine); writes freeze/NAME.tsq, .tsr, and a line in freeze/TIMESTAMPS.txt
set -e
O=/opt/homebrew/opt/openssl@3/bin/openssl
D="$(cd "$(dirname "$0")/.." && pwd)"
F="$1"; N="$2"
$O ts -query -data "$F" -sha256 -cert -no_nonce -out "$D/freeze/$N.tsq"
curl -sS -m 60 -H "Content-Type: application/timestamp-query" --data-binary @"$D/freeze/$N.tsq" https://freetsa.org/tsr -o "$D/freeze/$N.tsr"
T=$($O ts -reply -in "$D/freeze/$N.tsr" -text | grep "Time stamp:")
H=$(shasum -a 256 "$F" | cut -c1-64)
echo "$N.tsr	$T	sha256 $H	$(basename "$F")" >> "$D/freeze/TIMESTAMPS.txt"
echo "$N: $T  $H"
