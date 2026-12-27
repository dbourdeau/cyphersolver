while read d f; do l=""; for x in $f; do n=${x%[rv]}; if [ ${x: -1} = r ]; then a=$((2*n)); b=$((2*n+2)); else a=$((2*n+1)); b=$((2*n+3)); fi; l="$l,$a-$b"; done; echo "== $d $l"; python -I more.py $d ${l#,}; done <<L
0727 5r 6r 7r 216v 248r 254r
0137 39v 40v 87v 92v 187r
0138 76v 86v
0136 149r
0131 123v
0134 74r 117v 196v
0251 9r 86r 87v 94v
0828 61r 77v 110v 306v
0922 26v 33v 36v 41r 77v 86v 106v
0947 52v
0949 2v 5v 8v 11v 15v 83v 139v
1054 75v 231r
0046 82r 96r 97v 105r 223r
0050 269v 273v
0202 1v
0781 69r 114r
L
echo JOBSDONE
