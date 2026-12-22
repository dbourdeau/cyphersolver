#!/bin/sh
# Repeat the held-out check: put the files back under the names in MANIFEST.sha256, check the hashes, run the test.
# Usage, from the repository root:
#   sh targets/ebeni1662/verification/heldout_R4946/repeat.sh FOLDER
# FOLDER holds the unpacked https://mek.oszk.hu/06200/06208/06208html.zip. Without it, five of the six hashes are checked.
set -e
H=$(cd "$(dirname "$0")" && pwd); S=$(cd "$H/../../solver" && pwd); T=$(mktemp -d)
mkdir -p "$T/scripts" "$T/freeze" "$T/work" "$T/build/solver" "$T/build/work"
cp "$H/key_frozen.tsv" "$T/key.tsv"
cp "$H/transcription_frozen.txt" "$T/transcription_A.txt"
cp "$H/heldout.py" "$T/scripts/heldout.py"
cp "$H/common_frozen.py" "$T/scripts/common.py"
cp "$H/PLAN.md" "$T/freeze/PLAN.md"
if [ -n "$1" ]; then
  Z=$(cd "$1" && pwd)
  cp "$S/common.py" "$S/buildlm.py" "$T/build/solver/"
  python3 "$T/build/solver/buildlm.py" "$Z"            # needs numpy; rebuilds the period letters as train.txt
  cp "$T/build/work/train.txt" "$T/work/train.txt"
fi
cd "$T"
sum() { if command -v sha256sum >/dev/null; then sha256sum "$@"; else shasum -a 256 "$@"; fi; }
if [ -n "$1" ]; then
  sum -c "$H/MANIFEST.sha256"
  python3 scripts/heldout.py CD                        # compare with RESULT.txt
else
  grep -v 'work/train.txt' "$H/MANIFEST.sha256" | sum -c -
fi
echo "files laid out in $T"
