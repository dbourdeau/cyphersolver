#!/bin/bash
set -u
T=/home/claude/nearmiss_5Dec/_scorer_ogrodzki/tests; S=/home/claude/nearmiss_5Dec/_scorer_ogrodzki
K=/home/claude/bb_ogrodzki/keySpa/key_spa_v4.tsv; DEC=/home/claude/bb_ogrodzki/r4/decode.py
cd /tmp; rm -rf $T/out; O=$T/out
{
echo "TEST RUN $(date -u +%FT%TZ)"
echo "== 1. three readers (order A,B,C)"
python3 -I $S/ogrodzki_convert.py --outdir $O/conv --names A,B,C $T/readerA.txt $T/readerB.txt $T/readerC.txt
python3 -I $T/check.py $O/conv $T/expected.txt
echo "== 2. determinism"
python3 -I $S/ogrodzki_convert.py --outdir $O/rerun --names A,B,C $T/readerA.txt $T/readerB.txt $T/readerC.txt >/dev/null
for f in COMBINED.txt AGREE.tsv COLUMNS.tsv tx_s587R.txt tx_s584.txt tx_s582L.txt tx_s582R.txt; do cmp $O/conv/$f $O/rerun/$f || echo "FAIL $f"; done && echo "PASS identical on rerun"; rm -rf $O/rerun
echo "== 3. frozen decode.py --dash cut on the test tx (plumbing only; groups invented)"
for p in s587R s582R; do python3 -I $DEC $K $O/conv/tx_$p.txt --dash cut | tail -4; done
echo "== 4. make_packet copy (paths only) on the test tx"
mkdir -p $O/packet; python3 -I $T/make_packet_test.py; head -5 $O/packet/page_A.txt
} 2>&1 | tee $T/TEST_RESULTS.txt
