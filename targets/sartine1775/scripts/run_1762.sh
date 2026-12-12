#!/bin/sh
# Rebuild and check everything added on 12 Dec 2026 for key v3 (values from Choiseul's 1762 cipher and its period
# decipherment, evidence/choiseul1762/): the second reading of the 1762 pair, key_v3, the v3 decodes and readings, and the
# strict word counts before and after. Run from targets/sartine1775:  sh scripts/run_1762.sh   (python3, standard library)
set -e
O=${TMPDIR:-/tmp}/sartine1775_1762; rm -rf "$O"; mkdir -p "$O"
FAIL=0
# same <made> <committed> <label>: report, and remember a difference (the script exits 1 at the end if any)
same() { if cmp -s "$1" "$2"; then echo "$3: reproduced"; else echo "$3: DIFFERS"; FAIL=1; fi; }
E=evidence/choiseul1762
# 1. Craig Vander Galien's tables (key_v2 unchanged, so they reproduce), and his held-out test rerun on the settled 1762 text
python3 $E/check_1762.py --check > "$O/c1762.txt" || FAIL=1; head -4 "$O/c1762.txt"
python3 $E/second_reading/rerun_settled.py --check || FAIL=1
# 2. key_v3 = key_v2 + key/values_after_1762.tsv
python3 -I scripts/build_key_v3.py key/key_v2.tsv key/values_after_1762.tsv "$O/key_v3.tsv"
same "$O/key_v3.tsv" key/key_v3.tsv key/key_v3.tsv
# 3. decodes with key_v3
cut -f1,2 key/key_v3.tsv > "$O/kv3.tsv"
python3 -I scripts/decode_dots.py "$O/kv3.tsv" transcriptions/1775-06-26_cipher_settled.txt > "$O/d0626.txt"
same "$O/d0626.txt" decryption/decode_by_line_v3.txt decryption/decode_by_line_v3.txt
python3 -I scripts/measure.py key/key_v3.tsv verification/heldout_1758/frozen/dict_fr.txt transcriptions/1758_cipher_settled.txt --minlen 5 --k 1 --decode "$O/d1758.txt" > /dev/null
same "$O/d1758.txt" decryption/decode_1758_by_line_v3.txt decryption/decode_1758_by_line_v3.txt
# 4. the v3 readings (French and English); probable-value words marked (p) by the counter
H=$(awk -F'\t' '!/^#/ && $3 ~ /^inferred-probable/ {printf "%s%s", s, $1; s=","}' key/key_v3.tsv)
echo "groups graded probable in key_v3 (counted as holes): $H"
python3 -I scripts/fill_reading_v3.py reading_fr_v2.md validation_v2.tsv key/key_v2.tsv key/key_v3.tsv "$O/rf.md" "$O/val.tsv"
python3 -I scripts/count_words.py "$O/rf.md" "$O/val.tsv" --holes "$H" --mark "$O/rf_v3.md" > /dev/null 2>&1
same "$O/rf_v3.md" reading_fr_v3.md reading_fr_v3.md
same "$O/val.tsv" validation_v3.tsv validation_v3.tsv
python3 -I scripts/fill_reading_en_v3.py reading_en_lines.md "$O/en.md"
same "$O/en.md" reading_en_lines_v3.md reading_en_lines_v3.md
python3 -I scripts/fill_reading_1758_v3.py reading_1758.md "$O/r1758.md"
same "$O/r1758.md" reading_1758_v3.md reading_1758_v3.md
# 5. strict word counts (words, holes, read, share)
H2=28,134,170,190,213,232,317,359,530,591,599,615,631
echo "strict word counts, 26 June 1775:"
printf "  v2 reading_fr_v2.md (key_v2)   "; python3 -I scripts/count_words.py reading_fr_v2.md validation_v2.tsv --holes $H2 2>/dev/null
printf "  v3 reading_fr_v3.md (key_v3)   "; python3 -I scripts/count_words.py reading_fr_v3.md validation_v3.tsv --holes "$H" 2>/dev/null
echo "strict word counts, 1758 (22PO/A/4):"
printf "  v2 reading_1758.md (key_v2)    "; python3 -I scripts/count_words_1758.py reading_1758.md key/key_v2.tsv transcriptions/1758_cipher_settled.txt --holes $H2
printf "  v3 reading_1758_v3.md (key_v3) "; python3 -I scripts/count_words_1758.py reading_1758_v3.md key/key_v3.tsv transcriptions/1758_cipher_settled.txt --holes "$H"
if [ "$FAIL" -ne 0 ]; then echo "run_1762.sh: at least one file DIFFERS"; exit 1; fi
echo "run_1762.sh: every file reproduced"
