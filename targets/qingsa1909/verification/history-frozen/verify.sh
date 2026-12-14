#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
for layer in FREEZE VARIANT_FREEZE CONTEXT_FREEZE PARIS_FREEZE; do
    shasum -a 256 -c "$layer.sha256"
done
python3 -I -B replay.py | diff - REPLAY_RESULT.txt
python3 -I -B variant.py | diff - VARIANT_RESULT.txt
python3 -I -B context.py | diff - CONTEXT_RESULT.txt
python3 -I -B paris.py | diff - PARIS_RESULT.txt
