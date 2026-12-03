#!/bin/sh
# Rerun every derivation of this folder and compare with the files kept here (about 10 seconds; the key rebuild,
# scripts/build_key.sh, takes about 6 minutes and is run separately). Run from the target folder: sh scripts/check_all.sh
set -e
echo "1. 30 Mar and 8 Apr settling from the raw readings"; python3 -I scripts/rebuild_settled.py
cd verification
echo "2. H1 held-out and reference files"; python3 -I prep_tokens.py heldout_settled_raw_v1.txt | cmp - holdout_v1.txt; python3 -I prep_reference.py reference_source_v1.txt | cmp - reference_v1.txt; echo "   identical"
T=$(mktemp -d); cp -R . "$T/"; (cd "$T" && python3 -I disputes_h2.py >/dev/null && python3 -I settle_h2.py >/dev/null)
echo "3. H2 disputes, settling, held-out and reference files"; cmp "$T/h2_disputes_v2.tsv" h2_disputes_v2.tsv; cmp "$T/heldout_settled_raw_v2.txt" heldout_settled_raw_v2.txt; python3 -I prep_tokens.py heldout_settled_raw_v2.txt | cmp - holdout_v2.txt; python3 -I prep_reference.py reference_source_v2.txt | cmp - reference_v2.txt; rm -rf "$T"; echo "   identical"
echo "4. manifests"; for m in MANIFEST_key_v1 MANIFEST_v1 MANIFEST_key_v2 MANIFEST_v2; do python3 ../../../tools/holdout/freeze.py verify $m.sha256; done
cd ..
echo "5. key v2 pairs"; T=$(mktemp -d); python3 -I scripts/build_pairs.py "$T/p.json" >/dev/null; python3 -c "import json,sys; sys.exit(0 if json.load(open('$T/p.json'))==json.load(open('key_build/pairs_v3.json')) else 1)"; rm -rf "$T"; echo "   identical"
echo "6. decryptions"; T=$(mktemp -d); cp -R decryption "$T/"; sh scripts/decode_all.sh >/dev/null; for f in decryption/*.txt; do cmp "$f" "$T/decryption/$(basename $f)"; done; rm -rf "$T"; echo "   identical"
echo "7. counts"; python3 -I scripts/count.py
