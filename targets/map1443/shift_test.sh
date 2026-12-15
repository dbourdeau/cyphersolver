L=abcdefghilmnopqrstuvz
for k in $(seq 0 20); do
  fx=""
  for pair in S:s c:c g:g a:a I:i T:t; do
    sg=${pair%%:*}; ch=${pair##*:}; i=$(expr index $L $ch); j=$(( (i-1+k)%21 )); fx="$fx,$sg=${L:$j:1}"
  done
  fx=${fx#,}
  r=$(timeout 900 python anneal3.py all_wordsP4.txt --restarts 2 --iters 3000 --seed 5 --vh --fix "$fx" 2>&1 | grep BEST)
  echo "k=$k $fx $r"
done
