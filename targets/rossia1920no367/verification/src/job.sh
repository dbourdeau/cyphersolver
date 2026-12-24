#!/bin/sh
S=$WORK/scratchpad/l12227
cd $S && T0=0.02 ./src/tr lm/rulat.bin ctl/$1.txt $2 25 2000000 $3 > runs/$1_W$2_s$3.out 2>&1
