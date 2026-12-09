#!/bin/bash
# usage: mk_blind_test.sh <No>   builds <workdir>/zablocki_test_v6_4_blind2_<No> from convert_<No>.py with only the cipher source and output paths changed
set -e; N=$1; T=<workdir>/zablocki_test_v6_4_blind2_$N; mkdir -p $T/in $T/out; cd $T
sed -e "s#<workdir>/zab_ho5_${N}_cipher/CIPHER_No{n}.txt#<workdir>/zab_b2r_${N}/CIPHER2_No{n}.txt#" \
    -e "s#<workdir>/zablocki_test_v6_4/in/#$T/in/#g" \
    -e "s#<workdir>/zablocki_test_v6_4/CONVERSION_NOTES_${N}.txt#$T/CONVERSION_NOTES_blind2_${N}.txt#" \
    -e "s#Mechanical conversion for held-out No ${N} (key v6.4)#Mechanical conversion of the BLIND SECOND transcription of No ${N} (key v6.4)#" \
    <workdir>/zablocki_test_v6_4/convert_${N}.py > convert_blind2_${N}.py
if grep -q "zablocki_test_v6_4/" convert_blind2_${N}.py; then echo "UNSAFE PATH LEFT"; exit 1; fi
python3 -I convert_blind2_${N}.py > CONVERT_STDOUT.txt; cat CONVERT_STDOUT.txt
cmp in/clear_No${N}.txt <workdir>/zablocki_test_v6_4/in/clear_No${N}.txt && echo CLEAR_IDENTICAL
{ md5sum in/cipher_No${N}.txt in/clear_No${N}.txt convert_blind2_${N}.py CONVERSION_NOTES_blind2_${N}.txt <workdir>/zablocki1780/key/key_v6_4.tsv <workdir>/zablocki_scorer/scorer_A.py <workdir>/zab_b2r_${N}/CIPHER2_No${N}.txt; date -u; } > FREEZE_INPUTS_blind2.txt
mkdir -p stamp_in && cp -r in convert_blind2_${N}.py CONVERSION_NOTES_blind2_${N}.txt FREEZE_INPUTS_blind2.txt CONVERT_STDOUT.txt stamp_in/
bash <workdir>/stamps/stamp.sh $T/stamp_in "No ${N} blind second transcription scorer inputs (key v6.4), frozen before run" | grep -E "manifest|rfc|open"
cd <workdir>/zablocki_test_v6_4 && md5sum -c FREEZE_INPUTS_${N}.txt 2>&1 | grep -v ": OK" || true
