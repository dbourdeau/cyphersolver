#!/bin/sh
# Rerun every derivation of this folder and compare with the files kept here (about 10 seconds; the key rebuild,
# scripts/build_key.sh, takes about 6 minutes and is run separately). Run from the target folder: sh scripts/check_all.sh
set -e
echo "1. 30 Mar and 8 Apr settling from the raw readings"; python3 -I scripts/rebuild_settled.py
cd verification
echo "2. H1 held-out and reference files"; python3 -I prep_tokens.py heldout_settled_raw_v1.txt | cmp - holdout_v1.txt; python3 -I prep_reference.py reference_source_v1.txt | cmp - reference_v1.txt; echo "   identical"
T=$(mktemp -d); cp -R . "$T/"; (cd "$T" && python3 -I disputes_h2.py >/dev/null && python3 -I settle_h2.py >/dev/null)
echo "3. H2 disputes, settling, held-out and reference files"; cmp "$T/h2_disputes_v2.tsv" h2_disputes_v2.tsv; cmp "$T/heldout_settled_raw_v2.txt" heldout_settled_raw_v2.txt; python3 -I prep_tokens.py heldout_settled_raw_v2.txt | cmp - holdout_v2.txt; python3 -I prep_reference.py reference_source_v2.txt | cmp - reference_v2.txt; rm -rf "$T"; echo "   identical"
T=$(mktemp -d); python3 -I ../scripts/apply_settler_1674.py h3_readings/R_A_h3_cipher.tsv h3_decisions_v3.tsv A "$T/h3.tsv" 2>/dev/null; cmp "$T/h3.tsv" h3_settled_v3.tsv; cut -f4 h3_settled_v3.tsv | sed -n 4,16p | cmp - heldout_settled_raw_v3.txt; rm -rf "$T"
echo "3b. H3 settling, held-out and reference files"; python3 -I prep_tokens.py heldout_settled_raw_v3.txt | cmp - holdout_v3.txt; python3 -I prep_reference.py reference_source_v3.txt | cmp - reference_v3.txt; echo "   identical"
echo "4. manifests"; for m in MANIFEST_key_v1 MANIFEST_v1 MANIFEST_key_v2 MANIFEST_v2 MANIFEST_v3; do python3 ../../../tools/holdout/freeze.py verify $m.sha256; done
grep -v '^#' MANIFEST_key_v3.sha256 | shasum -a 256 -c --quiet && echo "MANIFEST_key_v3.sha256: all files match"; shasum -a 256 -c --quiet PROTOCOL_v3.md.sha256 && echo "PROTOCOL_v3.md.sha256: matches"
cd ..
echo "5. key v2 pairs"; T=$(mktemp -d); python3 -I scripts/build_pairs.py "$T/p.json" >/dev/null; python3 -c "import json,sys; sys.exit(0 if json.load(open('$T/p.json'))==json.load(open('key_build/pairs_v3.json')) else 1)"; rm -rf "$T"; echo "   identical"
echo "5b. training settling of 6 Sep and 2 Apr (first letter) from the raw readings and the image decisions; key v3 pairs"; T=$(mktemp -d)
python3 -I scripts/compare_stream.py transcription/raw/0906_cipher_RA.tsv transcription/raw/0906_cipher_RB2.tsv "$T/d1.tsv" >/dev/null; cut -f1-8 transcription/settling/0906_decisions.tsv | cmp - "$T/d1.tsv"
python3 -I scripts/compare_stream.py transcription/raw/0402a_cipher_RB3.tsv transcription/raw/0402a_cipher_RC.tsv "$T/d2.tsv" >/dev/null; cut -f1-8 transcription/settling/0402a_decisions.tsv | cmp - "$T/d2.tsv"
python3 -I scripts/apply_settler_1674.py transcription/raw/0906_cipher_RA.tsv transcription/settling/0906_decisions.tsv A "$T/s1.tsv" 2>/dev/null; cmp "$T/s1.tsv" transcription/0906_cipher_settled.tsv
python3 -I scripts/apply_settler_1674.py transcription/raw/0402a_cipher_RB3.tsv transcription/settling/0402a_decisions.tsv A "$T/s2.tsv" 2>/dev/null; cmp "$T/s2.tsv" transcription/0402a_cipher_settled.tsv
python3 -I scripts/build_pairs_v4.py "$T/p4.json" >/dev/null; python3 -c "import json,sys; sys.exit(0 if json.load(open('$T/p4.json'))==json.load(open('key_build/pairs_v4.json')) else 1)"
grep -v '^#' key.tsv | cut -f1,2 | cmp - verification/key_v3.tsv; rm -rf "$T"; echo "   identical"
echo "5c. 1 Sep cipher (6 Dec 2026): 3 Dec settling (pivot RC), third reader H compared and settled, final settled text"; T=$(mktemp -d)
python3 -I scripts/apply_settler_1674.py transcription/raw/0901_cipher_RB2.tsv transcription/settling/0901_decisions.tsv B "$T/s3.tsv" 2>/dev/null; cmp "$T/s3.tsv" transcription/settling/0901_settled_3dec.tsv
python3 -I scripts/compare_readers_0901.py transcription/settling/0901_settled_3dec.tsv transcription/raw/0901_cipher_H.tsv "$T/dH.tsv" key.tsv verification >/dev/null; cmp "$T/dH.tsv" transcription/settling/0901_disputes_H.tsv
python3 -I scripts/apply_settler_0901_H.py transcription/settling/0901_settled_3dec.tsv transcription/settling/0901_decisions_H.tsv verification "$T/s.tsv" >/dev/null; cmp "$T/s.tsv" transcription/0901_cipher_settled.tsv; rm -rf "$T"; echo "   identical"
python3 -I scripts/check_0505.py
echo "6. decryptions"; T=$(mktemp -d); cp -R decryption "$T/"; sh scripts/decode_all.sh >/dev/null; for f in decryption/*.txt; do cmp "$f" "$T/decryption/$(basename $f)"; done; rm -rf "$T"; echo "   identical"
echo "7. counts"; python3 -I scripts/count.py
