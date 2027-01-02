#!/bin/bash
# the seven searches one after the other, three readers each. usage: run_seven.sh script_dir data_root ; finished ones are skipped
S=$1; D=$2; O=$D/seven; N=${3:-3}; export OPENBLAS_NUM_THREADS=1
go(){ n=$1; shift; [ -s $O/$n.done ] && return; python -X utf8 "$@" > $O/$n.log 2>&1 && echo ok > $O/$n.done && echo "$n done $(date +%T)" || echo "$n FAILED"; }
while [ ! -s $O/announce.tsv ]; do sleep 5; done
go cribs $S/cribs.py $D/flat $D/v5 $O/cribs.tsv $N
go wordmaps $S/wordmaps.py $D/flat $D/v5 $O/wm $N
go anykey $S/anykey.py $D/flat $D/v5 $O/anykey.tsv $N
go nums2 $S/nums2.py $D/flat $O/num $N
go orders $S/orders.py $D/flat $D/v5 $O/orders.tsv $N
echo all finished
