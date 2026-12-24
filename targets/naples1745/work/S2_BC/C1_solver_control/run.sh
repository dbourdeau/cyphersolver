# solver control: same solver (solve2.py, unchanged) on the true training text (3 seeds) and on shuffled training text (7 seeds)
for s in 2 3; do python3 -I solve2.py $s x 150000 > true_seed$s.log 2>&1; done &
for s in 7 101 102 103; do python3 -I solve2.py $s shuffle 150000 > shuf_seed$s.log 2>&1; done &
wait
for s in 104 105; do python3 -I solve2.py $s shuffle 150000 > shuf_seed$s.log 2>&1 & done
wait
