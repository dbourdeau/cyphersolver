#!/bin/sh
# Rebuild every derived file of targets/sartine1775 from the transcriptions and compare with the committed copies.
# Run from targets/sartine1775:  sh scripts/run_all.sh [--refit]   (python3 with numpy for --refit; about 1 h)
set -e
O=${TMPDIR:-/tmp}/sartine1775_run; rm -rf "$O"; mkdir -p "$O"
F=verification/frozen
# 1. training key, built only from 14 Aug 1775 paragraphs 1-7 (alignment with NULLP=0.001, then build_key.py)
python3 -I scripts/make_chunks.py $F/settled/S_1775-08-14_cipher.txt $F/blind/B_1775-08-14_plain.txt "$O/chunks_S.json" >/dev/null
python3 -I -c "import json,sys; S=json.load(open(sys.argv[1])); json.dump(S[:7],open(sys.argv[2],'w'),ensure_ascii=False,indent=0)" "$O/chunks_S.json" "$O/chunks_train.json"
NULLP=0.001 python3 -I scripts/align2.py "$O/chunks_train.json" "$O/train" 2>/dev/null
python3 -I $F/code/build_key.py "$O/train_table.tsv" "$O/key_train.tsv" >/dev/null
cmp "$O/key_train.tsv" $F/key/key_train_frozen.tsv && echo "frozen training key: reproduced"
# 2. held-out measure (run once on 9 Dec 2026; rerunning reproduces the recorded numbers)
python3 -I $F/code/heldout_measure.py $F/key/key_train_frozen.tsv verification/T1_tokens.txt verification/T1_reference.txt T1_1774 > "$O/R1.txt"
python3 -I $F/code/heldout_measure.py $F/key/key_train_frozen.tsv verification/T2_tokens.txt verification/T2_reference.txt T2_P8 > "$O/R2.txt"
cmp "$O/R1.txt" verification/RESULT_T1.txt && cmp "$O/R2.txt" verification/RESULT_T2.txt && echo "held-out results: reproduced"
(cd $F && grep -v '^#' MANIFEST.txt | shasum -a 256 -c --quiet) && echo "freeze manifest: all files match"
# 3. checked key with sources (pairs key v1 + corrections after the check + graded inferred values)
python3 -I scripts/build_key_v2.py $F/key/key_train_frozen.tsv key/key_pairs_v1_builder.tsv key/corrections_after_check.tsv key/inferred_values_graded.tsv "$O/key.tsv" >/dev/null
cmp "$O/key.tsv" key/key.tsv && echo "key/key.tsv: reproduced"
cut -f1,2 key/key.tsv > "$O/key_all.tsv"; grep -v 'inferred-' key/key.tsv | cut -f1,2 > "$O/key_witnessed.tsv"
# 4. decodes of the 26 June letter
python3 -I scripts/decode_dots.py "$O/key_all.tsv" transcriptions/1775-06-26_cipher_settled.txt > "$O/decode_by_line.txt" 2>/dev/null
python3 -I scripts/decode_dots.py "$O/key_witnessed.tsv" transcriptions/1775-06-26_cipher_settled.txt > "$O/decode_witnessed_by_line.txt" 2>/dev/null
cmp "$O/decode_by_line.txt" decryption/decode_by_line.txt && cmp "$O/decode_witnessed_by_line.txt" decryption/decode_witnessed_by_line.txt && echo "decodes: reproduced"
python3 -I scripts/decode_dots.py "$O/key_all.tsv" transcriptions/1775-06-26_cipher_settled.txt 2>&1 >/dev/null
python3 -I scripts/decode_dots.py "$O/key_witnessed.tsv" transcriptions/1775-06-26_cipher_settled.txt 2>&1 >/dev/null
# 5. optional: the boundary review of the builder's pairs key against both period decipherments
if [ "$1" = "--refit" ]; then
  python3 scripts/refit.py key/key_pairs_v1_builder.tsv $F/settled/S_1774-10-24_cipher.txt transcriptions/1774-10-24_f103r_decipherment_settled.txt $F/settled/S_1775-08-14_cipher.txt transcriptions/1775-08-14_ff158r-159v_decipherment_settled.txt "$O/key_refit.tsv" > "$O/refit_log.txt"
  cmp "$O/refit_log.txt" verification/checks/refit_log.txt && echo "boundary review: reproduced"
fi
