#!/bin/bash
# Journal de progression (hors gel) : compte les appels de solveur termines (salex/sa) en suivant les PID.
# 21 chaines x 2 solveurs x 201 = 8442 appels ; 402 appels par chaine, traites a peu pres dans l'ordre de SELECTION.tsv.
OUT="$1"; done=0; last=0; prev=""
while pgrep -f scripts/mesure3.py >/dev/null; do
  cur=$(pgrep -f 'scripts/(salex|sa) ' | sort)
  for p in $prev; do grep -qx "$p" <<<"$cur" || done=$((done+1)); done
  prev="$cur"; k=$((done/402))
  if [ $k -gt $last ]; then echo "$(date -u +%H:%M:%SZ) chaine ~$k/21 finie ($done/8442 appels)" >> "$OUT"; last=$k; fi
  sleep 1
done
echo "$(date -u +%H:%M:%SZ) mesure terminee ($done appels vus)" >> "$OUT"
