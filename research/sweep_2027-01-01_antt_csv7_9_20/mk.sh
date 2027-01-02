# usage: sh mk.sh <vol> <from> <to> ; makes sheets of 9 inked pages into sh<vol>/
v=$1; mkdir -p sh$v
python ink2.py img$v > ink$v.txt
awk -v a=$2 -v b=$3 '$1+0>=a && $1+0<=b && $2>=0.5 {print $1+0}' ink$v.txt > sel.txt
n=0; grp=""
for i in $(cat sel.txt); do grp="$grp $i"; n=$((n+1)); if [ $n -eq 9 ]; then f=$(echo $grp|cut -d' ' -f1); python sheet3.py img$v sh$v/p$(printf %04d $f).jpg $grp; n=0; grp=""; fi; done
if [ -n "$grp" ]; then f=$(echo $grp|cut -d' ' -f1); python sheet3.py img$v sh$v/p$(printf %04d $f).jpg $grp; fi
ls sh$v | tr '\n' ' '; echo; wc -l < sel.txt
