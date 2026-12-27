#!/bin/bash
# batch 4 (26 Dec 2026): replicate the marginal "beats" with new seeds, and with block-shuffled controls (blocks of 4
# figures, which keep short repeats such as 2830), to see whether the margin is search noise or repeat structure
cd "$(dirname "$0")"
export PYTHONUTF8=1 PYTHONPATH=C:/Users/smoke/AppData/Local/Temp/claude/s/418243527982/scratchpad/pylib
R=3; I=12000; C=5
python run.py b4_poly_nom_seed2 poly nom la-letters $R $I $C seed=2 > logs/b4_01.log 2>&1 &
python run.py b4_poly_nom_seed3 poly nom la-letters $R $I $C seed=3 > logs/b4_02.log 2>&1 &
python run.py b4_poly_nom_block4 poly nom la-letters $R $I $C block=4 > logs/b4_03.log 2>&1 &
python run.py b4_poly_nom_it_seed2 poly nom it-cinquecento $R $I $C seed=2 > logs/b4_04.log 2>&1 &
python run.py b4_poly_nom_it_block4 poly nom it-cinquecento $R $I $C block=4 > logs/b4_05.log 2>&1 &
python run.py b4_flexcol_bareT_n6_seed2 flexcol bareT la-letters $R $I $C null=6 seed=2 > logs/b4_06.log 2>&1 &
python run.py b4_flexcol_bareT_n6_block4 flexcol bareT la-letters $R $I $C null=6 block=4 > logs/b4_07.log 2>&1 &
python run.py b4_flexcol_nom_n6_it_seed2 flexcol nom it-cinquecento $R $I $C null=6 seed=2 > logs/b4_08.log 2>&1 &
python run.py b4_flexcol_nom_n6_nos_seed2 flexcol nom la-letters $R $I $C null=6 singles=0 seed=2 > logs/b4_09.log 2>&1 &
CRIBSEED=2 python cribs.py pairhom 6 2000 rex > logs/b4_10.log 2>&1 &
wait
