# l.sh mu|gs2 from to : mark sheets ok
S="C:/Users/dbour/AppData/Local/Temp/claude/s/525473020022/scratchpad"; d=w3_mu; [ $1 = gs2 -o $1 = gs2blank ] && d=w3_gs
for i in $(seq $2 $3); do printf "%s_%03d ok\n" $1 $i >> $S/$d/view.txt; done
