# from the work directory: wait up to 85 s for N new volumes, then make the sheets (sheet2.py)
D=$(dirname $0)
for i in 1 2 3 4 5 6 7 8; do
 a=$(wc -l < done.txt); b=$(wc -l < sheeted2.txt); [ $((a-b)) -ge ${1:-4} ] && break; sleep 11
done
date +%H:%M; tail -1 get2.log; echo $((a-b)) new volumes
[ $((a-b)) -ge ${1:-4} ] && python -I $D/sheet2.py
