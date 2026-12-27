#!/bin/bash
# batch 1 (26 Dec 2026): length-neutral + Latin frequency prior + repeat penalty
cd "$(dirname "$0")"
export PYTHONUTF8=1 PYTHONPATH=C:/Users/smoke/AppData/Local/Temp/claude/s/418243527982/scratchpad/pylib
mkdir -p logs
R=3; I=12000; C=5
python run.py b1_flexcol_nom_n6 flexcol nom la-letters $R $I $C null=6 > logs/b1_01.log 2>&1 &
python run.py b1_flexcol_nom_n0 flexcol nom la-letters $R $I $C null=0 > logs/b1_02.log 2>&1 &
python run.py b1_flexcol_nom_n8 flexcol nom la-letters $R $I $C null=8 > logs/b1_03.log 2>&1 &
python run.py b1_flexcol_grp_n6 flexcol groups la-letters $R $I $C null=6 > logs/b1_04.log 2>&1 &
python run.py b1_flexcol_grp_none flexcol groups la-letters $R $I $C > logs/b1_05.log 2>&1 &
python run.py b1_flexmei_nom_n6 flexmeister nom la-letters $R $I $C null=6 > logs/b1_06.log 2>&1 &
python run.py b1_flexmei_nom_n0 flexmeister nom la-letters $R $I $C null=0 > logs/b1_07.log 2>&1 &
python run.py b1_flexmei_grp_n6 flexmeister groups la-letters $R $I $C null=6 > logs/b1_08.log 2>&1 &
python run.py b1_flexmei_nom_none flexmeister nom la-letters $R $I $C > logs/b1_09.log 2>&1 &
python run.py b1_poly_nom poly nom la-letters $R $I $C > logs/b1_10.log 2>&1 &
python run.py b1_poly_grp_x0y0 poly groups la-letters $R $I $C x0y0=1 > logs/b1_11.log 2>&1 &
python run.py b1_poly_bare_x0y0 poly bare la-letters $R $I $C x0y0=1 > logs/b1_12.log 2>&1 &
python run.py b1_poly_nom_it poly nom it-cinquecento $R $I $C > logs/b1_13.log 2>&1 &
python run.py b1_pairhom_nom_n6 pairhom nom la-letters $R $I $C null=6 > logs/b1_14.log 2>&1 &
python run.py b1_pairhom_nom_n0 pairhom nom la-letters $R $I $C null=0 > logs/b1_15.log 2>&1 &
python run.py b1_flexcol_bare_n6 flexcol bare la-letters $R $I $C null=6 > logs/b1_16.log 2>&1 &
wait
