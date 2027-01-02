#!/bin/bash
# second reading: three fetchers (one per library) and N readers. usage: run_second.sh script_dir data_root readers ; safe to start again, finished pages are skipped
S=$1; D=$2; N=${3:-2}; Q=$D/second/img; export OPENBLAS_NUM_THREADS=1; mkdir -p $Q; rm -f $D/second/fetched
until [ -s $D/second/pages.json ]; do sleep 10; done
( for h in digitale-sammlungen bodleian e-codices; do python -u -X utf8 $S/fetch_pages.py $D/second/pages.json $Q $h 3 both >> $D/second/fetch_$h.log 2>&1 & done; wait; touch $D/second/fetched ) &
for k in $(seq 0 $((N-1))); do
 ( for t in 1 2 3 4 5 6; do $D/kvenv/Scripts/python -u -X utf8 $S/second_read.py $Q $D/second/read $D/models/catmus-1.6.0.mlmodel $D/models/catmus-1.5.0.mlmodel $k $N $D/second/fetched >> $D/second/read_$k.log 2>&1 && break; echo "reader $k stopped, try $t"; sleep 60; done ) &
done; wait; echo all finished
