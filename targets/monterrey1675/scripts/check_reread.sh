#!/bin/sh
# Rebuild the follow-up of 26 Dec 2026 from the blind readings and compare with the files kept here (a few seconds).
# Run from the target folder: sh scripts/check_reread.sh
set -e
R=transcription/reread_2026-12-26; W=$(mktemp -d)
echo "1. rule and predictions as hashed before the test"; (cd verification && for f in PREDICTION_1675_vowels.md RULE_reread.md; do shasum -a 256 -c "$f.sha256"; done)
echo "2. merge of the new readings"; python3 -I scripts/merge_reread.py "$W/" >/dev/null; cmp "$W/merged.tsv" $R/merged.tsv; cmp "$W/disputes.tsv" $R/disputes.tsv; echo "   identical"
echo "3. prepared group files"; python3 -I scripts/prepare_keyv6.py "$W/"; for d in 0703 0717 0814; do cmp "$W/${d}_prepared.tsv" "$R/${d}_prepared.tsv"; done; cmp "$W/repeat_signs.tsv" $R/repeat_signs.tsv; echo "   identical"
echo "4. key"; python3 -I scripts/build_key_v6.py
echo "5. decryptions"; mkdir "$W/d"; python3 -I scripts/decode_keyv6.py "$W/d/"; for d in 0703 0717 0814; do cmp "$W/d/${d}_keyv6.txt" "decryption/${d}_keyv6.txt"; done; echo "   identical"
echo "6. tests on translated pages"; python3 -I scripts/test_vowel_signs.py
echo '6b. key v6 on the translated letter of 23 Oct 1675 (seen before, not a held-out test)'; python3 -I scripts/score_1023.py
echo "7. count, image alone"; python3 -I scripts/count_keyv6.py
echo "8. second figure, ten groups cut by the binding and five doubtful signs settled by the sentence"; python3 -I scripts/cut_groups.py | grep -E "total|\+"
rm -rf "$W"
