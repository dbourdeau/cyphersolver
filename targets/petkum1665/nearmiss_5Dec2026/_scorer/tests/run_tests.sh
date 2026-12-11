#!/bin/bash
# Runs the synthetic tests for combine.py and paulmyer_convert.py; writes outputs in tests/out/ and TEST_RESULTS.txt.
set -u
T=/home/claude/nearmiss_5Dec/_scorer/tests; S=/home/claude/nearmiss_5Dec/_scorer
K=/home/claude/nearmiss_5Dec/paulmyer_bare/frozen/key_v7.tsv; DEC=/home/claude/nearmiss_5Dec/paulmyer_bare/frozen/decode.py
cd /tmp; rm -rf $T/out; mkdir -p $T/out; O=$T/out
{
echo "TEST RUN $(date -u +%FT%TZ)"
echo "== 1. three readers, default (align=lev, lines=label)"
python3 -I $S/combine.py --names A,B,C --out $O/ABC_label.txt --tsv $O/ABC_label.tsv --cols $O/ABC_label_cols.tsv $T/readerA.txt $T/readerB.txt $T/readerC.txt
python3 -I $T/check.py $O/ABC_label.txt $T/expected_ABC_label.txt
echo "== 2. same, align=difflib (the SCORING_PLAN proposal)"
python3 -I $S/combine.py --align difflib --names A,B,C --out $O/ABC_difflib.txt --tsv $O/ABC_difflib.tsv $T/readerA.txt $T/readerB.txt $T/readerC.txt
python3 -I $T/check.py $O/ABC_difflib.txt $T/expected_ABC_label.txt
echo "== 3. lines=content (reader C numbers page 11 one line off)"
python3 -I $S/combine.py --lines content --names A,B,C --out $O/ABC_content.txt --tsv $O/ABC_content.tsv $T/readerA.txt $T/readerB.txt $T/readerC.txt
python3 -I $T/check.py $O/ABC_content.txt $T/expected_ABC_content_p11.txt
python3 -I $T/check.py $O/ABC_content.txt $T/expected_ABC_label.txt
echo "   page 11 under lines=label, for contrast:"; grep -A5 'PAGE 11_195' $O/ABC_label.txt
echo "== 4. four readers, 2-2 split"
python3 -I $S/combine.py --names A,B,D,E --out $O/ABDE.txt --tsv $O/ABDE.tsv $T/readerA.txt $T/readerB.txt $T/readerD.txt $T/readerE4.txt
python3 -I $T/check.py $O/ABDE.txt $T/expected_4readers.txt
echo "== 5. determinism: rerun test 1 and compare bytes"
python3 -I $S/combine.py --names A,B,C --out $O/ABC_label_rerun.txt --tsv $O/ABC_label_rerun.tsv $T/readerA.txt $T/readerB.txt $T/readerC.txt >/dev/null
cmp $O/ABC_label.txt $O/ABC_label_rerun.txt && cmp $O/ABC_label.tsv $O/ABC_label_rerun.tsv && echo "PASS identical outputs on rerun" || echo "FAIL rerun differs"
rm -f $O/ABC_label_rerun.*
echo "== 6. convert + frozen decode on the test consensus (plumbing only; the tokens are invented)"
python3 -I $S/paulmyer_convert.py $O/ABC_label.txt $K $O/conv
for f in $O/conv/paulmyer_*.txt; do python3 -I $DEC $K $f > ${f%.txt}.dec; done
echo "-- converted 1664-04-18:"; cat $O/conv/paulmyer_1664-04-18.txt
echo "-- decoded 1664-04-18:"; cat $O/conv/paulmyer_1664-04-18.dec
echo "-- converted + decoded 1664-05-23:"; cat $O/conv/paulmyer_1664-05-23.txt $O/conv/paulmyer_1664-05-23.dec
} 2>&1 | tee $T/TEST_RESULTS.txt
