# usage: bash run_all.sh data_dir work_dir   searches parts_0001..0006 one after another as each finishes downloading
P=$(cd "$(dirname "$0")" && pwd); D=$1; W=$2; py="python -X utf8"
for i in 1 2 3 4 5 6; do f=$D/parts_000$i.jsonl; o=$W/p$i
 until [ -e $f ]; do [ -e $f.bad ] && { echo "skip $i: checksum"; continue 2; }; sleep 5; done
 mkdir -p $o; echo "== $i $(date +%T)"
 $py $P/build_vocab.py $f $o 5 || { echo "FAIL vocab $i"; continue; }
 # same share of the manuscripts as 40 of 5,000 in the pilot
 h=$(( ($(wc -l < $o/docs.tsv) * 40 + 2500) / 5000 )); echo "HIGHDF $h"
 $py $P/odd.py $f $o $o 6 && $py $P/rank.py $o/odd_lines.tsv $o/docs.tsv $o/ranked.tsv && $py $P/rank_runs.py $o/odd_runs.tsv $o/docs.tsv $o/runs_ranked.tsv || echo "FAIL odd $i"
 HIGHDF=$h $py $P/scan.py $f $o $o 6 || echo "FAIL scan $i"
done; echo ALLDONE
