#!/bin/bash
# word scan, one data file at a time; waits for 3 GB of free memory, tries again when memory ran out. usage: run_words.sh script_dir data_root
S=$1; D=$2; export OPENBLAS_NUM_THREADS=1
room(){ powershell -NoProfile -c "[int]((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1MB)" 2>/dev/null | tr -d '\r'; }
for r in 1 2 3; do for f in $D/deep/*.jsonl.gz; do b=$(basename $f .jsonl.gz); [ -s $D/out/words/$b.done ] && continue
 for w in $(seq 90); do m=$(room); [ "${m:-0}" -ge 3 ] && break; sleep 60; done
 mkdir -p $D/one; rm -f $D/one/*; ln $f $D/one/ || cp $f $D/one/
 if python -X utf8 $S/wordscan.py $D/one $D/v5 $D/out/words/$b.tsv 1 > $D/out/words/$b.log 2>&1; then echo ok > $D/out/words/$b.done; echo $b; else echo $b failed; sleep 60; fi; done; done
ls $D/out/words/*.done | wc -l
