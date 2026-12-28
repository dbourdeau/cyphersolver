# wait until n unseen full sheets of 83-II are ready or 110 s
for i in $(seq 1 11); do python py/sheets.py >> new.lst; a=$(grep -c sh/ new.lst); b=$(cat seen.n 2>/dev/null || echo 0); [ $((a-b)) -ge $1 ] && break; sleep 10; done
tail -n +$((b+1)) new.lst; echo $a > seen.n; ls im | wc -l; date +%T; tail -1 get.log
