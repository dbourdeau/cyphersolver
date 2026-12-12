#!/bin/sh
# Rebuild and check everything added on 12 Dec 2026 for key v3 (values from Choiseul's 1762 cipher and its period
# decipherment, evidence/choiseul1762/): the second reading of the 1762 pair, key_v3, the v3 decodes and readings, and the
# strict word counts before and after. Run from targets/sartine1775:  sh scripts/run_1762.sh   (python3, standard library)
set -e
O=${TMPDIR:-/tmp}/sartine1775_1762; rm -rf "$O"; mkdir -p "$O"
E=evidence/choiseul1762
# 1. Craig Vander Galien's tables (key_v2 unchanged, so they reproduce), and his held-out test rerun on the settled 1762 text
python3 $E/check_1762.py --check | head -4
python3 $E/second_reading/rerun_settled.py --check
# 2. key_v3 = key_v2 + key/values_after_1762.tsv
python3 -I scripts/build_key_v3.py key/key_v2.tsv key/values_after_1762.tsv "$O/key_v3.tsv"
cmp "$O/key_v3.tsv" key/key_v3.tsv && echo "key/key_v3.tsv: reproduced"
# 3. decodes with key_v3
cut -f1,2 key/key_v3.tsv > "$O/kv3.tsv"
python3 -I scripts/decode_dots.py "$O/kv3.tsv" transcriptions/1775-06-26_cipher_settled.txt > "$O/d0626.txt"
cmp "$O/d0626.txt" decryption/decode_by_line_v3.txt && echo "decryption/decode_by_line_v3.txt: reproduced"
python3 -I scripts/measure.py key/key_v3.tsv verification/heldout_1758/frozen/dict_fr.txt transcriptions/1758_cipher_settled.txt --minlen 5 --k 1 --decode "$O/d1758.txt" > /dev/null
cmp "$O/d1758.txt" decryption/decode_1758_by_line_v3.txt && echo "decryption/decode_1758_by_line_v3.txt: reproduced"
# 4. the v3 readings (French and English); probable-value words marked (p) by the counter
H=$(awk -F'\t' '!/^#/ && $3 ~ /^inferred-probable/ {printf "%s%s", s, $1; s=","}' key/key_v3.tsv)
echo "groups graded probable in key_v3 (counted as holes): $H"
python3 -I scripts/fill_reading_v3.py reading_fr_v2.md validation_v2.tsv key/key_v2.tsv key/key_v3.tsv "$O/rf.md" "$O/val.tsv"
python3 -I scripts/count_words.py "$O/rf.md" "$O/val.tsv" --holes "$H" --mark "$O/rf_v3.md" > /dev/null 2>&1
cmp "$O/rf_v3.md" reading_fr_v3.md && cmp "$O/val.tsv" validation_v3.tsv && echo "reading_fr_v3.md and validation_v3.tsv: reproduced"
python3 -I scripts/fill_reading_en_v3.py reading_en_lines.md "$O/en.md"
cmp "$O/en.md" reading_en_lines_v3.md && echo "reading_en_lines_v3.md: reproduced"
python3 -I scripts/fill_reading_1758_v3.py reading_1758.md "$O/r1758.md"
cmp "$O/r1758.md" reading_1758_v3.md && echo "reading_1758_v3.md: reproduced"
# 5. strict word counts (words, holes, read, share)
H2=28,134,170,190,213,232,317,359,530,591,599,615,631
echo "strict word counts, 26 June 1775:"
printf "  v2 reading_fr_v2.md (key_v2)   "; python3 -I scripts/count_words.py reading_fr_v2.md validation_v2.tsv --holes $H2 2>/dev/null
printf "  v3 reading_fr_v3.md (key_v3)   "; python3 -I scripts/count_words.py reading_fr_v3.md validation_v3.tsv --holes "$H" 2>/dev/null
echo "strict word counts, 1758 (22PO/A/4):"
printf "  v2 reading_1758.md (key_v2)    "; python3 -I scripts/count_words_1758.py reading_1758.md key/key_v2.tsv transcriptions/1758_cipher_settled.txt --holes $H2
printf "  v3 reading_1758_v3.md (key_v3) "; python3 -I scripts/count_words_1758.py reading_1758_v3.md key/key_v3.tsv transcriptions/1758_cipher_settled.txt --holes "$H"
