#!/bin/sh
# Rerun every derivation of this folder from the raw readings and compare with the files kept here (about 10 s;
# the key rebuild, scripts/build_key.sh, takes 1-3 minutes and is run separately).
# Run from the target folder: sh scripts/check_all.sh
set -e
T=$(basename "$PWD"); W=$(mktemp -d)
case $T in
  monterrey1675) TR=0424; BARE=0814; SYS=M; PIV2=B; RL2=h2m;;
  condestable1675) TR=0911; BARE=0913; SYS=C; PIV2=A; RL2=h2c;;
esac
echo "1. training letter settled from the two raw readings and the image decisions"
python3 -I scripts/compare.py transcription/raw/${TR}_cipher_RA.tsv transcription/raw/${TR}_cipher_RB.tsv $W/d.tsv >/dev/null; cmp $W/d.tsv transcription/${TR}_disputes.tsv
python3 -I scripts/settle.py transcription/raw/${TR}_cipher_RA.tsv transcription/${TR}_settle_decisions.tsv $W/s.tsv 2>/dev/null; cmp $W/s.tsv transcription/${TR}_cipher_settled.tsv; echo "   identical"
echo "2. bare letter settled (pivot reader A) and decoded with key v2"
python3 -I scripts/compare.py transcription/raw/${BARE}_cipher_RA.tsv transcription/raw/${BARE}_cipher_RB.tsv $W/bd.tsv >/dev/null; cmp $W/bd.tsv transcription/${BARE}_disputes.tsv
printf '# no image decisions; pivot A\n' > $W/nodec.tsv; python3 -I scripts/settle.py transcription/raw/${BARE}_cipher_RA.tsv $W/nodec.tsv $W/bs.tsv 2>/dev/null; cmp $W/bs.tsv transcription/${BARE}_cipher_settled.tsv
python3 -I scripts/decode.py verification/key_v2.tsv transcription/${BARE}_cipher_settled.tsv transcription/${BARE}_disputes.tsv | cmp - decryption/${BARE}.txt
SYSTEM=$SYS python3 -I scripts/aligned.py verification/key_v2.tsv transcription/raw/${BARE}_cipher_RA.tsv transcription/raw/${BARE}_cipher_RB.tsv $W/al.tsv; cmp $W/al.tsv reading/${BARE}_aligned_keyv2.tsv; echo "   identical"
cd verification
echo "3. held-out v1 and v2 token and reference files (the v2 extent cut, heldout_settled_raw_v2.txt, was made by hand: see NOTES)"
cut -f4 heldout_settled_v1.tsv | python3 -I prep_tokens.py /dev/stdin | cmp - holdout_v1.txt; python3 -I prep_tokens.py heldout_settled_raw_v2.txt | cmp - holdout_v2.txt; python3 -I prep_reference.py reference_source_v1.txt | cmp - reference_v1.txt; python3 -I prep_reference.py reference_source_v2.txt | cmp - reference_v2.txt
SYSTEM=$SYS python3 -I apply_settler.py heldout2_readings/reader_A_${RL2}_cipher.tsv heldout_decisions_v2.tsv $PIV2 $W/h2.tsv 2>/dev/null; cmp $W/h2.tsv heldout_settled_v2.tsv; echo "   identical"
echo "4. manifests"; for m in MANIFEST_v1 MANIFEST_v2; do python3 ../../../tools/holdout/freeze.py verify $m.sha256; done
for m in MANIFEST_key_v1 MANIFEST_key_v2; do grep -v '^#' $m.sha256 | shasum -a 256 -c --quiet && echo "$m.sha256: all files match"; done
cd ..
echo "5. key v2 pairs"; python3 -I scripts/build_pairs.py $W/p >/dev/null; for v in v1 v2; do python3 -c "import json,sys; sys.exit(0 if json.load(open('$W/p/pairs_$v.json'))==json.load(open('key_build/pairs_$v.json')) else 1)"; done; echo "   identical"
echo "6. key.tsv values = verification/key_v2.tsv"; grep -v '^#' key.tsv | cut -f1,2 | cmp - verification/key_v2.tsv; echo "   identical"
echo "7. reading counts"; python3 -I scripts/count_reading.py reading/${BARE}_reading.md
echo "8. follow-up of 6 Dec 2026: key v3 rebuilt and decodes"
sh scripts/build_key_v3.sh $W/v3 >/dev/null; cmp $W/v3/key_v3.tsv verification/key_v3.tsv; echo "   key v3 rebuilt: identical"
case $T in
  condestable1675)
    python3 -I scripts/decode.py verification/key_v3.tsv transcription/0913_cipher_settled.tsv transcription/0913_disputes.tsv | cmp - decryption/0913_keyv3.txt
    SYSTEM=C python3 -I scripts/aligned.py verification/key_v3.tsv transcription/raw/0913_cipher_RA.tsv transcription/raw/0913_cipher_RB.tsv $W/al3.tsv; cmp $W/al3.tsv reading/0913_aligned_keyv3.tsv
    python3 -I scripts/compare.py verification/heldout3_readings/reader_C_119r_cipher.tsv verification/heldout3_readings/reader_D_119r_cipher.tsv $W/d3.tsv >/dev/null; cmp $W/d3.tsv verification/heldout_disputes_v3.tsv
    python3 -I scripts/settle.py verification/heldout3_readings/reader_C_119r_cipher.tsv verification/heldout_decisions_v3.tsv $W/s3.tsv 2>/dev/null; cmp $W/s3.tsv verification/heldout_settled_v3.tsv
    cut -f4 verification/heldout_settled_v3.tsv | python3 -I verification/prep_tokens.py /dev/stdin | cmp - verification/holdout_v3.txt
    python3 -I verification/prep_reference.py verification/reference_source_v3.txt | cmp - verification/reference_v3.txt
    python3 -I scripts/decode.py verification/key_v3.tsv verification/heldout_settled_v3.tsv verification/heldout_disputes_v3.tsv | cmp - decryption/1025ps_keyv3.txt
    python3 ../../tools/holdout/freeze.py verify verification/MANIFEST_v3.sha256; python3 ../../tools/holdout/freeze.py verify verification/MANIFEST_key_v3.sha256
    echo "   identical"; python3 -I scripts/count_reading.py reading/0913_reading_keyv3.md;;
  monterrey1675)
    for L in 0911 1009; do
      python3 -I scripts/compare.py transcription/raw/${L}_cipher_RC.tsv transcription/raw/${L}_cipher_RD.tsv $W/d$L.tsv >/dev/null; cmp $W/d$L.tsv transcription/${L}_disputes.tsv
      python3 -I scripts/settle.py transcription/raw/${L}_cipher_RC.tsv transcription/${L}_settle_decisions.tsv $W/s$L.tsv 2>/dev/null; cmp $W/s$L.tsv transcription/${L}_cipher_settled.tsv
      python3 -I scripts/decode.py verification/key_v2.tsv transcription/${L}_cipher_settled.tsv transcription/${L}_disputes.tsv | cmp - decryption/${L}.txt
      SYSTEM=M python3 -I scripts/aligned.py verification/key_v2.tsv transcription/raw/${L}_cipher_RC.tsv transcription/raw/${L}_cipher_RD.tsv $W/a$L.tsv; cmp $W/a$L.tsv reading/${L}_aligned_keyv2.tsv
      python3 -I scripts/count_reading.py reading/${L}_reading.md
    done
    python3 -I scripts/compare.py verification/heldout3_readings/reader_C_139v_cipher.tsv verification/heldout3_readings/reader_D_139v_cipher.tsv $W/d3.tsv >/dev/null; cmp $W/d3.tsv verification/heldout_disputes_v3.tsv
    python3 -I scripts/settle.py verification/heldout3_readings/reader_C_139v_cipher.tsv verification/heldout_decisions_v3.tsv $W/s3.tsv 2>/dev/null; cmp $W/s3.tsv verification/heldout_settled_v3.tsv
    awk -F'\t' '($3>=1 && $3<=8) || ($3>=18 && $3<=24) {print $4}' verification/heldout_settled_v3.tsv | python3 -I verification/prep_tokens.py /dev/stdin | cmp - verification/holdout_v3.txt
    python3 -I verification/prep_reference.py verification/reference_source_v3.txt | cmp - verification/reference_v3.txt
    python3 -I scripts/decode.py verification/key_v2.tsv verification/heldout_settled_v3.tsv verification/heldout_disputes_v3.tsv | cmp - decryption/0508.txt
    python3 -I scripts/decode.py verification/key_v3.tsv verification/heldout_settled_v3.tsv verification/heldout_disputes_v3.tsv | cmp - decryption/0508_keyv3.txt
    python3 ../../tools/holdout/freeze.py verify verification/MANIFEST_key_v3.sha256; python3 ../../tools/holdout/freeze.py verify verification/MANIFEST_v3.sha256; echo "   identical";;
esac
rm -rf $W
