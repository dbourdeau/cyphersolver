#!/bin/bash
# batch 3 (26 Dec 2026): other models/orders, bare strings with the T figures, poly with 0 as letters, flex without single vowels
cd "$(dirname "$0")"
export PYTHONUTF8=1 PYTHONPATH=C:/Users/smoke/AppData/Local/Temp/claude/s/418243527982/scratchpad/pylib
mkdir -p logs
R=3; I=10000; C=5
python run.py b3_flexcol_nom_n6_o5 flexcol nom la-letters $R $I $C null=6 order=5 > logs/b3_01.log 2>&1 &
python run.py b3_flexcol_nom_n6_la flexcol nom la $R $I $C null=6 > logs/b3_02.log 2>&1 &
python run.py b3_flexcol_nom_n6_it flexcol nom it-cinquecento $R $I $C null=6 > logs/b3_03.log 2>&1 &
python run.py b3_flexcol_nom_n6_nosingles flexcol nom la-letters $R $I $C null=6 singles=0 > logs/b3_04.log 2>&1 &
python run.py b3_flexcol_bareT_n6 flexcol bareT la-letters $R $I $C null=6 > logs/b3_05.log 2>&1 &
python run.py b3_flexcol_bare_n0 flexcol bare la-letters $R $I $C null=0 > logs/b3_06.log 2>&1 &
python run.py b3_flexmei_bare_n6 flexmeister bare la-letters $R $I $C null=6 > logs/b3_07.log 2>&1 &
python run.py b3_poly_bare_zl poly bare la-letters $R $I $C zl=1 > logs/b3_08.log 2>&1 &
python run.py b3_poly_bareT_x0y0 poly bareT la-letters $R $I $C x0y0=1 > logs/b3_09.log 2>&1 &
python run.py b3_poly_nom_o5 poly nom la-letters $R $I $C order=5 > logs/b3_10.log 2>&1 &
python run.py b3_poly_nom_la poly nom la $R $I $C > logs/b3_11.log 2>&1 &
python run.py b3_pairhom_bare_n6 pairhom bare la-letters $R $I $C null=6 > logs/b3_12.log 2>&1 &
wait
