S="C:/Users/dbour/AppData/Local/Temp/claude/s/525473020022/scratchpad"; export PYTHONUTF8=1
cd $S/w3_mu; python -I sheets3.py img mu ${1:-0}; tail -1 mends2.log | cut -c1-80; grep -c . done.txt; cd ../w3_gs; python -I sheets3.py img gs2 ${1:-0}; tail -1 gs.log | cut -c1-80; date +%H:%M
