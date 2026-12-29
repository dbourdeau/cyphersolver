# usage: bash words_all.sh data_dir work_dir   words.py on every file once its vocabulary and main scan are done
P=$(cd "$(dirname "$0")" && pwd); D=$1; W=$2
for i in 0 1 2 3 4 5 6; do f=$D/parts_000$i.jsonl; v=$W/p$i; o=$W/p$i; [ $i = 0 ] && v=$W/vfull && o=$W/full
 until [ -e $o/pass2.tsv ]; do [ -e $f.bad ] && continue 2; sleep 10; done
 echo "== $i $(date +%T)"; python -X utf8 $P/words.py $f $v $o/words.tsv 5 || echo "FAIL $i"
done; echo ALLDONE
