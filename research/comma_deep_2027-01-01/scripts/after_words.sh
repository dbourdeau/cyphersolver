#!/bin/bash
# heavy jobs that follow the word scan, one at a time, each tried up to 5 times and only with 5 GB of memory free. usage: after_words.sh script_dir data_root
S=$1; D=$2; export OPENBLAS_NUM_THREADS=1
room(){ powershell -NoProfile -c "[int]((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1MB)" 2>/dev/null | tr -d '\r'; }
job(){ n=$1; shift; for t in 1 2 3 4 5; do for w in $(seq 120); do m=$(room); [ "${m:-0}" -ge 5 ] && break; sleep 60; done
 if "$@" > $D/out/$n.log 2>&1; then echo "$n ok"; return; fi; echo "$n failed, try $t"; sleep 120; done; }
for w in $(seq 600); do [ "$(ls $D/out/words/*.done 2>/dev/null | wc -l)" -ge 33 ] && break; sleep 60; done
job acro_pages python -X utf8 $S/pages.py
job twins python -X utf8 $S/twins.py $D/deep $D/v5 $D/out/twin_c.tsv $D/out/twins.tsv 1
