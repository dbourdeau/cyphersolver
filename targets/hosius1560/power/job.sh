#!/bin/bash
# job.sh <solver> <hyp> <passage>: runs a work/ solver copy at its recorded search settings on one synthetic input
cd /c/Users/smoke/CipherSolverResearch/wt-hosius
export PYTHONUTF8=1 PYTHONPATH=C:/Users/smoke/AppData/Local/Temp/claude/s/418243527982/scratchpad/pylib
P=targets/hosius1560/power; s=$1; h=$2; p=$3
export POWER_INPUT=$P/inputs/${h}_${p}.txt
null=$(python -c "import json;print(json.load(open('$P/inputs/${h}_${p}.json'))['null'])")
case $s in
  hom|homfix)  args="$null 8 20000";;        # WORKLOG: 8 restarts x 20,000, 5 controls (built in)
  col)  args="$null 8 25000";;        # WORKLOG: 8 x 25,000, 5 controls (built in)
  flex) args="$null 4 15000 3";;      # WORKLOG: 4 x 15,000, 3 controls
  poly) args="la-letters 6 20000 4";; # WORKLOG: 6 x 20,000, 4 controls
esac
start=$(date +%s)
export POWER_PASSAGE=$p
if [ $s = homfix ]; then f=$P/homsolve_fix.py; else f=$P/${s}solve.py; fi
python $f $args > $P/out/${s}_${h}_${p}.txt 2>&1
echo "elapsed=$(( $(date +%s) - start ))s args=$args" >> $P/out/${s}_${h}_${p}.txt
