#!/bin/sh
# Rebuild and check everything added on 10 Dec 2026 for the 1758 letters (22PO/A/4) and the key and reading after them.
# Run from targets/sartine1775:  sh scripts/run_1758.sh      (python3, standard library only; about 2 minutes)
set -e
O=${TMPDIR:-/tmp}/sartine1775_1758; rm -rf "$O"; mkdir -p "$O"
F=verification/heldout_1758/frozen
# 1. the freeze: every file listed in the manifest matches (the manifest's SHA-256 is the imprint of the RFC 3161 reply)
(cd $F && grep -v '^#' MANIFEST.txt | shasum -a 256 -c --quiet) && echo "1758 freeze manifest: all files match"
openssl ts -reply -in $F/MANIFEST_digicert.tsr -text 2>/dev/null | grep -E "Time stamp" || true
# 2. the frozen copies are the files the package uses
cmp $F/S_1758.txt transcriptions/1758_cipher_settled.txt && cmp $F/A_1758.txt transcriptions/1758_cipher_A.txt && \
cmp $F/H_transcription.txt transcriptions/1758_cipher_H.txt && cmp $F/key.tsv key/key.tsv && \
cmp $F/measure.py scripts/measure.py && cmp $F/settle.py scripts/settle_1758.py && echo "frozen copies: identical to the package files"
# 3. transcriptions: agreement of the two readers, and the settled text rebuilt from them
python3 -I scripts/compare_AH.py transcriptions/1758_cipher_A.txt transcriptions/1758_cipher_H.txt > "$O/diff_AH.tsv"
python3 -I scripts/settle_1758.py transcriptions/1758_cipher_A.txt transcriptions/1758_cipher_H.txt > "$O/S.txt"
cmp "$O/S.txt" transcriptions/1758_cipher_settled.txt && echo "settled 1758 transcription: reproduced"
# 4. the held-out test (run once on 10 Dec 2026 after the stamp; rerunning reproduces the recorded numbers)
(cd $F && python3 -I measure.py key.tsv dict_fr.txt S_1758.txt --minlen 5 --k 1000 --seed 1758 --decode "$O/DECODE_1758.txt" > "$O/R1.txt" && \
 python3 -I measure.py key.tsv dict_fr.txt S_1758.txt --minlen 5 --k 1000 --seed 1758 --exclude f75v.1,f78r.1,f91r.1,f91r.2,f91r.3 > "$O/R2.txt")
grep -v '^#' verification/heldout_1758/RESULT_1758.txt > "$O/want.txt"; cat "$O/R1.txt" "$O/R2.txt" > "$O/got.txt"
cmp "$O/want.txt" "$O/got.txt" && cmp "$O/DECODE_1758.txt" verification/heldout_1758/DECODE_1758.txt && echo "held-out result and decode: reproduced"
# 5. key after the test, decodes with it
python3 -I scripts/build_key_after_1758.py key/key.tsv key/values_after_1758.tsv "$O/key_v2.tsv"
cmp "$O/key_v2.tsv" key/key_v2.tsv && echo "key/key_v2.tsv: reproduced"
python3 -I scripts/measure.py key/key_v2.tsv $F/dict_fr.txt transcriptions/1758_cipher_settled.txt --minlen 5 --k 1 --decode "$O/d1758.txt" > /dev/null
cmp "$O/d1758.txt" decryption/decode_1758_by_line.txt && echo "decryption/decode_1758_by_line.txt: reproduced"
cut -f1,2 key/key_v2.tsv > "$O/kv2.tsv"
python3 -I scripts/decode_dots.py "$O/kv2.tsv" transcriptions/1775-06-26_cipher_settled.txt > "$O/d0626.txt" 2>/dev/null
cmp "$O/d0626.txt" decryption/decode_by_line_v2.txt && echo "decryption/decode_by_line_v2.txt: reproduced"
# 6. the 26 June reading after the test, and its strict word count (probable-value words marked (p) and counted as holes)
python3 -I scripts/fill_reading.py reading_fr.md validation.tsv key/values_after_1758.tsv "$O/rf.md" "$O/val.tsv" > /dev/null
python3 -I scripts/count_words.py "$O/rf.md" "$O/val.tsv" --holes 170,213,317,359,591,631,134,599,28 --mark "$O/rf_v2.md" > /dev/null 2>&1
cmp "$O/rf_v2.md" reading_fr_v2.md && cmp "$O/val.tsv" validation_v2.tsv && echo "reading_fr_v2.md and validation_v2.tsv: reproduced"
echo "strict word counts (words, holes, read, share):"
printf "  reading_fr.md, review rule (merged count)          "; python3 -I scripts/count_words.py reading_fr.md validation.tsv 2>/dev/null
printf "  reading_fr.md, also the 7 probable values as holes "; python3 -I scripts/count_words.py reading_fr.md validation.tsv --holes 170,213,317,359,532,591,631 2>/dev/null
printf "  reading_fr_v2.md (after 1758)                      "; python3 -I scripts/count_words.py reading_fr_v2.md validation_v2.tsv 2>/dev/null
# 7. after-the-fact controls (independent check, not pre-registered): other codes' keys and texts, doubtful groups filled
python3 -I scripts/control_other_codes.py > "$O/controls.txt"
cmp "$O/controls.txt" verification/heldout_1758/CONTROLS_after_test.txt && echo "after-the-fact controls: reproduced"
