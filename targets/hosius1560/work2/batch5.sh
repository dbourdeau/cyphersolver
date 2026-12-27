#!/bin/bash
# batch 5 (26 Dec 2026): reseed checks on the polyphonic bare-string runs (crib 'calix' +0.043; poly bare x0y0 outputs
# converged on similar strings "...mihicum...quod...prim...agn...hicub...")
cd "$(dirname "$0")"
export PYTHONUTF8=1 PYTHONPATH=C:/Users/smoke/AppData/Local/Temp/claude/s/418243527982/scratchpad/pylib
python run.py b5_poly_bare_x0y0_seed2 poly bare la-letters 3 12000 5 x0y0=1 seed=2 > logs/b5_01.log 2>&1 &
python run.py b5_poly_bare_x0y0_seed3 poly bare la-letters 3 12000 5 x0y0=1 seed=3 > logs/b5_02.log 2>&1 &
python run.py b5_poly_bare_x0y0_block4 poly bare la-letters 3 12000 5 x0y0=1 block=4 > logs/b5_03.log 2>&1 &
python run.py b5_poly_bare_seed2 poly bare la-letters 3 12000 5 seed=2 > logs/b5_04.log 2>&1 &
CRIBSEED=2 python cribs.py poly none 400 calix > logs/b5_05.log 2>&1 &
CRIBSEED=3 python cribs.py poly none 400 calix > logs/b5_06.log 2>&1 &
wait
