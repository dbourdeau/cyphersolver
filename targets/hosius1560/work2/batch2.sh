#!/bin/bash
# batch 2 (26 Dec 2026): crib dragging (task 5) and a reseeded check of the one marginal batch-1 run
cd "$(dirname "$0")"
export PYTHONUTF8=1 PYTHONPATH=C:/Users/smoke/AppData/Local/Temp/claude/s/418243527982/scratchpad/pylib
mkdir -p logs
python cribs.py poly none 600 bohemiae,calicem,calicis > logs/b2_c1.log 2>&1 &
python cribs.py poly none 600 imperator,caesar,concilium,permissio > logs/b2_c2.log 2>&1 &
python cribs.py poly none 600 haereticus,utraque,regem,filius,non > logs/b2_c3.log 2>&1 &
python cribs.py poly none 400 cesar,pontifex > logs/b2_c4.log 2>&1 &
python cribs.py poly none 400 lutherani,calix > logs/b2_c5.log 2>&1 &
python cribs.py poly none 400 rex,quod,pater > logs/b2_c6.log 2>&1 &
python cribs.py pairhom 6 2000 bohemiae,calicem,calicis,imperator,caesar,cesar,pontifex,concilium,lutherani,permissio,utraque,sanctitas,regem,calix,filius,rex,non,quod,pater > logs/b2_c7.log 2>&1 &
python cribs.py pairhom 0 2000 bohemiae,calicem,calicis,imperator,caesar,cesar,pontifex,concilium,lutherani,permissio,utraque,sanctitas,regem,calix,filius,rex,non,quod,pater > logs/b2_c8.log 2>&1 &
python run.py b2_flexcol_nom_n6_seed2 flexcol nom la-letters 3 12000 5 null=6 seed=2 > logs/b2_r1.log 2>&1 &
wait
